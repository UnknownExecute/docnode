"""OCR über die Anthropic-API (Claude). Cloud-Dienst, standardmäßig aus.

Dieses Modul ist die einzige Stelle außer `modell-laden`, die mit dem Netz spricht.
Es läuft nie im Hauptprozess, sondern als eigener Hilfsprozess:

    python -m docnode.ocr_claude [--modell M] [--seiten 2,5] datei

`ocr.py` startet ihn nur, wenn die OCR-Quelle ausdrücklich auf `claude` steht. Der
Hilfsprozess bekommt genau eine Datei, schickt nur die Seiten ohne Textschicht und
schreibt das Ergebnis als JSON auf die Standardausgabe: {"seiten": {"2": "Text", ...}}.
Die Quelldatei wird nur gelesen (Modus "rb").

Zugangsdaten sucht die Anthropic-Bibliothek selbst (`ant auth login` oder die
Umgebungsvariable ANTHROPIC_API_KEY). Im Index oder im Repository steht kein Schlüssel.
"""

from __future__ import annotations

import argparse
import base64
import io
import json
import re
import sys
from pathlib import Path

from .einlesen import BILDER

STANDARD_MODELL = "claude-opus-5-5"
SEITEN_JE_ANFRAGE = 10
MAX_ANTWORT_TOKEN = 16000
# Bilder über dieser Größe oder in anderen Formaten werden vor dem Senden als JPEG verkleinert.
MAX_BILD_BYTES = 3_500_000
MAX_BILD_KANTE = 2576
_DIREKT = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png"}

ANWEISUNG = (
    "Du arbeitest als Texterkennung für eine Dokumentensuche. Im Anhang findest du "
    "{anzahl} gescannte Seite(n) eines Geschäftsdokuments, meist auf Deutsch. "
    "Schreibe den Text jeder Seite vollständig und wörtlich ab, in Lesereihenfolge, "
    "mit Umlauten, Zahlen und Nummern genau wie im Bild. Tabellen gibst du zeilenweise "
    "wieder, die Zellen durch ' | ' getrennt. Handschrift schreibst du mit ab, "
    "Unleserliches ersetzt du durch [unleserlich]. Nichts zusammenfassen, übersetzen, "
    "korrigieren oder kommentieren, denn der Text wird ungeprüft in einen Suchindex "
    "übernommen.\n\n"
    "Beginne jede Seite mit einer eigenen Zeile der Form\n=== SEITE n ===\n"
    "wobei n die laufende Nummer im Anhang ist (1 bis {anzahl}). Eine leere Seite "
    "bekommt nur diese Zeile. Gib sonst nichts aus."
)
_MARKE = re.compile(r"^=== SEITE (\d+) ===[ \t]*$", re.MULTILINE)


class ClaudeOcrFehler(RuntimeError):
    pass


def _lies(pfad: Path) -> bytes:
    with open(pfad, "rb") as f:
        return f.read()


def _pdf_teile(pfad: Path, seiten: list[int] | None) -> list[tuple[list[int], dict]]:
    """Schneidet die verlangten Seiten heraus, je Anfrage höchstens SEITEN_JE_ANFRAGE."""
    from pypdf import PdfReader, PdfWriter

    leser = PdfReader(io.BytesIO(_lies(pfad)))
    if leser.is_encrypted and not leser.decrypt(""):
        raise ClaudeOcrFehler("PDF ist mit Kennwort geschützt")
    nummern = seiten or list(range(1, len(leser.pages) + 1))
    if any(n < 1 or n > len(leser.pages) for n in nummern):
        raise ClaudeOcrFehler(f"Seitennummer außerhalb von 1 bis {len(leser.pages)}")
    teile = []
    for anfang in range(0, len(nummern), SEITEN_JE_ANFRAGE):
        gruppe = nummern[anfang:anfang + SEITEN_JE_ANFRAGE]
        schreiber = PdfWriter()
        for n in gruppe:
            schreiber.add_page(leser.pages[n - 1])
        puffer = io.BytesIO()
        schreiber.write(puffer)
        teile.append((gruppe, {
            "type": "document",
            "source": {"type": "base64", "media_type": "application/pdf",
                       "data": base64.standard_b64encode(puffer.getvalue()).decode("ascii")},
        }))
    return teile


def _bild_block(daten: bytes, medientyp: str) -> dict:
    return {"type": "image",
            "source": {"type": "base64", "media_type": medientyp,
                       "data": base64.standard_b64encode(daten).decode("ascii")}}


def _bild_teile(pfad: Path) -> list[tuple[list[int], dict]]:
    daten = _lies(pfad)
    endung = pfad.suffix.lower()
    if endung in _DIREKT and len(daten) <= MAX_BILD_BYTES:
        return [([1], _bild_block(daten, _DIREKT[endung]))]
    from PIL import Image, ImageSequence

    teile = []
    with Image.open(io.BytesIO(daten)) as bild:
        for nummer, ebene in enumerate(ImageSequence.Iterator(bild), start=1):
            ebene = ebene.convert("RGB")
            ebene.thumbnail((MAX_BILD_KANTE, MAX_BILD_KANTE))
            puffer = io.BytesIO()
            ebene.save(puffer, format="JPEG", quality=85)
            teile.append(([nummer], _bild_block(puffer.getvalue(), "image/jpeg")))
    return teile


