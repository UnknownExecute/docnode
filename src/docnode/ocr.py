"""Schritt 2b: OCR für Dateien ohne Textschicht.

Die OCR-Quelle ist einstellbar:

- `lokal` (Standard): PDFs laufen durch OCRmyPDF (das Tesseract aufruft), Bilder direkt
  durch Tesseract. Nichts verlässt den Rechner.
- `claude`: Die Seiten ohne Textschicht gehen an die Anthropic-API. Das ist ein
  Cloud-Dienst und nur aktiv, wenn es ausdrücklich verlangt wird. Der Aufruf läuft in
  einem eigenen Hilfsprozess (`ocr_claude.py`), der Hauptprozess bleibt vom Netz getrennt.

Alle Ausgaben landen in einem temporären Arbeitsordner außerhalb des Quellordners.
Die Quelldatei wird nur gelesen.

`ocr_parallel` verarbeitet mehrere Dateien gleichzeitig und verteilt dabei die
Prozessorkerne: Eine Datei bekommt so viele Kerne, wie sie Seiten ohne Text hat.
"""

from __future__ import annotations

import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from . import netzsperre
from .einlesen import BILDER
from .text import MIN_ZEICHEN_JE_SEITE, sichtbare_zeichen
from .typen import OcrErgebnis, Seite

SPRACHEN = "deu+eng"
QUELLEN = ("lokal", "claude")
CLAUDE_MODELL = "claude-opus-5-5"
# So viele Dateien gehen gleichzeitig an die Anthropic-API.
CLAUDE_GLEICHZEITIG = 4


class OcrFehler(RuntimeError):
    pass


def verfuegbar() -> bool:
    return shutil.which("tesseract") is not None and importlib.util.find_spec("ocrmypdf") is not None


def claude_installiert() -> bool:
    return importlib.util.find_spec("anthropic") is not None


def pruefe_quelle(quelle: str) -> None:
    if quelle not in QUELLEN:
        raise ValueError(f"Unbekannte OCR-Quelle '{quelle}'. Möglich: {', '.join(QUELLEN)}.")


def _fehlende_seiten(pfad: Path, vorhandene: list[Seite]) -> list[int]:
    """Nummern der Seiten, die noch Text brauchen. Leer heißt: alle (Bild, unlesbares PDF)."""
    if Path(pfad).suffix.lower() in BILDER:
        return []
    return [s.nummer for s in vorhandene if sichtbare_zeichen(s.text) < MIN_ZEICHEN_JE_SEITE]


def ocr(
    pfad: Path,
    vorhandene_seiten: list[Seite] | None = None,
    *,
    quelle: str = "lokal",
    sprachen: str = SPRACHEN,
    jobs: int | None = None,
    zeitlimit: float = 1800,
    claude_modell: str = CLAUDE_MODELL,
) -> tuple[list[Seite], int]:
    """Erkennt Text. Gibt (Seiten, Anzahl per OCR gelesener Seiten) zurück.

    Bei PDFs mit teilweiser Textschicht bleibt der vorhandene Text der Seiten
    erhalten, nur die leeren Seiten kommen aus der OCR.
    """
    pruefe_quelle(quelle)
    if quelle == "claude":
        return _ocr_claude(pfad, vorhandene_seiten or [], claude_modell, zeitlimit)
    if Path(pfad).suffix.lower() in BILDER:
        seiten = _ocr_bild(pfad, sprachen, zeitlimit)
        return seiten, len(seiten)
    return _ocr_pdf(pfad, vorhandene_seiten or [], sprachen, jobs, zeitlimit)


class _Kernbudget:
    """Verteilt eine feste Zahl von Plätzen (Kerne oder gleichzeitige Anfragen)."""

    def __init__(self, gesamt: int):
        self.gesamt = max(1, gesamt)
        self._frei = self.gesamt
        self._bedingung = threading.Condition()

    def nimm(self, anzahl: int) -> int:
        anzahl = max(1, min(anzahl, self.gesamt))
        with self._bedingung:
            while self._frei < anzahl:
                self._bedingung.wait()
            self._frei -= anzahl
        return anzahl

    def gib(self, anzahl: int) -> None:
        with self._bedingung:
            self._frei += anzahl
            self._bedingung.notify_all()


def ocr_parallel(
    auftraege: list[tuple[Path, list[Seite]]],
    *,
    quelle: str = "lokal",
    kerne: int | None = None,
    sprachen: str = SPRACHEN,
    zeitlimit: float = 1800,
    claude_modell: str = CLAUDE_MODELL,
) -> list[OcrErgebnis]:
    """OCR für mehrere Dateien gleichzeitig. Ergebnisse in der Reihenfolge der Aufträge.

    Lokal teilen sich die Dateien die Kerne: einseitige Scans laufen nebeneinander,
    ein langes PDF bekommt mehrere Kerne für seine Seiten. Ein Fehler an einer Datei
    steht in ihrem Ergebnis und stoppt die anderen nicht.
    """
    pruefe_quelle(quelle)
    if not auftraege:
        return []
    if quelle == "claude":
        budget = _Kernbudget(CLAUDE_GLEICHZEITIG)
    else:
        budget = _Kernbudget(kerne or os.cpu_count() or 1)

    def bearbeite(auftrag: tuple[Path, list[Seite]]) -> OcrErgebnis:
        pfad, vorhandene = auftrag
        if quelle == "claude" or Path(pfad).suffix.lower() in BILDER:
            bedarf = 1
        else:
            bedarf = len(_fehlende_seiten(pfad, vorhandene)) or budget.gesamt
        plaetze = budget.nimm(bedarf)
        start = time.perf_counter()
        try:
            seiten, ocr_seiten = ocr(pfad, vorhandene, quelle=quelle, sprachen=sprachen,
                                     jobs=plaetze, zeitlimit=zeitlimit,
                                     claude_modell=claude_modell)
            return OcrErgebnis(seiten, ocr_seiten, time.perf_counter() - start)
        except OcrFehler as fehler:
            return OcrErgebnis([], 0, time.perf_counter() - start, str(fehler))
        finally:
            budget.gib(plaetze)

    with ThreadPoolExecutor(max_workers=min(budget.gesamt, len(auftraege))) as becken:
        return list(becken.map(bearbeite, auftraege))


