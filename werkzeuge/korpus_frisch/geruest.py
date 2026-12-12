# -*- coding: utf-8 -*-
"""Gerüst für den frischen Testbestand: Stammdaten, Merker für Personendaten, Ausgabeformate.

Die Erwartung entsteht aus dem Inhalt: Jede Angabe zu einer Person läuft durch eine der
Hilfsfunktionen (N, A1, T, M, IB, ...). Die merken sich die Art in ARTEN.
"""
import datetime
import os
import random
import zlib
from xml.sax.saxutils import escape

SAAT = 20261212
rng = random.Random(SAAT)
FEST = datetime.datetime(2026, 11, 2, 9, 0, 0)

ARTEN = set()
DOKS = []


def dok(pfad, stufe, anmerkung, **opt):
    def deko(f):
        DOKS.append((pfad, stufe, anmerkung, f, opt))
        return f
    return deko


# ---------------------------------------------------------------- Nummern
def _iban(land, blz, konto):
    bban = blz + konto
    zahl = int("".join(str(int(c, 36)) for c in bban + land + "00"))
    return f"{land}{98 - zahl % 97:02d}{bban}"


def iban_de(blz):
    return _iban("DE", blz, f"{rng.randrange(10**9, 10**10):010d}")


def iban_at(blz):
    return _iban("AT", blz, f"{rng.randrange(10**8, 10**11):011d}")


def gruppen(iban):
    return " ".join(iban[i:i + 4] for i in range(0, len(iban), 4))


def sv_at(geb):
    t, m, j = geb.split(".")
    g = t + m + j[2:]
    while True:
        s = f"{rng.randrange(100, 1000)}"
        z = [int(c) for c in s] + [int(c) for c in g]
        p = sum(a * b for a, b in zip(z, [3, 7, 9, 5, 8, 4, 2, 1, 6])) % 11
        if p < 10:
            return f"{s}{p} {g}"


def rv_de(geb, nachname, weiblich):
    t, m, j = geb.split(".")
    bereich = rng.choice(["18", "19", "13", "65"])
    serie = f"{rng.randrange(50, 100) if weiblich else rng.randrange(0, 50):02d}"
    b = nachname[0].upper()
    ziff = bereich + t + m + j[2:] + f"{ord(b) - 64:02d}" + serie
    summe = 0
    for c, f in zip(ziff, [2, 1, 2, 5, 7, 1, 2, 1, 2, 1, 2, 1]):
        x = int(c) * f
        summe += x // 10 + x % 10
    return f"{bereich} {t}{m}{j[2:]} {b} {serie}{summe % 10}"


def steuer_id():
    z = rng.sample(range(10), 9)
    if z[0] == 0:
        z[0], z[1] = z[1], z[0]
    z.insert(rng.randrange(1, 10), rng.choice(z))
    prod = 10
    for d in z:
        s = (d + prod) % 10 or 10
        prod = (s * 2) % 11
    p = 11 - prod
    z.append(0 if p == 10 else p)
    s = "".join(map(str, z))
    return f"{s[:2]} {s[2:5]} {s[5:8]} {s[8:]}"


def eur(x):
    s = f"{x:,.2f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


# ---------------------------------------------------------------- Personen
class P:
    def __init__(self, vor, nach, strasse="", plz="", ort="", geb="", frau=False, titel="",
                 land="DE", tel="", mail="", blz=None, zusatz=""):
        self.vor, self.nach, self.strasse, self.plz, self.ort = vor, nach, strasse, plz, ort
        self.geb, self.frau, self.titel, self.land, self.tel, self.mail = geb, frau, titel, land, tel, mail
        self.zusatz = zusatz
        if geb:
            self.sv = sv_at(geb) if land == "AT" else rv_de(geb, nach, frau)
            self.stid = steuer_id() if land == "DE" else ""
        if blz:
            self.iban = iban_at(blz) if land == "AT" else iban_de(blz)


# Beschäftigte Stammhaus (Bayern)
HUBER = P("Markus", "Huber", "Raiffeisenstr. 12", "83224", "Grassau", "15.08.1972",
          tel="0171 5550142", mail="markus.huber72@posteo.de", blz="71152570")
MAIER = P("Sabine", "Maier", "Kampenwandstr. 5a", "83229", "Aschau i. Chiemgau", "03.03.1985", frau=True,
          tel="08052 555318", mail="s.maier@achental-holzwerkstaetten.de", blz="71160000")
