#!/usr/bin/env python
"""Erzeugt die synthetischen Testbestände für Dokumentensuche und Klassifizierungsbericht.

Aufruf:
    python werkzeuge/korpus_erzeugen.py [--ziel testdaten/korpus] [--fragen testdaten/fragen.csv]
                                        [--ziel-bericht testdaten/korpus_bericht]
                                        [--einstufung testdaten/einstufung.csv]

Der Standardaufruf erzeugt beide Bestände: den ersten (``korpus``, Messlatte der
Suche mit ``fragen.csv``) und den zweiten (``korpus_bericht``, mit erfundenen
personenbezogenen Daten und Duplikaten) sowie die Erwartungsdatei
``einstufung.csv`` mit einer Zeile je Dokument beider Bestände.

Das Skript ist deterministisch: fester Zufalls-Seed je Dokument (abgeleitet aus
dem Dateipfad), keine Uhrzeit in Inhalt oder Metadaten. Zweimaliges Ausführen
ergibt bytegleiche Dateien.

Die Inhalte stehen als Daten in ``korpus_inhalte.py`` (bzw. im Paket
``inhalte/``). Jedes Dokument ist ein Wörterbuch mit ``pfad``, ``art`` und je
nach Art ``text`` (einfache Auszeichnung, siehe ``zerlegen``), ``blaetter``
(XLSX) oder ``folien`` (PPTX).

Arten:
    pdf   PDF mit Textschicht (reportlab)
    scan  Bild-PDF ohne Textschicht (Pillow -> Störungen -> img2pdf)
    foto  JPG/PNG, "Handyfoto eines Briefs"
    docx, xlsx, pptx, txt
    kopie bytegleiche Kopie einer schon erzeugten Datei; ``kopie_von`` nennt das
          Original als ``korpus/…`` oder ``korpus_bericht/…`` (nur zweiter Bestand)
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import re
import shutil
import sys
import zipfile
import zlib
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))

import korpus_inhalte as inhalte  # noqa: E402

SEED = 20240613
WURZEL = Path(__file__).resolve().parent.parent
SCHRIFTORDNER = Path("/usr/share/fonts/truetype/dejavu")
SCHRIFTEN = {
    "sans": ("DejaVuSans.ttf", "DejaVuSans-Bold.ttf"),
    "serif": ("DejaVuSerif.ttf", "DejaVuSerif-Bold.ttf"),
    "mono": ("DejaVuSansMono.ttf", "DejaVuSansMono-Bold.ttf"),
}
ERLAUBTE_ENDUNGEN = {".pdf", ".jpg", ".jpeg", ".png", ".docx", ".xlsx", ".pptx", ".txt"}
FESTES_DATUM = (2024, 1, 1, 0, 0, 0)

ZAHL_RE = re.compile(r"^[-+]?[\d.\s]*\d(,\d+)?\s*(EUR|€|%|h|Stk\.?|m|m²|kg|l|km)?$")


# ---------------------------------------------------------------------------
# Auszeichnung zerlegen
# ---------------------------------------------------------------------------
def zerlegen(text: str) -> list[tuple[str, object]]:
    """Zerlegt die einfache Auszeichnung in Blöcke.

    ``# ``  Überschrift, ``## `` Zwischenüberschrift, ``!! `` fette Zeile,
    ``>> `` rechtsbündige Zeile, ``| a | b |`` Tabellenzeile (erste Zeile =
    Kopf), ``===`` Seitenumbruch, Leerzeile = Absatzabstand. Jede andere Zeile
    ist eine eigene Textzeile, die bei Bedarf umbrochen wird.
    """
    bloecke: list[tuple[str, object]] = []
    tabelle = None
    for zeile in text.strip("\n").split("\n"):
        z = zeile.rstrip()
        if z.startswith("|"):
            zellen = [c.strip() for c in z.strip("|").split("|")]
            if tabelle is None:
                tabelle = []
                bloecke.append(("tab", tabelle))
            tabelle.append(zellen)
            continue
        tabelle = None
        if z == "===":
            bloecke.append(("umbruch", ""))
        elif z.startswith("# "):
            bloecke.append(("h1", z[2:]))
        elif z.startswith("## "):
            bloecke.append(("h2", z[3:]))
        elif z.startswith("!! "):
            bloecke.append(("fett", z[3:]))
        elif z.startswith(">> "):
            bloecke.append(("r", z[3:]))
        elif z == "":
            bloecke.append(("leer", ""))
        else:
            bloecke.append(("l", z))
    return bloecke


def quelltext(dok: dict) -> str:
    """Der Text, der in ein Dokument hineingeschrieben wird (für die Prüfungen)."""
    teile = [dok.get("text", ""), dok.get("kopfzeile", ""), dok.get("fusszeile", ""), dok.get("stempel", "")]
    for name, zeilen in dok.get("blaetter", []):
        teile.append(name)
        for zeile in zeilen:
            teile.append(" ".join("" if z is None else str(z) for z in zeile))
    for folie in dok.get("folien", []):
        teile.append(folie[0])
        teile.extend(folie[1])
    return "\n".join(t for t in teile if t)


def rng_fuer(pfad: str) -> np.random.Generator:
    """Eigener Zufallsgenerator je Dokument, unabhängig von der Reihenfolge."""
    return np.random.default_rng([SEED, zlib.crc32(pfad.encode("utf-8"))])


# ---------------------------------------------------------------------------
# Textseiten mit Pillow zeichnen (Grundlage für Scans und Fotos)
# ---------------------------------------------------------------------------
_SCHRIFT_CACHE: dict[tuple[str, int], ImageFont.FreeTypeFont] = {}


def schrift(datei: str, px: int) -> ImageFont.FreeTypeFont:
    key = (datei, px)
    if key not in _SCHRIFT_CACHE:
        _SCHRIFT_CACHE[key] = ImageFont.truetype(str(SCHRIFTORDNER / datei), px)
    return _SCHRIFT_CACHE[key]


def umbrechen(text: str, font, breite: float) -> list[str]:
    woerter = text.split(" ")
    zeilen, akt = [], ""
    for w in woerter:
        probe = w if not akt else akt + " " + w
        if font.getlength(probe) <= breite or not akt:
            akt = probe
        else:
            zeilen.append(akt)
            akt = w
    zeilen.append(akt)
    return zeilen


def spaltenbreiten(zeilen: list[list[str]], gesamt: float) -> list[float]:
    n = max(len(z) for z in zeilen)
    gewicht = [4.0] * n
    for nr, z in enumerate(zeilen):
        for i, zelle in enumerate(z):
            # Kopfzeile ist fett gesetzt und braucht etwas mehr Platz
            gewicht[i] = max(gewicht[i], min(len(zelle) * (1.3 if nr == 0 else 1.0), 46) + 3.5)
    s = sum(gewicht)
    return [gesamt * g / s for g in gewicht]


def seiten_zeichnen(dok: dict, dpi: int, pt: float | None = None) -> list[Image.Image]:
    """Rendert den Text eines Dokuments auf A4-Seiten (Graustufen)."""
    normal_datei, fett_datei = SCHRIFTEN[dok.get("schrift", "sans")]
    pt = pt or dok.get("pt", 11.0)
    px = round(pt / 72 * dpi)
    f_n, f_f = schrift(normal_datei, px), schrift(fett_datei, px)
    f_h1 = schrift(fett_datei, round(px * 1.5))
    f_h2 = schrift(fett_datei, round(px * 1.12))
    f_klein = schrift(normal_datei, round(px * 0.72))
    B, H = round(8.27 * dpi), round(11.69 * dpi)
    rand_l, rand_o = round(0.95 * dpi), round(0.85 * dpi)
    breite = B - 2 * rand_l
    zh = round(px * 1.38)
    unten = H - rand_o - (round(px * 1.6) if dok.get("fusszeile") else 0)

    seiten: list[Image.Image] = []
    zustand = {"img": None, "d": None, "y": 0}

    def neue_seite():
        img = Image.new("L", (B, H), 255)
        d = ImageDraw.Draw(img)
        if dok.get("fusszeile"):
            fz = dok["fusszeile"]
            y = H - rand_o
            d.line([(rand_l, y - round(px * 0.4)), (B - rand_l, y - round(px * 0.4))], fill=90, width=max(1, dpi // 150))
            for i, teil in enumerate(umbrechen(fz, f_klein, breite)):
                w = f_klein.getlength(teil)
                d.text(((B - w) / 2, y + i * round(px * 0.95)), teil, font=f_klein, fill=40)
        seiten.append(img)
        zustand.update(img=img, d=d, y=rand_o)

    def platz(hoehe: int):
        if zustand["y"] + hoehe > unten:
            neue_seite()

    neue_seite()
    for typ, inhalt in zerlegen(dok["text"]):
        d = zustand["d"]
        if typ == "umbruch":
            neue_seite()
        elif typ == "leer":
            zustand["y"] += round(zh * 0.55)
        elif typ in ("l", "fett", "h1", "h2"):
            font = {"l": f_n, "fett": f_f, "h1": f_h1, "h2": f_h2}[typ]
            hoehe = round(font.size * 1.38)
            if typ in ("h1", "h2"):
                zustand["y"] += round(zh * 0.25)
            for teil in umbrechen(inhalt, font, breite):
                platz(hoehe)
                zustand["d"].text((rand_l, zustand["y"]), teil, font=font, fill=0)
                zustand["y"] += hoehe
            if typ == "h1":
                zustand["y"] += round(zh * 0.3)
        elif typ == "r":
            platz(zh)
            w = f_n.getlength(inhalt)
            zustand["d"].text((B - rand_l - w, zustand["y"]), inhalt, font=f_n, fill=0)
            zustand["y"] += zh
        elif typ == "tab":
            zeilen = inhalt
            breiten = spaltenbreiten(zeilen, breite)
            polster = round(px * 0.55)
            for nr, zeile in enumerate(zeilen):
                font = f_f if nr == 0 else f_n
                gebrochen = [umbrechen(z, font, breiten[i] - 2 * polster) for i, z in enumerate(zeile)]
                hoehe = max(len(g) for g in gebrochen) * zh + polster
                platz(hoehe + 4)
                d = zustand["d"]
                x = rand_l
                for i, teile in enumerate(gebrochen):
                    rechts = nr > 0 and bool(ZAHL_RE.match(zeile[i])) and i > 0
                    for k, teil in enumerate(teile):
                        if rechts:
                            tx = x + breiten[i] - polster - font.getlength(teil)
                        else:
                            tx = x + polster
                        d.text((tx, zustand["y"] + k * zh), teil, font=font, fill=0)
                    x += breiten[i]
                zustand["y"] += hoehe
                dicke = max(1, dpi // 100) if nr == 0 else 1
                d.line([(rand_l, zustand["y"] - polster // 2), (B - rand_l, zustand["y"] - polster // 2)],
                       fill=0 if nr == 0 else 150, width=dicke)
            zustand["y"] += round(zh * 0.3)
    return seiten


def stempel_setzen(img: Image.Image, text: str, rng, dpi: int, pos=None) -> Image.Image:
    """Eingangsstempel: gedrehter Rahmen mit zwei bis drei Zeilen, grau."""
    zeilen = text.split("|")
    px = round(13 / 72 * dpi)
    font = schrift("DejaVuSans-Bold.ttf", px)
    bw = int(max(font.getlength(z) for z in zeilen)) + px * 2
    bh = int(len(zeilen) * px * 1.45 + px)
    st = Image.new("L", (bw, bh), 255)
    d = ImageDraw.Draw(st)
    ton = int(rng.integers(70, 120))
    d.rectangle([3, 3, bw - 4, bh - 4], outline=ton, width=max(2, dpi // 50))
    for i, z in enumerate(zeilen):
        w = font.getlength(z)
        d.text(((bw - w) / 2, px * 0.45 + i * px * 1.45), z, font=font, fill=ton)
    st = st.rotate(float(rng.uniform(-9, 9)), expand=True, fillcolor=255, resample=Image.BICUBIC)
    px_, py_ = pos or (0.56, 0.80)
    x = int(img.width * px_ + rng.integers(-20, 20))
    y = int(img.height * py_ + rng.integers(-20, 20))
    x = max(0, min(x, img.width - st.width))
    y = max(0, min(y, img.height - st.height))
    ausschnitt = img.crop((x, y, x + st.width, y + st.height))
    img.paste(ImageChops.darker(ausschnitt, st), (x, y))
    return img


def scan_effekt(img: Image.Image, rng, guete: str, staerke: float = 1.0) -> Image.Image:
    """Scan-Störungen: Drehung, Papierton, Rauschen, Unschärfe.

    ``guete``: "normal", "schlecht" (starkes Rauschen, flauer Kontrast) oder
    "fax" (hart geschwellt mit ausgefransten Kanten und Sprenkeln).
    """
    winkel = float(rng.uniform(0.5, 2.0)) * (1 if rng.random() < 0.5 else -1)
    img = img.rotate(winkel, resample=Image.BICUBIC, fillcolor=255)
    a = np.asarray(img, dtype=np.float32)
    h, w = a.shape
    if guete == "normal":
        papier = float(rng.uniform(236, 248))
        a = papier - (255.0 - a) * (papier - float(rng.uniform(25, 50))) / 255.0
        # leichter Helligkeitsabfall zu einer Kante hin
        verlauf = np.linspace(1.0, float(rng.uniform(0.94, 0.985)), w, dtype=np.float32)
        a = a * (verlauf if rng.random() < 0.5 else verlauf[::-1])[None, :]
        a += rng.normal(0, float(rng.uniform(4.0, 7.0)), a.shape).astype(np.float32)
        radius = float(rng.uniform(0.55, 0.85))
    elif guete == "schlecht":
        # Schwache Kopie: Toner fleckig verblasst, kräftiges Rauschen, unscharf
        papier = float(rng.uniform(208, 222))
        grob = rng.uniform(0.30, 1.0, (7, 5)).astype(np.float32)
        blass = np.asarray(Image.fromarray(grob).resize((w, h), Image.BICUBIC), dtype=np.float32)
        blass = np.clip(blass * staerke, 0.2, 1.0)
        a = papier - (255.0 - a) * blass * (papier - 60.0) / 255.0
        a += rng.normal(0, 13.0, a.shape).astype(np.float32)
        radius = 1.0
    else:  # fax
        a = np.asarray(Image.fromarray(a.astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.9)), dtype=np.float32)
        a += rng.normal(0, 34.0, a.shape).astype(np.float32)
        a = np.where(a < 150, 0.0, 255.0).astype(np.float32)
        sprenkel = rng.random(a.shape)
        a[sprenkel < 0.004] = 0.0
        a[sprenkel > 0.996] = 255.0
        radius = 0.45
    img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "L")
    return img.filter(ImageFilter.GaussianBlur(radius))


def jpeg_bytes(img: Image.Image, qualitaet: int, dpi: int) -> bytes:
    puffer = io.BytesIO()
    img.save(puffer, "JPEG", quality=qualitaet, dpi=(dpi, dpi), optimize=True)
    return puffer.getvalue()


def schreibe_scan(dok: dict, ziel: Path) -> int:
    import img2pdf

    rng = rng_fuer(dok["pfad"])
    guete = dok.get("guete", "normal")
    dpi = 200 if guete == "normal" else 120
    bilder = []
    for nr, seite in enumerate(seiten_zeichnen(dok, dpi)):
        if nr == 0 and dok.get("stempel"):
            seite = stempel_setzen(seite, dok["stempel"], rng, dpi, dok.get("stempel_pos"))
        seite = scan_effekt(seite, rng, guete, dok.get("staerke", 1.0))
        q = {"normal": int(rng.integers(42, 56)), "schlecht": 30, "fax": 38}[guete]
        bilder.append(jpeg_bytes(seite, q, dpi))
    daten = img2pdf.convert(bilder, nodate=True)
    # img2pdf vergibt eine zufällige Dokument-ID; durch eine aus dem Inhalt abgeleitete ersetzen
    kennung = hashlib.md5(b"".join(bilder)).hexdigest().encode("ascii")
    daten = re.sub(rb"/ID \[<[0-9a-fA-F]{32}><[0-9a-fA-F]{32}>\]", b"/ID [<" + kennung + b"><" + kennung + b">]", daten)
    ziel.write_bytes(daten)
    return len(bilder)


def schreibe_foto(dok: dict, ziel: Path) -> int:
    """Handyfoto: Blatt auf Tischplatte, stärker gedreht, perspektivisch
    verzerrt, Helligkeitsverlauf, Rauschen."""
    rng = rng_fuer(dok["pfad"])
    dpi = 150
    seite = seiten_zeichnen(dok, dpi, pt=dok.get("pt", 12.5))[0]
    if dok.get("stempel"):
        seite = stempel_setzen(seite, dok["stempel"], rng, dpi, dok.get("stempel_pos"))
    W, H = seite.size
    rand = int(0.07 * W)
    tisch = int(rng.integers(55, 110))
    bild = Image.new("L", (W + 2 * rand, H + 2 * rand), tisch)
    bild.paste(seite, (rand, rand))
    winkel = float(rng.uniform(2.0, 4.5)) * (1 if rng.random() < 0.5 else -1)
    bild = bild.rotate(winkel, resample=Image.BICUBIC, fillcolor=tisch)
    bw, bh = bild.size
    v = lambda: float(rng.uniform(0.0, 0.035))  # noqa: E731
    # Quellviereck (NW, SW, SO, NO) leicht nach innen versetzt -> Perspektive
    quad = (v() * bw, v() * bh, v() * bw, bh - v() * bh, bw - v() * bw, bh - v() * bh, bw - v() * bw, v() * bh)
    bild = bild.transform((bw, bh), Image.QUAD, quad, resample=Image.BICUBIC, fillcolor=tisch)
    a = np.asarray(bild, dtype=np.float32)
    a = 232.0 - (255.0 - a) * (232.0 - 30.0) / 255.0
    # Helligkeitsverlauf schräg über das Bild (Fensterlicht von einer Seite)
    yy, xx = np.mgrid[0:bh, 0:bw].astype(np.float32)
    richtung = float(rng.uniform(0, 2 * np.pi))
    t = (np.cos(richtung) * xx / bw + np.sin(richtung) * yy / bh)
    t = (t - t.min()) / (t.max() - t.min())
    a *= (float(rng.uniform(0.66, 0.76)) + (1.04 - 0.72) * t)
    png = ziel.suffix.lower() == ".png"
    if png:
        # PNG wie aus einer Scan-App: wenig Rauschen, auf wenige Graustufen reduziert
        a = np.asarray(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.7)),
                       dtype=np.float32)
        a = np.round(a / 16.0) * 16.0
        Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "L").save(ziel, "PNG", optimize=True)
        return 1
    a += rng.normal(0, 5.0, a.shape).astype(np.float32)
    grau = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "L").filter(ImageFilter.GaussianBlur(0.8))
    g = np.asarray(grau, dtype=np.float32)
    # leicht warmer Farbstich
    rgb = np.stack([g * 1.0, g * 0.965, g * float(rng.uniform(0.86, 0.92))], axis=-1)
    Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8), "RGB").save(
        ziel, "JPEG", quality=int(rng.integers(52, 62)), optimize=True)
    return 1


# ---------------------------------------------------------------------------
# PDF mit Textschicht
# ---------------------------------------------------------------------------
_PDF_SCHRIFT_OK = False


def schreibe_pdf(dok: dict, ziel: Path) -> None:
    global _PDF_SCHRIFT_OK
    from reportlab.lib import colors
    from reportlab.lib.enums import TA_RIGHT
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.units import mm
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

    if not _PDF_SCHRIFT_OK:
        for art, (n, f) in SCHRIFTEN.items():
            pdfmetrics.registerFont(TTFont(f"K-{art}", str(SCHRIFTORDNER / n)))
            pdfmetrics.registerFont(TTFont(f"K-{art}-fett", str(SCHRIFTORDNER / f)))
        _PDF_SCHRIFT_OK = True
    art = dok.get("schrift", "sans")
    fn, ff = f"K-{art}", f"K-{art}-fett"
    pt = dok.get("pt", 10.0)
    st_n = ParagraphStyle("n", fontName=fn, fontSize=pt, leading=pt * 1.38)
    st_r = ParagraphStyle("r", parent=st_n, alignment=TA_RIGHT)
    st_f = ParagraphStyle("f", parent=st_n, fontName=ff)
    st_h1 = ParagraphStyle("h1", parent=st_f, fontSize=pt * 1.5, leading=pt * 2.0, spaceBefore=4, spaceAfter=6)
    st_h2 = ParagraphStyle("h2", parent=st_f, fontSize=pt * 1.1, leading=pt * 1.6, spaceBefore=5, spaceAfter=1)
    st_tk = ParagraphStyle("tk", parent=st_f, fontSize=pt * 0.92, leading=pt * 1.2)
    st_tz = ParagraphStyle("tz", parent=st_n, fontSize=pt * 0.92, leading=pt * 1.2)
    st_tzr = ParagraphStyle("tzr", parent=st_tz, alignment=TA_RIGHT)

    def esc(s: str) -> str:
        return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

    breite = A4[0] - 44 * mm
    fluss = []
    for typ, inhalt in zerlegen(dok["text"]):
        if typ == "umbruch":
            fluss.append(PageBreak())
        elif typ == "leer":
            fluss.append(Spacer(1, pt * 0.75))
        elif typ == "tab":
            breiten = spaltenbreiten(inhalt, breite)
            daten = []
            for nr, zeile in enumerate(inhalt):
                zeile = zeile + [""] * (len(breiten) - len(zeile))
                if nr == 0:
                    daten.append([Paragraph(esc(z), st_tk) for z in zeile])
                else:
                    daten.append([Paragraph(esc(z), st_tzr if (i > 0 and ZAHL_RE.match(z)) else st_tz)
                                  for i, z in enumerate(zeile)])
            t = Table(daten, colWidths=breiten, repeatRows=1)
            t.setStyle(TableStyle([
                ("LINEBELOW", (0, 0), (-1, 0), 0.8, colors.black),
                ("LINEBELOW", (0, 1), (-1, -1), 0.25, colors.grey),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("TOPPADDING", (0, 0), (-1, -1), 2.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
                ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3),
            ]))
            fluss.append(t)
            fluss.append(Spacer(1, pt * 0.5))
        else:
            stil = {"l": st_n, "r": st_r, "fett": st_f, "h1": st_h1, "h2": st_h2}[typ]
            fluss.append(Paragraph(esc(inhalt), stil))

    fuss = dok.get("fusszeile", "")

    def seite_fertig(canvas, doc):
        canvas.saveState()
        canvas.setFont(fn, 7.2)
        y = 13 * mm
        if fuss:
            canvas.setLineWidth(0.4)
            canvas.line(22 * mm, y + 4 * mm, A4[0] - 22 * mm, y + 4 * mm)
            canvas.drawCentredString(A4[0] / 2, y, fuss)
        canvas.drawRightString(A4[0] - 22 * mm, y - 4 * mm, f"Seite {doc.page}")
        canvas.restoreState()

    doc = SimpleDocTemplate(str(ziel), pagesize=A4, leftMargin=22 * mm, rightMargin=22 * mm,
                            topMargin=20 * mm, bottomMargin=24 * mm, invariant=1,
                            title=dok.get("titel", ""), author="")
    doc.build(fluss, onFirstPage=seite_fertig, onLaterPages=seite_fertig)


# ---------------------------------------------------------------------------
# Office-Formate
# ---------------------------------------------------------------------------
def zip_normieren(pfad: Path) -> None:
    """Schreibt ein Office-Zip mit festen Zeitstempeln neu, damit zwei Läufe
    bytegleiche Dateien liefern."""
    with zipfile.ZipFile(pfad) as z:
        eintraege = [(i.filename, z.read(i.filename)) for i in z.infolist()]
    with zipfile.ZipFile(pfad, "w", zipfile.ZIP_DEFLATED) as z:
        for name, daten in eintraege:
            if name == "docProps/core.xml":
                daten = re.sub(rb"(<dcterms:(?:created|modified)[^>]*>)[^<]*", rb"\g<1>2024-01-01T00:00:00Z", daten)
            info = zipfile.ZipInfo(name, FESTES_DATUM)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, daten)


def schreibe_docx(dok: dict, ziel: Path) -> None:
    import datetime

    from docx import Document
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.shared import Pt

    d = Document()
    stil = d.styles["Normal"]
    stil.font.name = dok.get("docx_schrift", "Calibri")
    stil.font.size = Pt(11)
    if dok.get("kopfzeile"):
        d.sections[0].header.paragraphs[0].text = dok["kopfzeile"]
    if dok.get("fusszeile"):
        d.sections[0].footer.paragraphs[0].text = dok["fusszeile"]
    for typ, inhalt in zerlegen(dok["text"]):
        if typ == "umbruch":
            d.add_page_break()
        elif typ == "leer":
            continue
        elif typ == "h1":
            d.add_heading(inhalt, level=1)
        elif typ == "h2":
            d.add_heading(inhalt, level=2)
        elif typ == "fett":
            d.add_paragraph().add_run(inhalt).bold = True
        elif typ == "r":
            d.add_paragraph(inhalt).alignment = WD_ALIGN_PARAGRAPH.RIGHT
        elif typ == "l":
            p = d.add_paragraph(inhalt)
            p.paragraph_format.space_after = Pt(3)
        elif typ == "tab":
            spalten = max(len(z) for z in inhalt)
            t = d.add_table(rows=len(inhalt), cols=spalten)
            t.style = "Table Grid"
            for i, zeile in enumerate(inhalt):
                for j, zelle in enumerate(zeile):
                    c = t.cell(i, j)
                    c.text = zelle
                    if i == 0:
                        for run in c.paragraphs[0].runs:
                            run.bold = True
            d.add_paragraph()
    cp = d.core_properties
    cp.author = dok.get("autor", "")
    cp.title = dok.get("titel", "")
    cp.created = cp.modified = cp.last_printed = datetime.datetime(*FESTES_DATUM)
    d.save(str(ziel))
    zip_normieren(ziel)


def schreibe_xlsx(dok: dict, ziel: Path) -> None:
    import datetime

    from openpyxl import Workbook
    from openpyxl.styles import Font

    wb = Workbook()
    wb.remove(wb.active)
    for name, zeilen in dok["blaetter"]:
        ws = wb.create_sheet(name)
        breiten: dict[int, int] = {}
        kopf_gefunden = False
        for zeile in zeilen:
            ws.append(list(zeile))
            # erste Zeile mit mindestens drei gefüllten Zellen gilt als Tabellenkopf
            if not kopf_gefunden and sum(1 for z in zeile if z not in (None, "")) >= 3:
                kopf_gefunden = True
                for c in ws[ws.max_row]:
                    c.font = Font(bold=True)
            for i, z in enumerate(zeile):
                if z is not None:
                    breiten[i] = max(breiten.get(i, 8), min(len(str(z)) + 2, 48))
        ws["A1"].font = Font(bold=True, size=12)
        for i, b in breiten.items():
            ws.column_dimensions[ws.cell(row=1, column=i + 1).column_letter].width = b
    wb.properties.creator = dok.get("autor", "")
    wb.properties.created = wb.properties.modified = datetime.datetime(*FESTES_DATUM)
    wb.save(str(ziel))
    zip_normieren(ziel)


def schreibe_pptx(dok: dict, ziel: Path) -> None:
    import datetime

    from pptx import Presentation
    from pptx.util import Pt

    p = Presentation()
    for nr, (titel, punkte) in enumerate(dok["folien"]):
        if nr == 0:
            folie = p.slides.add_slide(p.slide_layouts[0])
            folie.shapes.title.text = titel
            folie.placeholders[1].text = "\n".join(punkte)
        else:
            folie = p.slides.add_slide(p.slide_layouts[1])
            folie.shapes.title.text = titel
            tf = folie.placeholders[1].text_frame
            for i, punkt in enumerate(punkte):
                absatz = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
                absatz.text = punkt
                absatz.font.size = Pt(20 if len(punkte) <= 6 else 17)
    cp = p.core_properties
    cp.author = dok.get("autor", "")
    cp.title = dok["folien"][0][0]
    cp.created = cp.modified = cp.last_printed = datetime.datetime(*FESTES_DATUM)
    p.save(str(ziel))
    zip_normieren(ziel)


def schreibe_txt(dok: dict, ziel: Path) -> None:
    ziel.write_bytes((dok["text"].strip("\n") + "\n").encode("utf-8"))


STUFEN = ("oeffentlich", "intern", "vertraulich", "streng_vertraulich")
PERSONENDATEN = ("email", "telefon", "iban", "geburtsdatum", "sozialversicherung", "steuer_id", "ausweis", "entgelt",
                 "gesundheit", "weltanschauung", "wohnanschrift", "zugangsdaten")
DUPLIKAT_ARTEN = ("gleich", "inhaltsgleich", "aehnlich")
EINSTUFUNG_KOPF = ["datei", "stufe", "personendaten", "duplikat_gruppe", "duplikat_art", "anmerkung"]
BESTAND_ALT = "korpus"
BESTAND_BERICHT = "korpus_bericht"

SCHREIBER = {
    "pdf": schreibe_pdf, "scan": schreibe_scan, "foto": schreibe_foto, "docx": schreibe_docx,
    "xlsx": schreibe_xlsx, "pptx": schreibe_pptx, "txt": schreibe_txt,
}


def _erzeuge_eins(args: tuple[dict, str]) -> str:
    dok, ziel = args
    pfad = Path(ziel) / dok["pfad"]
    pfad.parent.mkdir(parents=True, exist_ok=True)
    SCHREIBER[dok["art"]](dok, pfad)
    return dok["pfad"]


def ziel_leeren(ziel: Path) -> None:
    """Löscht einen vorhandenen Korpusordner, aber nur, wenn darin nichts
    anderes liegt als Dateien mit den hier erzeugten Endungen."""
    if not ziel.exists():
        return
    fremd = [p for p in ziel.rglob("*") if p.is_file() and p.suffix.lower() not in ERLAUBTE_ENDUNGEN]
    if fremd:
        sys.exit(f"Abbruch: {ziel} enthält fremde Dateien, z. B. {fremd[0]}")
    shutil.rmtree(ziel)


def fragen_schreiben(pfad: Path) -> None:
    pfad.parent.mkdir(parents=True, exist_ok=True)
    with open(pfad, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["frage", "erwartete_datei", "art"])
        for frage, datei, art in inhalte.FRAGEN:
            w.writerow([frage, datei, art])


# ---------------------------------------------------------------------------
# Zweiter Bestand: Kopien und Erwartungsdatei
# ---------------------------------------------------------------------------
def original_von(dok: dict) -> tuple[str, dict]:
    """Bestand und Dokument, von dem eine Kopie (auch über mehrere Stufen) abstammt."""
    bestand, _, pfad = dok["kopie_von"].partition("/")
    liste = {BESTAND_ALT: inhalte.DOKUMENTE, BESTAND_BERICHT: inhalte.DOKUMENTE_BERICHT}[bestand]
    quelle = next(d for d in liste if d["pfad"] == pfad)
    return original_von(quelle) if quelle["art"] == "kopie" else (bestand, quelle)


def wirkliche_art(dok: dict) -> str:
    """Art eines Dokuments; bei Kopien die Art des Originals."""
    return original_von(dok)[1]["art"] if dok["art"] == "kopie" else dok["art"]


def kopien_anlegen(doks: list[dict], ziele: dict[str, Path]) -> None:
    """Legt die Kopien an, nachdem alle Originale beider Bestände erzeugt sind."""
    for d in doks:
        if d["art"] != "kopie":
            continue
        bestand, _, pfad = d["kopie_von"].partition("/")
        quelle = ziele[bestand] / pfad
        ziel = ziele[BESTAND_BERICHT] / d["pfad"]
        assert quelle.suffix.lower() == ziel.suffix.lower(), f"Kopie mit anderer Endung: {d['pfad']}"
        ziel.parent.mkdir(parents=True, exist_ok=True)
        ziel.write_bytes(quelle.read_bytes())


def _arten_ordnen(arten: str) -> str:
    teile = [t for t in arten.split(";") if t]
    fremd = [t for t in teile if t not in PERSONENDATEN]
    assert not fremd and len(teile) == len(set(teile)), f"unbekannte oder doppelte Art: {arten}"
    return ";".join(t for t in PERSONENDATEN if t in teile)


def einstufung_zeilen() -> list[list[str]]:
    """Die Erwartung je Dokument beider Bestände, in der Reihenfolge der Inhalte."""
    zeilen: list[list[str]] = []
    alt = {}
    for d in inhalte.DOKUMENTE:
        stufe, arten, anm = inhalte.EINSTUFUNG_ALT[d["pfad"]]
        gruppe, dart = inhalte.GRUPPEN_ALT.get(f"{BESTAND_ALT}/{d['pfad']}", ("", ""))
        alt[d["pfad"]] = (stufe, arten)
        zeilen.append([f"{BESTAND_ALT}/{d['pfad']}", stufe, _arten_ordnen(arten), gruppe, dart, anm])
    fremd = set(inhalte.EINSTUFUNG_ALT) - set(alt)
    assert not fremd, f"Einstufung ohne Dokument: {sorted(fremd)}"
    for d in inhalte.DOKUMENTE_BERICHT:
        if d["art"] == "kopie":
            bestand, quelle = original_von(d)
            stufe, arten = alt[quelle["pfad"]] if bestand == BESTAND_ALT else (quelle["stufe"], quelle["pd"])
        else:
            stufe, arten = d["stufe"], d["pd"]
        zeilen.append([f"{BESTAND_BERICHT}/{d['pfad']}", stufe, _arten_ordnen(arten), d["gruppe"], d["dart"], d["anm"]])
    for z in zeilen:
        assert z[1] in STUFEN and z[4] in DUPLIKAT_ARTEN + ("",) and bool(z[3]) == bool(z[4]), z
    return zeilen


def einstufung_schreiben(pfad: Path) -> None:
    pfad.parent.mkdir(parents=True, exist_ok=True)
    with open(pfad, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(EINSTUFUNG_KOPF)
        w.writerows(einstufung_zeilen())


def bestand_erzeugen(doks: list[dict], ziel: Path, prozesse: int) -> None:
    pfade = [d["pfad"] for d in doks]
    assert len(pfade) == len(set(pfade)), "doppelte Pfade in den Inhalten"
    ziel_leeren(ziel)
    ziel.mkdir(parents=True)
    auftraege = [(d, str(ziel)) for d in doks if d["art"] != "kopie"]
    if prozesse > 1:
        from multiprocessing import Pool
        with Pool(prozesse) as pool:
            for _ in pool.imap_unordered(_erzeuge_eins, auftraege, chunksize=2):
                pass
    else:
        for auftrag in auftraege:
            _erzeuge_eins(auftrag)


def _zaehlung(doks: list[dict]) -> str:
    zaehler: dict[str, int] = {}
    for d in doks:
        zaehler[wirkliche_art(d)] = zaehler.get(wirkliche_art(d), 0) + 1
    return ", ".join(f"{k}={v}" for k, v in sorted(zaehler.items()))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--ziel", default=str(WURZEL / "testdaten" / BESTAND_ALT))
    ap.add_argument("--fragen", default=str(WURZEL / "testdaten" / "fragen.csv"))
    ap.add_argument("--ziel-bericht", default=str(WURZEL / "testdaten" / BESTAND_BERICHT),
                    help="Ordner für den zweiten Bestand (Klassifizierungsbericht)")
    ap.add_argument("--einstufung", default=str(WURZEL / "testdaten" / "einstufung.csv"),
                    help="Erwartungsdatei für beide Bestände")
    ap.add_argument("--prozesse", type=int, default=4, help="parallele Prozesse (Ergebnis bleibt gleich)")
    a = ap.parse_args()
    ziel = Path(a.ziel).resolve()
    ziel_bericht = Path(a.ziel_bericht).resolve()
    assert ziel != ziel_bericht, "beide Bestände brauchen eigene Ordner"
    doks = inhalte.DOKUMENTE
    doks_bericht = inhalte.DOKUMENTE_BERICHT
    bestand_erzeugen(doks, ziel, a.prozesse)
    bestand_erzeugen(doks_bericht, ziel_bericht, a.prozesse)
    kopien_anlegen(doks_bericht, {BESTAND_ALT: ziel, BESTAND_BERICHT: ziel_bericht})
    fragen_schreiben(Path(a.fragen))
    einstufung_schreiben(Path(a.einstufung))
    print(f"{len(doks)} Dokumente nach {ziel}: {_zaehlung(doks)}")
    kopien = sum(1 for d in doks_bericht if d["art"] == "kopie")
    print(f"{len(doks_bericht)} Dokumente nach {ziel_bericht}: {_zaehlung(doks_bericht)} (davon {kopien} bytegleiche Kopien)")
    print(f"{len(inhalte.FRAGEN)} Fragen nach {a.fragen}")
    print(f"{len(doks) + len(doks_bericht)} Einstufungen nach {a.einstufung}")


if __name__ == "__main__":
    main()
