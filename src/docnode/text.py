"""Schritt 2a: vorhandenen Text aus PDF, Office und Textdateien lesen."""

from __future__ import annotations

import logging
from pathlib import Path

from .einlesen import BILDER, PDF
from .typen import Seite

# Eine PDF-Seite mit weniger sichtbaren Zeichen gilt als "ohne Textschicht".
MIN_ZEICHEN_JE_SEITE = 30

logging.getLogger("pypdf").setLevel(logging.ERROR)


class TextFehler(RuntimeError):
    pass


def lies_text(pfad: Path) -> list[Seite]:
    """Liest den vorhandenen Text. Bilder liefern eine leere Liste (nur OCR)."""
    endung = Path(pfad).suffix.lower()
    try:
        if endung in PDF:
            return _lies_pdf(pfad)
        if endung == ".docx":
            return _lies_docx(pfad)
        if endung == ".xlsx":
            return _lies_xlsx(pfad)
        if endung == ".pptx":
            return _lies_pptx(pfad)
        if endung in BILDER:
            return []
        return _lies_textdatei(pfad)
    except TextFehler:
        raise
    except Exception as fehler:  # beschädigte Dateien dürfen den Lauf nicht stoppen
        raise TextFehler(f"{type(fehler).__name__}: {fehler}") from fehler


def sichtbare_zeichen(text: str) -> int:
    return sum(1 for z in text if not z.isspace())


def braucht_ocr(pfad: Path, seiten: list[Seite]) -> bool:
    """OCR nur für Dateien ohne Textschicht: Bilder immer, PDFs wenn mindestens
    eine Seite praktisch keinen Text hat. Office- und Textdateien nie."""
    endung = Path(pfad).suffix.lower()
    if endung in BILDER:
        return True
    if endung in PDF:
        return not seiten or any(
            sichtbare_zeichen(s.text) < MIN_ZEICHEN_JE_SEITE for s in seiten
        )
    return False


def _lies_pdf(pfad: Path) -> list[Seite]:
    from pypdf import PdfReader

    with open(pfad, "rb") as f:
        leser = PdfReader(f)
        if leser.is_encrypted and not leser.decrypt(""):
            raise TextFehler("PDF ist mit Kennwort geschützt")
        seiten = []
        for nummer, seite in enumerate(leser.pages, start=1):
            try:
                text = seite.extract_text() or ""
            except Exception:
                text = ""  # einzelne kaputte Seite: später per OCR versuchen
            seiten.append(Seite(nummer, text))
        return seiten


def _lies_docx(pfad: Path) -> list[Seite]:
    import docx

    with open(pfad, "rb") as f:
        dokument = docx.Document(f)
    teile: list[str] = []
    gesehen: set[str] = set()
    for bereich in dokument.sections:
        for kopf_fuss in (bereich.header, bereich.footer):
            for absatz in kopf_fuss.paragraphs:
                t = absatz.text.strip()
                if t and t not in gesehen:
                    gesehen.add(t)
                    teile.append(t)
    # Absätze und Tabellen in der Reihenfolge des Dokuments
    from docx.table import Table
    from docx.text.paragraph import Paragraph

    for element in dokument.element.body.iterchildren():
        if element.tag.endswith("}p"):
            t = Paragraph(element, dokument).text.strip()
            if t:
                teile.append(t)
        elif element.tag.endswith("}tbl"):
            for zeile in Table(element, dokument).rows:
                zellen = []
                for zelle in zeile.cells:
                    t = zelle.text.strip()
                    if t and (not zellen or zellen[-1] != t):  # verbundene Zellen
                        zellen.append(t)
                if zellen:
                    teile.append(" | ".join(zellen))
    return [Seite(1, "\n\n".join(teile))]


def _lies_xlsx(pfad: Path) -> list[Seite]:
    import openpyxl

    with open(pfad, "rb") as f:
        mappe = openpyxl.load_workbook(f, read_only=True, data_only=True)
        seiten = []
        for nummer, blatt in enumerate(mappe.worksheets, start=1):
            zeilen = [blatt.title]
            for zeile in blatt.iter_rows(values_only=True):
                zellen = [str(w).strip() for w in zeile if w is not None and str(w).strip()]
                if zellen:
                    zeilen.append(" | ".join(zellen))
            seiten.append(Seite(nummer, "\n".join(zeilen)))
        mappe.close()
    return seiten


def _lies_pptx(pfad: Path) -> list[Seite]:
    from pptx import Presentation

    with open(pfad, "rb") as f:
        praesentation = Presentation(f)
    seiten = []
    for nummer, folie in enumerate(praesentation.slides, start=1):
        teile: list[str] = []
        for form in folie.shapes:
            if form.has_text_frame and form.text_frame.text.strip():
                teile.append(form.text_frame.text.strip())
            if getattr(form, "has_table", False) and form.has_table:
                for zeile in form.table.rows:
                    zellen = [z.text.strip() for z in zeile.cells if z.text.strip()]
                    if zellen:
                        teile.append(" | ".join(zellen))
        if folie.has_notes_slide:
            notiz = folie.notes_slide.notes_text_frame.text.strip()
            if notiz:
                teile.append(notiz)
        seiten.append(Seite(nummer, "\n\n".join(teile)))
    return seiten


def _lies_textdatei(pfad: Path) -> list[Seite]:
    with open(pfad, "rb") as f:
        roh = f.read()
    for kodierung in ("utf-8-sig", "cp1252"):
        try:
            return [Seite(1, roh.decode(kodierung))]
        except UnicodeDecodeError:
            continue
    return [Seite(1, roh.decode("latin-1", errors="replace"))]