LINDNER = P("Florian", "Lindner", "Am Mühlbach 7", "83250", "Marquartstein", "22.11.1994",
            tel="0160 55501877", mail="flo.lindner@gmx.de", blz="71152570")
DEMIR = P("Ayşe", "Demir", "Bahnhofplatz 2", "83278", "Traunstein", "09.06.1990", frau=True,
          tel="0152 55503391", mail="a.demir@achental-holzwerkstaetten.de", blz="71090000")
OBERMUELLER = P("Thomas", "Obermüller", "Dorfstr. 31", "83259", "Schleching", "30.01.1981",
                tel="08649 555207", mail="t.obermueller@achental-holzwerkstaetten.de", blz="71152570")
SCHMID = P("Leon", "Schmid", "Bergweg 9", "83246", "Unterwössen", "17.07.2008",
           tel="0176 55509912", mail="leon.schmid08@gmx.de", blz="71160000", zusatz="c/o Schmid")
WIMMER = P("Petra", "Wimmer", "Rottauer Str. 44", "83233", "Bernau a. Chiemsee", "12.12.1976", frau=True,
           tel="08051 555766", mail="p.wimmer@achental-holzwerkstaetten.de", blz="71090000")
# Geschäftsführung
ACHLEITNER = P("Georg", "Achleitner", "Hochplattenstr. 3", "83224", "Grassau", "04.05.1968",
               tel="0171 5550101", mail="g.achleitner@achental-holzwerkstaetten.de", blz="71152570")
LECHNER = P("Veronika", "Lechner", "Seeuferweg 21", "83236", "Übersee", "27.09.1979", frau=True, titel="Dipl.-Ing. (FH)",
            tel="0171 5550102", mail="v.lechner@achental-holzwerkstaetten.de", blz="71160000")
# Zweigstelle Tirol
EGGER = P("Josef", "Egger", "Weißachgasse 4", "6330", "Kufstein", "15.06.1985", land="AT",
          tel="0664 5550 431", mail="j.egger@achental-holzwerkstaetten.de", blz="36358")
THALER = P("Magdalena", "Thaler", "Oberer Stadtplatz 11/3", "6330", "Kufstein", "28.02.1996", frau=True, land="AT",
           tel="0676 555 0 822", mail="m.thaler@achental-holzwerkstaetten.de", blz="20506")
MAIR = P("Stefan", "Mair", "Dorf 18", "6342", "Niederndorf", "05.10.1988", land="AT",
         tel="0650 5550977", mail="stefan.mair88@gmx.de", blz="36358")
JOVANOVIC = P("Katarina", "Jovanović", "Salzburger Straße 27, Stiege 2/Tür 5", "6300", "Wörgl", "19.04.1992",
              frau=True, land="AT", tel="0699 1555 0346", mail="k.jovanovic@achental-holzwerkstaetten.de",
              blz="20506")
BESCHAEFTIGTE = [ACHLEITNER, LECHNER, HUBER, MAIER, WIMMER, DEMIR, LINDNER, OBERMUELLER, SCHMID,
                 EGGER, THALER, MAIR, JOVANOVIC]

# Privatkunden und andere Privatpersonen
AIGNER = P("Theresa", "Aigner", "Am Anger 3", "83229", "Aschau i. Chiemgau", frau=True,
           tel="08052 555941", mail="theresa.aigner@gmx.de")
OBERHAUSER = P("Matthias", "Oberhauser", "Kirchgasse 7", "6341", "Ebbs", titel="Dipl.-Ing.", land="AT",
               tel="+43 664 5550 218", mail="m.oberhauser@aon.at")
STADLER = P("Monika", "Stadler", "Birkenweg 4a", "83209", "Prien a. Chiemsee", frau=True, tel="08051 555 233")
BRANDL = P("Helmut", "Brandl", "Lindenstr. 8", "83022", "Rosenheim", tel="08031 555672",
           mail="h.brandl@brandl-privat.de")
PICHLER = P("Elisabeth", "Pichler", "Maria-Theresien-Straße 40, Stiege 2/Tür 5", "6020", "Innsbruck", frau=True,
            land="AT", tel="+43 512 555 904", mail="elisabeth.pichler@aon.at", blz="57000")
