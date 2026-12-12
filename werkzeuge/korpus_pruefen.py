#!/usr/bin/env python
"""Prüft den erzeugten Testkorpus und die Fragendatei.

Aufruf:
    python werkzeuge/korpus_pruefen.py [--ziel testdaten/korpus] [--fragen testdaten/fragen.csv]
                                       [--ocr 8|alle|0] [--zweimal]

Prüfungen:
  1. Fragendatei: Kopfzeile, Anzahl, Arten, keine doppelten Fragen, jede
     erwartete Datei existiert, Verteilung auf Dateitypen, Dateiname nicht verraten.
  2. Gescannte PDFs haben keine Textschicht, Text-PDFs haben eine (pdftotext).
  3. OCR-Stichprobe mit tesseract (deu+eng): Anteil der Wörter des Quelltexts,
     die im OCR-Ergebnis wiedergefunden werden.
  4. Umschriebene Fragen: kein Inhaltswort (und nicht dessen erste fünf
     Buchstaben) kommt im Quelltext des Zieldokuments vor.
  5. Mit --zweimal: zweiter Lauf des Erzeugers in ein temporäres Verzeichnis,
     Vergleich aller Dateien über SHA-256.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import os
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import korpus_erzeugen as erz  # noqa: E402
import korpus_inhalte as inhalte  # noqa: E402

WURZEL = Path(__file__).resolve().parent.parent

# Funktionswörter, die nicht als Inhaltswörter zählen (deutsch und englisch).
STOPP = set("""
aber alle allem allen aller alles also auch beim bereits dann damit dass dein deine dem denn dessen diese diesem diesen
dieser dieses doch dort durch eine einem einen einer eines etwas euch eure haben habe hast hatte hatten hier hoch
ihre ihrem ihren ihrer ihres immer jede jedem jeden jeder jedes jemand jemandem kann kannst können könnte lange laut
mehr mein meine meinem meinen meiner mich nach nicht nichts noch oder ohne sehr sein seine seinem seinen seiner seit
sich sind soll sollen sollte über unser unsere unserem unseren unserer unter viel viele vielen vom wann warum weil
welche welchem welchen welcher welches wenn werden wird wieder wieso wohin woher wollen wurde wurden zwischen muss
müssen musste mussten darf dürfen durfte gibt wird hätte wäre man mit von vor bei bis das der die den des ein und
what which when where does have will with from that this they their there much many under every been were would
should could about into than then them your more most some after before
""".split())
# Kleine Ausnahmeliste für unvermeidbare Allerweltswörter in umschriebenen Fragen (derzeit leer).
AUSNAHMEN: set[str] = set()

WORT_RE = re.compile(r"[a-zäöüßčćžšđ]+")


def inhaltswoerter(frage: str) -> list[str]:
    return [w for w in WORT_RE.findall(frage.lower()) if len(w) >= 4 and w not in STOPP and w not in AUSNAHMEN]


def sha(pfad: Path) -> str:
    return hashlib.sha256(pfad.read_bytes()).hexdigest()


def pdftotext(pfad: Path) -> str:
    return subprocess.run(["pdftotext", "-layout", str(pfad), "-"], capture_output=True, text=True, check=True).stdout


def ocr_bilder(dok: dict, pfad: Path, tmp: Path) -> list[Path]:
    """Liefert die Bilddateien eines Scans oder Fotos für tesseract."""
    if dok["art"] == "foto":
        return [pfad]
    from pypdf import PdfReader

    bilder = []
    for nr, seite in enumerate(PdfReader(str(pfad)).pages):
        ziel = tmp / f"{hashlib.md5(dok['pfad'].encode()).hexdigest()}_{nr}.jpg"
        ziel.write_bytes(seite.images[0].data)
        bilder.append(ziel)
    return bilder


def ocr_treffer(dok: dict, pfad: Path, tmp: Path) -> tuple[float, int]:
    text = ""
    for bild in ocr_bilder(dok, pfad, tmp):
        # OMP_THREAD_LIMIT=1: mehrere tesseract-Prozesse nebeneinander bremsen sich sonst
        # über OpenMP gegenseitig fast bis zum Stillstand aus.
        text += subprocess.run(["tesseract", str(bild), "stdout", "-l", "deu+eng"], capture_output=True, text=True,
                               env={**os.environ, "OMP_THREAD_LIMIT": "1"}, timeout=300).stdout + "\n"
    erkannt = set(WORT_RE.findall(text.lower()))
    soll = {w for w in WORT_RE.findall(erz.quelltext(dok).lower()) if len(w) >= 4}
    return (len(soll & erkannt) / max(1, len(soll)), len(text.strip()))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--ziel", default=str(WURZEL / "testdaten" / "korpus"))
    ap.add_argument("--fragen", default=str(WURZEL / "testdaten" / "fragen.csv"))
    ap.add_argument("--ocr", default="8", help="Anzahl der OCR-Stichproben, 'alle' oder 0")
    ap.add_argument("--zweimal", action="store_true", help="zweiten Erzeugerlauf vergleichen")
    a = ap.parse_args()
    ziel = Path(a.ziel)
    fehler: list[str] = []
    doks = {d["pfad"]: d for d in inhalte.DOKUMENTE}

    # --- Bestand ------------------------------------------------------------
    vorhanden = sorted(str(p.relative_to(ziel)).replace("\\", "/") for p in ziel.rglob("*") if p.is_file())
    if set(vorhanden) != set(doks):
        fehler.append(f"Dateibestand weicht ab: {sorted(set(vorhanden) ^ set(doks))[:5]}")
    je_art: dict[str, int] = {}
    for d in doks.values():
        je_art[d["art"]] = je_art.get(d["art"], 0) + 1
    groesse = sum((ziel / p).stat().st_size for p in vorhanden)
    print(f"Dateien: {len(vorhanden)}  " + ", ".join(f"{k}={v}" for k, v in sorted(je_art.items())))
    print(f"Gesamtgröße: {groesse / 1e6:.2f} MB")
    if groesse > 25e6:
        fehler.append("Korpus größer als 25 MB")

    # --- PDFs: Textschicht und Seiten ---------------------------------------
    from pypdf import PdfReader

    seiten_text = seiten_scan = 0
    for pfad, d in doks.items():
        if d["art"] not in ("pdf", "scan"):
            continue
        n = len(PdfReader(str(ziel / pfad)).pages)
        zeichen = len(re.sub(r"\s", "", pdftotext(ziel / pfad)))
        if d["art"] == "scan":
            seiten_scan += n
            if zeichen > 5:
                fehler.append(f"Scan mit Textschicht ({zeichen} Zeichen): {pfad}")
        else:
            seiten_text += n
            if zeichen < 300:
                fehler.append(f"Text-PDF ohne brauchbare Textschicht ({zeichen} Zeichen): {pfad}")
    fotos = je_art.get("foto", 0)
    print(f"PDF-Seiten: {seiten_text + seiten_scan} (Text-PDF {seiten_text}, Scan {seiten_scan}); dazu {fotos} Fotos; "
          f"Bildseiten für OCR insgesamt {seiten_scan + fotos}")
    mehrseitig = sum(1 for p, d in doks.items() if d["art"] in ("pdf", "scan") and len(PdfReader(str(ziel / p)).pages) > 1)
    print(f"mehrseitige PDFs: {mehrseitig}")

    # --- Fragen -------------------------------------------------------------
    with open(a.fragen, encoding="utf-8", newline="") as f:
        zeilen = list(csv.reader(f))
    if zeilen[0] != ["frage", "erwartete_datei", "art"]:
        fehler.append(f"falsche Kopfzeile: {zeilen[0]}")
    fragen = zeilen[1:]
    arten = [z[2] for z in fragen]
    print(f"Fragen: {len(fragen)}  wortgleich={arten.count('wortgleich')}  umschrieben={arten.count('umschrieben')}")
    if len(fragen) != 80 or arten.count("wortgleich") != 40 or arten.count("umschrieben") != 40:
        fehler.append("Anzahl oder Aufteilung der Fragen stimmt nicht")
    if len({z[0].strip().lower() for z in fragen}) != len(fragen):
        fehler.append("doppelte Fragen")
    ziel_typ = {"scan": 0, "foto": 0, "office": 0, "pdf": 0, "txt": 0}
    nn = 0
    for frage, datei, art in fragen:
        if datei not in doks or not (ziel / datei).is_file():
            fehler.append(f"erwartete Datei fehlt: {datei}")
            continue
        d = doks[datei]
        ziel_typ["office" if d["art"] in ("docx", "xlsx", "pptx") else d["art"]] += 1
        nn += bool(d.get("nn"))
        stamm = Path(datei).stem.lower()
        if stamm in frage.lower() or Path(datei).name.lower() in frage.lower():
            fehler.append(f"Frage verrät den Dateinamen: {frage!r}")
        text = erz.quelltext(d).lower()
        woerter = inhaltswoerter(frage)
        if art == "umschrieben":
            treffer = [w for w in woerter if w in text or w[:5] in text]
            if treffer:
                fehler.append(f"umschrieben, aber Wörter im Dokument {treffer}: {frage!r} -> {datei}")
        else:
            drin = [w for w in woerter if w in text]
            if len(drin) < max(1, round(0.6 * len(woerter))):
                fehler.append(f"wortgleich, aber nur {len(drin)}/{len(woerter)} Wörter im Dokument: {frage!r}")
    print(f"Fragenziele: Scan/Foto={ziel_typ['scan'] + ziel_typ['foto']} (Scan {ziel_typ['scan']}, Foto {ziel_typ['foto']}), "
          f"Office={ziel_typ['office']}, Text-PDF={ziel_typ['pdf']}, TXT={ziel_typ['txt']}; "
          f"auf nichtssagende Dateinamen: {nn}")
    if ziel_typ["scan"] + ziel_typ["foto"] < 25:
        fehler.append("weniger als 25 Fragen auf Scans/Fotos")
    if ziel_typ["office"] < 20:
        fehler.append("weniger als 20 Fragen auf Office-Dateien")
    if nn < 40:
        fehler.append("weniger als 40 Fragen auf nichtssagende Dateinamen")
    je_datei: dict[str, int] = {}
    for _, datei, _ in fragen:
        je_datei[datei] = je_datei.get(datei, 0) + 1
    print(f"Zieldokumente: {len(je_datei)} verschiedene, höchstens {max(je_datei.values())} Fragen je Dokument")

    # --- OCR-Stichprobe -----------------------------------------------------
    bildhaft = [d for d in doks.values() if d["art"] in ("scan", "foto")]
    if a.ocr != "0":
        if a.ocr == "alle":
            probe = bildhaft
        else:
            schlecht = [d for d in bildhaft if d.get("guete", "normal") != "normal"]
            rest = [d for d in bildhaft if d.get("guete", "normal") == "normal"]
            n = max(0, int(a.ocr) - len(schlecht))
            schritt = max(1, len(rest) // max(1, n))
            probe = schlecht + rest[::schritt][:n]
        with tempfile.TemporaryDirectory() as tmp, ThreadPoolExecutor(4) as pool:
            ergebnisse = list(pool.map(lambda d: ocr_treffer(d, ziel / d["pfad"], Path(tmp)), probe))
        print(f"OCR-Stichprobe ({len(probe)} Dateien), Anteil wiedererkannter Quellwörter (ab 4 Buchstaben):")
        for d, (quote, laenge) in sorted(zip(probe, ergebnisse), key=lambda x: x[1][0]):
            guete = d.get("guete", "normal") if d["art"] == "scan" else "foto"
            print(f"   {quote:5.1%}  {guete:8s} {laenge:6d} Zeichen  {d['pfad']}")
            if laenge < 100:
                fehler.append(f"OCR praktisch leer: {d['pfad']}")
            elif guete == "normal" and quote < 0.85:
                fehler.append(f"OCR bei normalem Scan zu schlecht ({quote:.0%}): {d['pfad']}")
            elif guete == "foto" and quote < 0.60:
                fehler.append(f"OCR bei Foto zu schlecht ({quote:.0%}): {d['pfad']}")

    # --- Zweiter Lauf -------------------------------------------------------
    if a.zweimal:
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run([sys.executable, str(Path(__file__).with_name("korpus_erzeugen.py")), "--ziel", tmp + "/korpus",
                            "--fragen", tmp + "/fragen.csv"], check=True, capture_output=True)
            abweichend = [p for p in vorhanden if not (Path(tmp) / "korpus" / p).is_file()
                          or sha(Path(tmp) / "korpus" / p) != sha(ziel / p)]
            if sha(Path(tmp) / "fragen.csv") != sha(Path(a.fragen)):
                abweichend.append("fragen.csv")
            anzahl_neu = sum(1 for p in (Path(tmp) / "korpus").rglob("*") if p.is_file())
        print(f"Zweiter Lauf: {anzahl_neu} Dateien, {len(abweichend)} weichen ab (SHA-256)")
        if abweichend or anzahl_neu != len(vorhanden):
            fehler.append(f"zweiter Lauf weicht ab: {abweichend[:8]}")

    print()
    if fehler:
        print(f"{len(fehler)} FEHLER:")
        for f_ in fehler:
            print("  -", f_)
        return 1
    print("Alle Prüfungen bestanden.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
