"""Gemeinsame Testdaten: ein kleiner Ordner mit je einer Datei pro Typ."""

from __future__ import annotations

import shutil
from pathlib import Path

import pytest

SCHRIFT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

from docnode import ocr as _ocr

hat_ocr = _ocr.verfuegbar()
braucht_ocr = pytest.mark.skipif(not hat_ocr, reason="tesseract/ocrmypdf fehlen")


def schreibe_text_pdf(pfad: Path, seiten: list[str]) -> None:
    from reportlab.lib.pagesizes import A4
    from reportlab.pdfgen import canvas

    c = canvas.Canvas(str(pfad), pagesize=A4)
    for text in seiten:
        y = 800
        for zeile in text.split("\n"):
            c.drawString(60, y, zeile)
            y -= 16
        c.showPage()
    c.save()


def zeichne_bild(text: str):
    from PIL import Image, ImageDraw, ImageFont

    bild = Image.new("L", (1654, 2339), 255)  # A4 bei 200 dpi
    stift = ImageDraw.Draw(bild)
    schrift = ImageFont.truetype(SCHRIFT, 36)
    y = 150
    for zeile in text.split("\n"):
        stift.text((120, y), zeile, font=schrift, fill=0)
        y += 54
    return bild


def schreibe_scan_pdf(pfad: Path, seiten: list[str]) -> None:
    import io

    import img2pdf

    bilder = []
    for text in seiten:
        puffer = io.BytesIO()
        zeichne_bild(text).save(puffer, format="PNG", dpi=(200, 200))
        bilder.append(puffer.getvalue())
    pfad.write_bytes(img2pdf.convert(bilder))


@pytest.fixture
def korpus(tmp_path: Path) -> Path:
    """Kleiner Quellordner ohne Scans (läuft auch ohne OCR-Programme)."""
    import docx
    import openpyxl
    from pptx import Presentation

    ordner = tmp_path / "korpus"
    (ordner / "vertraege").mkdir(parents=True)
    (ordner / ".versteckt").mkdir()
    (ordner / ".versteckt" / "geheim.txt").write_text("nicht einlesen")

    schreibe_text_pdf(
        ordner / "rechnung_holz.pdf",
        ["Rechnung Nr. 2024-0815\nSägewerk Tannhuber\nLieferung Fichtenbretter\nBetrag 1.234,50 Euro",
         "Zahlbar binnen 14 Tagen ohne Abzug."],
    )
    d = docx.Document()
    d.add_paragraph("Mietvertrag über die Lagerhalle in der Industriestraße 7.")
    d.add_paragraph("Die Kündigungsfrist beträgt sechs Monate zum Quartalsende.")
    tabelle = d.add_table(rows=1, cols=2)
    tabelle.rows[0].cells[0].text = "Monatsmiete"
    tabelle.rows[0].cells[1].text = "2.400 Euro"
    d.save(ordner / "vertraege" / "Dokument1.docx")

    mappe = openpyxl.Workbook()
    blatt = mappe.active
    blatt.title = "Preisliste"
    blatt.append(["Artikel", "Preis"])
    blatt.append(["Kupferrohr 15 mm", 8.9])
    mappe.save(ordner / "preise.xlsx")

    p = Presentation()
    folie = p.slides.add_slide(p.slide_layouts[1])
    folie.shapes.title.text = "Schulung Arbeitssicherheit"
    folie.placeholders[1].text = "Helmpflicht auf allen Baustellen"
    p.save(ordner / "schulung.pptx")

    (ordner / "notiz.txt").write_text("Der Heizkessel beim Kunden Grünwald wird im Oktober getauscht.",
                                      encoding="utf-8")
    (ordner / "programm.exe").write_bytes(b"MZ")
    return ordner