KREUZER = P("Anton", "Kreuzer", "Sonnleiten 2", "6345", "Kössen", land="AT", tel="05375 55516")
FISCHBACHER = P("Renate", "Fischbacher", "Seestr. 19", "83339", "Chieming", frau=True, tel="08664 555120",
                mail="renate.fischbacher@gmx.de", blz="71052050")
UNTERRAINER = P("Gerhard", "Unterrainer", "Unterer Markt 6", "83342", "Tacherting", tel="08621 555084",
                blz="71052050")
NEUMAYR = P("Christine", "Neumayr", "Tannenweg 12", "83098", "Brannenburg", frau=True, tel="0151 55507764",
            zusatz="c/o Fam. Weber")
DAXENBERGER = P("Wolfgang", "Daxenberger", "Schlossplatz 1", "83371", "Stein a. d. Traun", tel="08621 555390",
                mail="w.daxenberger@gmx.de", blz="71052050")
HAAS = P("Bernhard", "Haas", "Zillertalstraße 55", "6263", "Fügen", land="AT", tel="0660 555 2140")
WIESINGER = P("Daniel", "Wiesinger", "Jahnstr. 6", "84489", "Burghausen", "11.02.1997", tel="0157 55504418",
              mail="daniel.wiesinger@gmx.de")
KOVACOVA = P("Jana", "Kovačová", "Innstraße 23/Top 8", "6020", "Innsbruck", "06.08.1993", frau=True, land="AT",
             tel="+43 677 555 01 973", mail="jana.kovacova@aon.at")
# Ansprechpartner bei Firmen und Behörden (nur Name, geschäftliche Erreichbarkeit)
HOERL = P("Barbara", "Hörl", frau=True, tel="+43 5358 555 20-12", mail="b.hoerl@hotel-kaiserblick.at")
REITER = P("Alois", "Reiter", tel="08669 5554-0", mail="a.reiter@holz-reiter.de")
LINDQVIST = P("Erik", "Lindqvist", tel="+46 36 555 01 40", mail="erik.lindqvist@nordicfittings.se")
ZEHENTNER = P("Claudia", "Zehentner", frau=True, tel="0861 555-318", mail="claudia.zehentner@lra-ts.de")
RIEDL = P("Maximilian", "Riedl", tel="08031 5557-21", mail="riedl@kaltenbrunner-beschlaege.de")
GRUBER = P("Simone", "Gruber", frau=True, tel="+43 512 555 77-0", mail="office@moosbrugger-glas.at")
STOECKL = P("Konrad", "Stöckl", titel="Dr.", tel="089 5550 918-0", mail="k.stoeckl@stoeckl-lacke.de")
BAUER_ARZT = P("Johanna", "Bauer", frau=True, titel="Dr. med.", tel="08641 555 880")

# Firma
FIRMA = "Achental Holzwerkstätten GmbH"
F_STR, F_PLZ, F_ORT = "Gewerbestraße 14", "83224", "Grassau"
F_TEL, F_FAX, F_MAIL = "+49 8641 97532-0", "+49 8641 97532-29", "info@achental-holzwerkstaetten.de"
F_WEB = "www.achental-holzwerkstaetten.de"
F_IBAN = iban_de("71152570")
T_NAME = "Achental Holzwerkstätten GmbH, Zweigniederlassung Tirol"
T_STR, T_PLZ, T_ORT = "Salurner Straße 22", "6330", "Kufstein"
T_TEL, T_MAIL = "+43 5372 61234", "kufstein@achental-holzwerkstaetten.de"
T_IBAN = iban_at("36358")


# ---------------------------------------------------------------- Merker
def _m(art, wert):
    ARTEN.add(art)
    return wert


def N(p):
    return _m("name", f"{p.vor} {p.nach}")


def NT(p):
    return _m("name", f"{p.titel} {p.vor} {p.nach}".strip())


def NK(p):
    return _m("name", f"{p.nach}, {p.vor}")


def HF(p, fall=""):
    """Herr Huber / Frau Maier; fall='n' ergibt Herrn."""
    return _m("name", ("Frau " if p.frau else ("Herrn " if fall else "Herr ")) + p.nach)


def AN(p):
    t = (p.titel.split()[0] + " ") if p.titel.startswith("Dr") else ""
    return _m("name", ("Sehr geehrte Frau " if p.frau else "Sehr geehrter Herr ") + t + p.nach + ",")