def _zerlege(text: str, anzahl: int) -> list[str]:
    """Teilt die Antwort an den Seitenmarken. Fehlt eine Seite, ist das ein Fehler."""
    marken = list(_MARKE.finditer(text))
    if anzahl == 1 and not marken:
        return [text.strip()]
    gefunden: dict[int, str] = {}
    for i, marke in enumerate(marken):
        ende = marken[i + 1].start() if i + 1 < len(marken) else len(text)
        gefunden[int(marke.group(1))] = text[marke.end():ende].strip()
    if sorted(gefunden) != list(range(1, anzahl + 1)):
        raise ClaudeOcrFehler(
            f"Antwort enthält die Seiten {sorted(gefunden)}, erwartet waren 1 bis {anzahl}")
    return [gefunden[n] for n in range(1, anzahl + 1)]


def _frage(client, modell: str, block: dict, anzahl: int) -> str:
    antwort = client.beta.messages.create(
        model=modell,
        max_tokens=MAX_ANTWORT_TOKEN,
        output_config={"effort": "low"},
        # Lehnt das Modell eine Seite ab, übernimmt ein Ersatzmodell von Anthropic.
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        messages=[{"role": "user", "content": [
            block, {"type": "text", "text": ANWEISUNG.format(anzahl=anzahl)}]}],
    )
    if antwort.stop_reason == "refusal":
        raise ClaudeOcrFehler("Das Modell hat die Texterkennung abgelehnt")
    if antwort.stop_reason == "max_tokens":
        raise ClaudeOcrFehler("Antwort abgeschnitten (zu viel Text je Anfrage)")
    return "".join(b.text for b in antwort.content if b.type == "text")


def erkenne(pfad: Path, seiten: list[int] | None, *, client, modell: str = STANDARD_MODELL) -> dict[int, str]:
    """Liefert den erkannten Text je Seitennummer der Quelldatei.

    `seiten` schränkt bei PDFs auf diese Seiten ein (nur sie werden gesendet).
    `client` ist ein `anthropic.Anthropic` oder im Test ein Ersatz mit derselben Methode.
    """
    pfad = Path(pfad)
    teile = _bild_teile(pfad) if pfad.suffix.lower() in BILDER else _pdf_teile(pfad, seiten)
    ergebnis: dict[int, str] = {}
    for nummern, block in teile:
        texte = _zerlege(_frage(client, modell, block, len(nummern)), len(nummern))
        ergebnis.update(zip(nummern, texte))
    return ergebnis


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="python -m docnode.ocr_claude")
    p.add_argument("datei")
    p.add_argument("--modell", default=STANDARD_MODELL)
    p.add_argument("--seiten", default="", help="Seitennummern mit Komma, leer heißt alle")
    args = p.parse_args(argv)
    try:
        import anthropic
    except ImportError:
        print('Die Bibliothek anthropic fehlt. Installieren mit: uv pip install -e ".[cloud]"',
              file=sys.stderr)
        return 3
    seiten = [int(n) for n in args.seiten.split(",") if n.strip()] or None
    try:
        ergebnis = erkenne(Path(args.datei), seiten, client=anthropic.Anthropic(), modell=args.modell)
    except ClaudeOcrFehler as fehler:
        print(str(fehler), file=sys.stderr)
        return 3
    except anthropic.AuthenticationError:
        print("Anmeldung an der Anthropic-API abgelehnt (Schlüssel ungültig)", file=sys.stderr)
        return 3
    except anthropic.PermissionDeniedError:
        print("Der Zugang hat keine Berechtigung für dieses Modell", file=sys.stderr)
        return 3
    except anthropic.NotFoundError:
        print(f"Modell {args.modell} nicht gefunden", file=sys.stderr)
        return 3
    except anthropic.RateLimitError:
        print("Anfragelimit der Anthropic-API erreicht, später erneut versuchen", file=sys.stderr)
        return 3
    except anthropic.APIStatusError as fehler:
        print(f"Anthropic-API meldet Fehler {fehler.status_code}: {fehler.message}"[:400],
              file=sys.stderr)
        return 3
    except anthropic.APIConnectionError:
        print("Anthropic-API nicht erreichbar (Netzwerk)", file=sys.stderr)
        return 3
    except anthropic.AnthropicError as fehler:
        print(f"Anthropic-Bibliothek meldet: {fehler}"[:400].replace("\n", " "), file=sys.stderr)
        return 3
    except TypeError as fehler:
        # So meldet die Bibliothek, dass sie weder Schlüssel noch Anmeldung gefunden hat.
        if "authentication" not in str(fehler):
            raise
        print("Keine Zugangsdaten für die Anthropic-API gefunden "
              "(ANTHROPIC_API_KEY setzen oder `ant auth login` ausführen)", file=sys.stderr)
        return 3
    json.dump({"seiten": {str(n): t for n, t in ergebnis.items()}}, sys.stdout, ensure_ascii=False)
    return 0


if __name__ == "__main__":
    sys.exit(main())
