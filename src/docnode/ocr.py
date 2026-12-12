"""Schritt 2b: OCR für Dateien ohne Textschicht.

PDFs laufen durch OCRmyPDF (das Tesseract aufruft), Bilder direkt durch Tesseract.
Alle Ausgaben landen in einem temporären Arbeitsordner außerhalb des Quellordners.
Die Quelldatei wird nur gelesen.
"""

from __future__ import annotations

import importlib.util
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from .einlesen import BILDER
from .text import MIN_ZEICHEN_JE_SEITE, sichtbare_zeichen
from .typen import Seite

SPRACHEN = "deu+eng"


class OcrFehler(RuntimeError):
    pass


def verfuegbar() -> bool:
    return shutil.which("tesseract") is not None and importlib.util.find_spec("ocrmypdf") is not None


def ocr(
    pfad: Path,
    vorhandene_seiten: list[Seite] | None = None,
    *,
    sprachen: str = SPRACHEN,
    jobs: int | None = None,
    zeitlimit: float = 1800,
) -> tuple[list[Seite], int]:
    """Erkennt Text. Gibt (Seiten, Anzahl per OCR gelesener Seiten) zurück.

    Bei PDFs mit teilweiser Textschicht bleibt der vorhandene Text der Seiten
    erhalten, nur die leeren Seiten kommen aus der OCR.
    """
    if Path(pfad).suffix.lower() in BILDER:
        seiten = _ocr_bild(pfad, sprachen, zeitlimit)
        return seiten, len(seiten)
    return _ocr_pdf(pfad, vorhandene_seiten or [], sprachen, jobs, zeitlimit)


def _starte(befehl: list[str], zeitlimit: float) -> subprocess.CompletedProcess:
    # Ohne diese Grenze blockieren sich parallele Tesseract-Prozesse gegenseitig (OpenMP).
    umgebung = dict(os.environ, OMP_THREAD_LIMIT="1")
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