def STR(p):
    return _m("wohnanschrift", p.strasse)


def PLZ(p):
    return _m("wohnanschrift", p.plz)


def ORT(p):
    return _m("wohnanschrift", p.ort)


def A1(p, trenner=", "):
    return _m("wohnanschrift", f"{p.strasse}{trenner}{p.plz} {p.ort}")


def AZ(p):
    z = [p.zusatz] if p.zusatz else []
    return _m("wohnanschrift", "\n".join(z + [p.strasse, f"{p.plz} {p.ort}"]))


def BLOCK(p, anrede=True):
    """Anschriftenfeld eines Briefes, ohne jedes Stichwort."""
    kopf = [("Frau" if p.frau else "Herrn")] if anrede else []
    return "\n".join(kopf + [NT(p), AZ(p)])


def T(s):
    return _m("telefon", s)


def M(s):
    return _m("email", s)


def IB(s, eng=False):
    return _m("iban", s if eng else gruppen(s))


def G(p):
    return _m("geburtsdatum", p.geb)


def SV(p):
    return _m("sozialversicherung", p.sv)


def SID(p, eng=False):
    return _m("steuer_id", p.stid.replace(" ", "") if eng else p.stid)


def AW(s):
    return _m("ausweis", s)


def E(s):
    return _m("entgelt", s)


def GES(s):
    return _m("gesundheit", s)


def WELT(s):
    return _m("weltanschauung", s)


def PW(s):
    return _m("zugangsdaten", s)


def fuss(iban=False, tirol=False, gf=True):
    if tirol:
        t = (f"{T_NAME} · {T_STR} · {T_PLZ} {T_ORT} · Tel. {T(T_TEL)} · {M(T_MAIL)}\n"
             f"Sitz der Gesellschaft: Grassau · Amtsgericht Traunstein HRB 18 442 · UID ATU 7155 5012")
        if iban:
            t += f"\nRaiffeisen Bezirksbank Kufstein · IBAN {IB(T_IBAN)} · BIC RZTIAT22358"
        return ("fuss", t)
    t = f"{FIRMA} · {F_STR} · {F_PLZ} {F_ORT} · Tel. {T(F_TEL)} · {M(F_MAIL)} · {F_WEB}"
    gfs = f"Geschäftsführung: {N(ACHLEITNER)}, {N(LECHNER)} · " if gf else ""
    t += f"\n{gfs}Amtsgericht Traunstein HRB 18 442 · USt-IdNr. DE 815 550 127"
    if iban:
        t += f"\nKreissparkasse Achental · IBAN {IB(F_IBAN)} · BIC BYLADEM1ACH"
    return ("fuss", t)


# ---------------------------------------------------------------- Ausgabe
def _breiten(zeilen, gesamt, mess=len, rand=0.0, mit_urteil=False):
    """Spaltenbreiten: jede Spalte mindestens so breit wie ihr längstes Wort, der Rest nach Textlänge."""
    n = max(len(z) for z in zeilen)
    mind, wunsch = [0.0] * n, [0.0] * n
    for z in zeilen:
        for i, c in enumerate(z):
            for t in str(c).split("\n"):
                wunsch[i] = max(wunsch[i], mess(t) + rand)
                for w in t.split(" "):
                    mind[i] = max(mind[i], mess(w) + rand)
    grenze = gesamt * 0.42
    wunsch = [max(m, min(w, grenze)) for m, w in zip(mind, wunsch)]
    passt = sum(mind) <= gesamt
    if sum(wunsch) <= gesamt:
        frei = gesamt - sum(wunsch)
        br = [w + frei * w / sum(wunsch) for w in wunsch]
    elif not passt:
        br = [gesamt * m / sum(mind) for m in mind]
    else:
        frei = gesamt - sum(mind)
        mehr = [w - m for m, w in zip(mind, wunsch)]
        br = [m + frei * x / sum(mehr) for m, x in zip(mind, mehr)]
    return (br, passt) if mit_urteil else br


def _text(c):
    if isinstance(c, float):
        return eur(c)
    return str(c)


LIB = "/usr/share/fonts/truetype/liberation/"
_pdf_fonts = False