def _ocr_claude(
    pfad: Path, vorhandene: list[Seite], modell: str, zeitlimit: float
) -> tuple[list[Seite], int]:
    """Startet den Hilfsprozess für die Cloud-OCR. Nur er spricht mit dem Netz."""
    befehl = [sys.executable, "-m", "docnode.ocr_claude", "--modell", modell]
    fehlend = _fehlende_seiten(pfad, vorhandene)
    if fehlend:
        befehl += ["--seiten", ",".join(str(n) for n in fehlend)]
    befehl.append(str(pfad))
    lauf = _starte(befehl, zeitlimit, mit_netz=True)
    if lauf.returncode != 0:
        meldung = lauf.stderr.decode("utf-8", "replace").strip().splitlines()
        raise OcrFehler("Claude: " + (meldung[-1][-500:] if meldung else f"Code {lauf.returncode}"))
    try:
        erkannt = {int(n): t for n, t in json.loads(lauf.stdout.decode("utf-8"))["seiten"].items()}
    except (ValueError, KeyError, TypeError) as fehler:
        raise OcrFehler("Claude: Antwort des Hilfsprozesses nicht lesbar") from fehler

    alt = {s.nummer: s.text for s in vorhandene}
    seiten = [Seite(n, erkannt.get(n, alt.get(n, ""))) for n in sorted(set(alt) | set(erkannt))]
    return seiten, len(erkannt)


def _starte(befehl: list[str], zeitlimit: float, *, mit_netz: bool = False) -> subprocess.CompletedProcess:
    # Ohne diese Grenze blockieren sich parallele Tesseract-Prozesse gegenseitig (OpenMP).
    umgebung = dict(os.environ, OMP_THREAD_LIMIT="1")
    if mit_netz:
        # Die Netzsperre vergisst Proxy-Angaben. Nur der Hilfsprozess der Cloud-OCR
        # bekommt sie zurück, sonst erreicht er hinter einem Firmenproxy die API nicht.
        umgebung.update(netzsperre.gemerkte_proxys())
    try:
        return subprocess.run(befehl, capture_output=True, timeout=zeitlimit, env=umgebung)
    except FileNotFoundError as fehler:
        raise OcrFehler(f"Programm fehlt: {befehl[0]}") from fehler
    except subprocess.TimeoutExpired as fehler:
        raise OcrFehler(f"Zeitlimit von {zeitlimit:.0f} s überschritten") from fehler


def _ocr_bild(pfad: Path, sprachen: str, zeitlimit: float) -> list[Seite]:
    lauf = _starte(["tesseract", str(pfad), "stdout", "-l", sprachen], zeitlimit)
    if lauf.returncode != 0:
        raise OcrFehler(lauf.stderr.decode("utf-8", "replace")[-500:])
    text = lauf.stdout.decode("utf-8", "replace")
    teile = [t for t in text.split("\f")]
    if teile and not teile[-1].strip():
        teile = teile[:-1]
    return [Seite(i, t) for i, t in enumerate(teile or [""], start=1)]


def _ocr_pdf(
    pfad: Path,
    vorhandene: list[Seite],
    sprachen: str,
    jobs: int | None,
    zeitlimit: float,
) -> tuple[list[Seite], int]:
    with tempfile.TemporaryDirectory(prefix="docnode-ocr-") as arbeit:
        ausgabe = Path(arbeit) / "aus.pdf"
        beitext = Path(arbeit) / "text.txt"
        befehl = [
            sys.executable, "-m", "ocrmypdf",
            "--quiet",
            "--skip-text",  # Seiten mit Textschicht überspringen
            "--rotate-pages",
            "--deskew",
            "--optimize", "0",
            "--output-type", "pdf",
            "-l", sprachen,
            "--sidecar", str(beitext),
        ]
        if jobs:
            befehl += ["--jobs", str(jobs)]
        befehl += [str(pfad), str(ausgabe)]
        lauf = _starte(befehl, zeitlimit)
        if lauf.returncode != 0 or not beitext.exists():
            raise OcrFehler(
                f"ocrmypdf endete mit Code {lauf.returncode}: "
                + lauf.stderr.decode("utf-8", "replace")[-500:]
            )
        roh = beitext.read_text(encoding="utf-8", errors="replace")
    ocr_texte = roh.split("\f")
    if ocr_texte and not ocr_texte[-1].strip() and len(ocr_texte) > max(1, len(vorhandene)):
        ocr_texte = ocr_texte[:-1]

    anzahl = max(len(ocr_texte), len(vorhandene))
    seiten: list[Seite] = []
    ocr_seiten = 0
    for i in range(anzahl):
        alt = vorhandene[i].text if i < len(vorhandene) else ""
        neu = ocr_texte[i] if i < len(ocr_texte) else ""
        if sichtbare_zeichen(alt) >= MIN_ZEICHEN_JE_SEITE:
            seiten.append(Seite(i + 1, alt))
        else:
            if "[OCR skipped on page" in neu:
                neu = alt
            seiten.append(Seite(i + 1, neu))
            ocr_seiten += 1
    return seiten, ocr_seiten