def _pdf_schrift():
    global _pdf_fonts
    if _pdf_fonts:
        return
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    pdfmetrics.registerFont(TTFont("Lib", LIB + "LiberationSans-Regular.ttf"))
    pdfmetrics.registerFont(TTFont("Lib-B", LIB + "LiberationSans-Bold.ttf"))
    pdfmetrics.registerFont(TTFont("LibS", LIB + "LiberationSerif-Regular.ttf"))
    pdfmetrics.registerFont(TTFont("LibS-B", LIB + "LiberationSerif-Bold.ttf"))
    _pdf_fonts = True


def schreibe_pdf(pfad, bl, serif=False, **_):
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.units import mm
    from reportlab.lib import colors
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
    _pdf_schrift()
    f, fb = ("LibS", "LibS-B") if serif else ("Lib", "Lib-B")
    st = ParagraphStyle("n", fontName=f, fontSize=10.5, leading=14, spaceAfter=7)
    sh = ParagraphStyle("h", fontName=fb, fontSize=13, leading=17, spaceBefore=6, spaceAfter=8)
    sz = ParagraphStyle("z", fontName=f, fontSize=9, leading=11.5)
    sr = ParagraphStyle("r", parent=st, alignment=2)
    fusszeilen = []
    fl = []
    for b in bl:
        if isinstance(b, str):
            fl.append(Paragraph(escape(b).replace("\n", "<br/>"), st))
        elif b[0] == "h":
            fl.append(Paragraph(escape(b[1]), sh))
        elif b[0] == "rechts":
            fl.append(Paragraph(escape(b[1]).replace("\n", "<br/>"), sr))
        elif b[0] == "fuss":
            fusszeilen = b[1].split("\n")
        elif b[0] == "t":
            zeilen = [[_text(c) for c in z] for z in b[1]]
            from reportlab.pdfbase.pdfmetrics import stringWidth
            for gr in (9, 8.5, 8, 7.5, 7):          # kleiner werden, bis kein Wort mehr umbricht
                br, passt = _breiten(zeilen, 170 * mm, lambda t: stringWidth(t, fb, gr), 7.5, True)
                if passt:
                    break
            szt = ParagraphStyle("zt", fontName=f, fontSize=gr, leading=gr + 2.5)
            daten = [[Paragraph(escape(c).replace("\n", "<br/>"), szt) for c in z] for z in zeilen]
            t = Table(daten, colWidths=br, repeatRows=1)
            t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
                                   ("VALIGN", (0, 0), (-1, -1), "TOP"),
                                   ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3),
                                   ("BACKGROUND", (0, 0), (-1, 0), colors.Color(0.92, 0.92, 0.92))]))
            fl.append(t)
            fl.append(Spacer(1, 8))

    def seite(c, d):
        c.setFont(f, 7.5)
        y = 14 * mm + 9 * (len(fusszeilen) - 1)
        for z in fusszeilen:
            c.drawCentredString(A4[0] / 2, y, z)
            y -= 9

    d = SimpleDocTemplate(pfad, pagesize=A4, leftMargin=20 * mm, rightMargin=20 * mm, topMargin=20 * mm,
                          bottomMargin=28 * mm, invariant=1, title=os.path.basename(pfad))
    d.build(fl, onFirstPage=seite, onLaterPages=seite)


def schreibe_docx(pfad, bl, **_):
    import docx
    from docx.shared import Pt
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    d = docx.Document()
    d.styles["Normal"].font.name = "Calibri"
    d.styles["Normal"].font.size = Pt(11)
    for b in bl:
        if isinstance(b, str):
            d.add_paragraph(b)
        elif b[0] == "h":
            d.add_heading(b[1], level=1)
        elif b[0] == "rechts":
            d.add_paragraph(b[1]).alignment = WD_ALIGN_PARAGRAPH.RIGHT
        elif b[0] == "fuss":
            p = d.sections[0].footer.paragraphs[0]
            p.text = b[1]
            for r in p.runs:
                r.font.size = Pt(8)
        elif b[0] == "kopf":
            d.sections[0].header.paragraphs[0].text = b[1]
        elif b[0] == "t":
            zeilen = b[1]
            t = d.add_table(rows=len(zeilen), cols=max(len(z) for z in zeilen))
            t.style = "Table Grid"
            for i, z in enumerate(zeilen):
                for j, c in enumerate(z):
                    t.cell(i, j).text = _text(c)
            d.add_paragraph("")
    d.core_properties.created = FEST
    d.core_properties.modified = FEST
    d.core_properties.author = "Büro"
    d.save(pfad)


def schreibe_txt(pfad, bl, **_):
    teile = []
    for b in bl:
        if isinstance(b, str):
            teile.append(b)
        elif b[0] == "h":
            teile.append(b[1] + "\n" + "=" * len(b[1]))
        elif b[0] in ("rechts", "fuss"):
            teile.append(b[1])
        elif b[0] == "t":
            zeilen = [[_text(c).replace("\n", " ") for c in z] for z in b[1]]
            br = [max(len(z[i]) for z in zeilen if i < len(z)) for i in range(max(len(z) for z in zeilen))]
            teile.append("\n".join("  ".join(c.ljust(br[i]) for i, c in enumerate(z)).rstrip() for z in zeilen))
    with open(pfad, "w", encoding="utf-8") as f:
        f.write("\n\n".join(teile) + "\n")


def schreibe_xlsx(pfad, blaetter, **_):
    import openpyxl
    from openpyxl.styles import Font
    wb = openpyxl.Workbook()
    wb.remove(wb.active)
    for name, zeilen in blaetter.items():
        ws = wb.create_sheet(name)
        kopf = True
        for z in zeilen:
            ws.append(list(z))
            if kopf and len(z) > 1:
                for c in ws[ws.max_row]:
                    c.font = Font(bold=True)
                kopf = False
        for sp in ws.columns:
            ws.column_dimensions[sp[0].column_letter].width = min(
                45, max(10, max(len(str(c.value)) for c in sp if c.value is not None) + 2)
                if any(c.value is not None for c in sp) else 10)
        for zeile in ws.iter_rows():
            for c in zeile:
                if isinstance(c.value, float):
                    c.number_format = "#,##0.00"
    wb.properties.created = FEST
    wb.properties.modified = FEST
    wb.properties.creator = "Büro"
    wb.save(pfad)


def schreibe_pptx(pfad, folien, **_):
    from pptx import Presentation
    pr = Presentation()
    for i, (titel, punkte) in enumerate(folien):
        f = pr.slides.add_slide(pr.slide_layouts[0 if i == 0 else 1])
        f.shapes.title.text = titel
        tf = f.placeholders[1].text_frame
        tf.text = punkte[0]
        for p in punkte[1:]:
            tf.add_paragraph().text = p
    pr.core_properties.created = FEST
    pr.core_properties.modified = FEST
    pr.core_properties.author = "Büro"
    pr.save(pfad)


# ---------------------------------------------------------------- Scans
BW, BH, RAND = 1654, 2339, 150          # A4 bei 200 dpi


def _zeichne(bl, hand=False):
    from PIL import Image, ImageDraw, ImageFont
    lr = random.Random(len(bl) * 7919 + SAAT)
    if hand:
        fn = ImageFont.truetype("/usr/share/fonts/opentype/urw-base35/Z003-MediumItalic.otf", 52)
        fb, fk = fn, fn
        farbe, zh = (28, 38, 120), 68
    else:
        fn = ImageFont.truetype(LIB + "LiberationSans-Regular.ttf", 34)       # gut 12 pt
        fb = ImageFont.truetype(LIB + "LiberationSans-Bold.ttf", 42)
        fk = ImageFont.truetype(LIB + "LiberationSans-Regular.ttf", 31)       # 11 pt
        farbe, zh = (20, 20, 20), 46
    seiten = []
    zustand = {}

    def neu():
        img = Image.new("RGB", (BW, BH), (255, 255, 255))
        z = ImageDraw.Draw(img)
        if hand:
            for y in range(RAND + zh, BH - 80, zh):
                z.line([(60, y + 8), (BW - 60, y + 8)], fill=(190, 205, 225), width=2)
        seiten.append(img)
        zustand["z"], zustand["y"] = z, RAND

    def umbruch(text, font, breite):
        aus = []
        for zeile in text.split("\n"):
            akt = ""
            for wort in zeile.split(" "):
                probe = (akt + " " + wort) if akt else wort
                if font.getlength(probe) <= breite or not akt:
                    akt = probe
                else:
                    aus.append(akt)
                    akt = wort
            aus.append(akt)
        return aus

    def absatz(text, font, h, rechts=False):
        for zl in umbruch(text, font, BW - 2 * RAND):
            if zustand["y"] + h > BH - RAND:
                neu()
            x = RAND + (lr.randint(-14, 14) if hand else 0)
            if rechts:
                x = BW - RAND - font.getlength(zl)
            zustand["z"].text((x, zustand["y"]), zl, font=font, fill=farbe)
            zustand["y"] += h
        zustand["y"] += h // 3 if not hand else 0

    neu()
    fusstext = None
    for b in bl:
        if isinstance(b, str):
            absatz(b, fn, zh)
        elif b[0] == "h":
            absatz(b[1], fb, zh + 12)
        elif b[0] == "rechts":
            absatz(b[1], fn, zh, rechts=True)
        elif b[0] == "fuss":
            fusstext = b[1]
        elif b[0] == "t":
            zeilen = [[_text(c) for c in z] for z in b[1]]
            br = _breiten(zeilen, BW - 2 * RAND, fk.getlength, 20)
            for z in zeilen:
                zellen = [umbruch(c, fk, br[i] - 16) for i, c in enumerate(z)]
                hoehe = max(len(c) for c in zellen) * 40 + 14
                if zustand["y"] + hoehe > BH - RAND:
                    neu()
                x = RAND
                for i, c in enumerate(zellen):
                    zustand["z"].rectangle([x, zustand["y"], x + br[i], zustand["y"] + hoehe], outline=(90, 90, 90))
                    for k, zl in enumerate(c):
                        zustand["z"].text((x + 8, zustand["y"] + 7 + k * 40), zl, font=fk, fill=farbe)
                    x += br[i]
                zustand["y"] += hoehe
            zustand["y"] += 20
    if fusstext:
        zl = umbruch(fusstext.replace(" · ", " · "), fk, BW - 2 * RAND)
        if zustand["y"] + len(zl) * 40 > BH - 90:
            neu()
        y = BH - 90 - len(zl) * 40
        for t in zl:
            seiten[-1] and zustand["z"].text((RAND, y), t, font=fk, fill=farbe)
            y += 40
    return seiten


def _altern(img, saat, foto=False):
    import numpy as np
    from PIL import Image, ImageFilter
    r = np.random.default_rng(saat)
    winkel = float(r.uniform(0.5, 1.7) * r.choice([-1, 1]))
    g = img.convert("RGB" if foto else "L").rotate(winkel, resample=Image.BICUBIC,
                                                    fillcolor=(255, 255, 255) if foto else 255)
    a = np.asarray(g, dtype=np.float32)
    a = a * 0.9 + 14
    if foto:                       # ungleichmäßige Beleuchtung wie bei einem Handyfoto
        verlauf = np.linspace(-9, 6, a.shape[1], dtype=np.float32)[None, :, None]
        a = a + verlauf
    a = a + r.normal(0, 8, a.shape).astype(np.float32)
    g = Image.fromarray(np.clip(a, 0, 255).astype("uint8"))
    return g.filter(ImageFilter.GaussianBlur(0.6))


def schreibe_scan(pfad, bl, hand=False, foto=False, **_):
    saat = zlib.crc32(pfad.encode("utf-8")) + SAAT
    seiten = [_altern(s, saat + i, foto=foto) for i, s in enumerate(_zeichne(bl, hand=hand))]
    end = pfad.rsplit(".", 1)[1].lower()
    if end == "pdf":
        seiten[0].save(pfad, "PDF", resolution=200.0, save_all=True, append_images=seiten[1:])
    else:
        assert len(seiten) == 1, f"{pfad}: Bild darf nur eine Seite haben ({len(seiten)})"
        if end in ("jpg", "jpeg"):
            seiten[0].save(pfad, "JPEG", quality=82, dpi=(200, 200))
        else:
            seiten[0].save(pfad, "PNG", dpi=(200, 200))


def schreibe(wurzel, pfad, inhalt, opt):
    ziel = os.path.join(wurzel, pfad)
    os.makedirs(os.path.dirname(ziel), exist_ok=True)
    end = pfad.rsplit(".", 1)[1].lower()
    if opt.get("scan"):
        schreibe_scan(ziel, inhalt, **opt)
    else:
        {"pdf": schreibe_pdf, "docx": schreibe_docx, "txt": schreibe_txt, "xlsx": schreibe_xlsx,
         "pptx": schreibe_pptx}[end](ziel, inhalt, **opt)
