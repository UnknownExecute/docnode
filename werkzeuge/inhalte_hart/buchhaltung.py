"""Buchhaltung, Steuer, Bank der Achleitner Metallbau GmbH (härterer Testbestand).

Serien (fast gleiche Dokumente, nur Einzelheiten unterscheiden sie):
Monatsrechnungen Stahlhandel Murtal, Stromrechnungen Energie Murfeld, Kontoauszüge,
Umsatzsteuervoranmeldungen, Kassabücher, Teilrechnungen Wohnanlage Sonnleiten.
Verwechselbares: Rechnung, Zahlungserinnerung, Mahnung und Ratenvereinbarung zum selben
Vorgang; Rechnung, Mahnung und Rechnungskürzung beim Pulverlack.
"""
from .basis import AM, EMPF, FUSS_AM, absender, brief, dok, eur, rechnung

ER = "Buchhaltung/Eingangsrechnungen/2024/"
AR = "Buchhaltung/Ausgangsrechnungen/2024/"
MAHN = "Buchhaltung/Mahnwesen/"
KASSA = "Buchhaltung/Kassa/2024/"
ORG = "Buchhaltung/Organisation/"
UVA = "Steuer/UVA/2024/"
KTO = "Bank/Kontoauszuege/2024/"
ORT = "Sankt Veit am Forst"


def summe(pos: list[tuple], ust: int = 20) -> tuple[float, float]:
    """Netto- und Bruttosumme einer Positionsliste (wie in ``rechnung``)."""
    netto = round(sum(round(m * p, 2) for _, m, _, p in pos), 2)
    return netto, round(netto + round(netto * ust / 100, 2), 2)


# --- Absender -----------------------------------------------------------------
STAHL = absender("Stahlhandel Murtal GmbH", "Träger · Bleche · Rohre · Zuschnitt", "Hammerwerkstraße 4, 8736 Hammerau an der Mur",
                 "Tel. 03577 555 210 · verkauf@stahlhandel-murtal.example",
                 fuss="Stahlhandel Murtal GmbH · FN 934411 s · UID ATU93441122 · IBAN AT51 9999 3100 0044 7700 · Es gelten unsere Liefer- und Zahlungsbedingungen")
VERZ = absender("Verzinkerei Obersteier GmbH", "Feuerverzinken · Duplex · Logistik", "Zinkweg 2, 8605 Erzbach",
                "Tel. 03862 555 730 · disposition@verzinkerei-obersteier.example",
                fuss="Verzinkerei Obersteier GmbH · FN 925518 v · UID ATU92551833 · IBAN AT19 9999 3200 0071 2050")
HIRSCH = absender("Schweißtechnik Hirschmugl KG", "Technische Gase · Schweißzusätze · Geräteservice", "Puchstraße 211, 8055 Graz",
                  "Tel. 0316 555 4420 · office@hirschmugl-schweisstechnik.example",
                  fuss="Schweißtechnik Hirschmugl KG · FN 917702 h · UID ATU91770244 · IBAN AT73 9999 3300 0012 9080")
KAINZ = absender("Befestigungsprofi Kainz e.U.", "Schrauben · Dübel · Verankerungen", "Gewerbezeile 9, 8470 Murfeld",
                 "Tel. 03452 555 118 · bestellung@kainz-befestigung.example",
                 fuss="Befestigungsprofi Kainz e.U. · Inh. Walter Kainz · UID ATU90118855 · IBAN AT64 9999 3400 0005 6120")
GLAS = absender("Glas Lackner GmbH", "Isolierglas · Sicherheitsglas · Fassadenverglasung", "Lagergasse 77, 8020 Graz",
                "Tel. 0316 555 9010 · auftrag@glas-lackner.example",
                fuss="Glas Lackner GmbH · FN 908841 g · UID ATU90884166 · IBAN AT35 9999 3500 0090 4410")
LACK = absender("Lackwerk Südsteiermark GmbH", "Pulverlacke · Nasslacke · Vorbehandlung", "Rebenweg 15, 8461 Rebenau",
                "Tel. 03454 555 600 · Fax 03454 555 609 · verkauf@lackwerk-suedsteiermark.example",
                fuss="Lackwerk Südsteiermark GmbH · FN 899015 l · UID ATU89901577 · IBAN AT82 9999 3600 0033 1800")
HOEDL = absender("Kranverleih Hödl GmbH", "Mobilkrane · Ladekrane · Arbeitsbühnen", "Schottergrubenweg 3, 8474 Auwiesen",
                 "Tel. 03453 555 870 · dispo@kran-hoedl.example",
                 fuss="Kranverleih Hödl GmbH · FN 887130 k · UID ATU88713099 · IBAN AT08 9999 3700 0061 0033")
BRIGHT = absender("Brightforge Tooling Ltd.", "Machine tools · Sawing · Drilling", "14 Carbrook Lane, Sheffield S9 2XX, United Kingdom",
                  "Phone +44 114 555 0142 · accounts@brightforge-tooling.example",
                  fuss="Brightforge Tooling Ltd. · Registered in England No. 09995550 · VAT No. GB 999 5550 12 · IBAN GB29 9999 6016 1331 9268 19")
URL = absender("Steuerberatung Mag. Url & Partner", "Wirtschaftstreuhänder · Steuerberater", "Hauptplatz 5, 8470 Murfeld",
               "Tel. 03452 555 300 · kanzlei@url-partner.example",
               fuss="Mag. Url & Partner Steuerberatung GmbH & Co KG · FN 871204 u · UID ATU87120455 · IBAN AT40 9999 3800 0020 5500")
VB = absender("Volksbank Murfeld", "Kommerzkundenbetreuung", "Hauptplatz 1, 8470 Murfeld",
              "Tel. 03452 555 100 · kommerz@volksbank-murfeld.example",
              fuss="Volksbank Murfeld eG · FN 860077 b · BIC VBMUAT2X999 · Hauptplatz 1, 8470 Murfeld")
ENERGIE = absender("Energie Murfeld GmbH", "Strom · Wärme · Netze", "Kraftwerkstraße 1, 8470 Murfeld",
                   "Kundenservice 03452 555 900 · service@energie-murfeld.example",
                   fuss="Energie Murfeld GmbH · FN 852290 e · UID ATU85229011 · IBAN AT27 9999 3900 0000 4040")
FA = absender("Finanzamt Österreich", "Dienststelle Murfeld", "Amtsplatz 2, 8470 Murfeld", "Tel. 050 555 233-0")

# --- Serie 1: Monatsrechnungen Stahlhandel Murtal -----------------------------------
STAHL_SCHLUSS = ["Zahlbar innerhalb von 30 Tagen netto, bei Zahlung binnen 14 Tagen 2 % Skonto.",
                 "Die Ware bleibt bis zur vollständigen Bezahlung unser Eigentum. Gewichte laut geeichter Brückenwaage."]
STAHL_MONATE = [
    ("01", "Stahlhandel_Murtal_RE_2024-01.pdf", "pdf", "SM-24-00412", "31.01.2024",
     ["Lieferscheine: LS-80114 vom 16.01.2024, LS-80162 vom 24.01.2024", "Kommission: P-2023-041 Steg Forstbach, Restmengen Geländer",
      "Besteller: Hr. Feldhofer"],
     [("Rechteckhohlprofil 200x100x8 mm, S355J2H, Lagerlänge 12 m", 2210, "kg", 1.58),
      ("Flachstahl 80x10 mm, S235JR, Lagerlänge 6 m", 640, "kg", 1.12),
      ("Rundrohr 42,4x3,2 mm, geschweißt, für Handläufe", 96, "m", 6.85),
      ("Sägezuschnitt auf Fixlänge laut Stückliste", 24, "Schnitt", 4.50),
      ("Fracht Lkw mit Ladekran, Zone 2", 1, "pausch.", 95.00)],
     "Die Handlaufrohre wurden wie vereinbart in Bunden zu je 16 Stangen geliefert."),
    ("02", "scan_0107.pdf", "scan", "SM-24-00958", "29.02.2024",
     ["Lieferscheine: LS-80377 vom 06.02.2024, LS-80455 vom 20.02.2024", "Kommission: P-2024-007 Sonnleiten Haus 1, Balkongeländer",
      "Besteller: Hr. Feldhofer"],
     [("Flachstahl 50x8 mm, S235JR, Lagerlänge 6 m", 1150, "kg", 1.09),
      ("Quadratrohr 40x40x3 mm, S235JRH, Lagerlänge 6 m", 420, "m", 4.95),
      ("Rundstahl blank 12 mm, Füllstäbe, Lagerlänge 3 m", 380, "kg", 1.64),
      ("Feinblech 3 mm, S235JR, Tafel 1500x3000 mm", 6, "Tafel", 148.00),
      ("Fracht Lkw mit Ladekran, Zone 2", 1, "pausch.", 95.00)],
     "Hinweis: Rundstahl blank ist ab März nur mehr in Lagerlänge 6 m verfügbar."),
    ("03", "Stahlhandel_Murtal_RE_2024-03.pdf", "pdf", "SM-24-01533", "29.03.2024",
     ["Lieferscheine: LS-80731 vom 11.03.2024, LS-80802 vom 19.03.2024", "Kommission: P-2024-015 Kernstock, Hallenzubau Stützen und Binder",
      "Besteller: Hr. Feldhofer, technische Klärung Fr. DI Lesjak"],
     [("Breitflanschträger HEB 240, S355J2, Fixlängen laut Liste", 9860, "kg", 1.36),
      ("Träger IPE 300, S355J2, Fixlängen laut Liste", 7420, "kg", 1.31),
      ("Kopfplatten 20 mm, Brennzuschnitt mit Lochbild", 48, "Stk", 28.50),
      ("Abnahmeprüfzeugnisse 3.1 nach EN 10204, je Schmelze", 4, "Stk", 15.00),
      ("Fracht Sattelzug, Zustellung direkt auf die Baustelle", 2, "Fuhre", 170.00)],
     "Die Träger wurden in zwei Teillieferungen direkt auf die Baustelle Kernstock zugestellt, Abladen bauseits."),
    ("04", "Stahlhandel_Murtal_RE_2024-04.pdf", "pdf", "SM-24-02104", "30.04.2024",
     ["Lieferscheine: LS-81016 vom 08.04.2024, LS-81090 vom 17.04.2024", "Kommission: P-2024-015 Kernstock, Pfetten und Windverbände",
      "Besteller: Hr. Feldhofer"],
     [("Breitflanschträger HEA 180, S355J2, Lagerlänge 12 m", 4150, "kg", 1.38),
      ("Rundrohr 139,7x5 mm, S355J2H, für Verbände", 1280, "kg", 1.72),
      ("Winkelstahl 80x80x8 mm, S235JR, Lagerlänge 6 m", 960, "kg", 1.21),
      ("Sägezuschnitt auf Fixlänge laut Stückliste", 36, "Schnitt", 4.50),
      ("Fracht Sattelzug, Zustellung ins Werk", 1, "Fuhre", 180.00)],
     "Preisbasis der Positionen 1 bis 3: Schrottzuschlag April 2024."),
    ("05", "Stahlhandel_Murtal_RE_2024-05.pdf", "scan", "SM-24-02689", "31.05.2024",
     ["Lieferscheine: LS-81344 vom 13.05.2024, LS-81401 vom 22.05.2024", "Kommission: P-2024-022 Landesklinikum, Fluchtstiege Trakt C",
      "Besteller: Hr. Feldhofer"],
     [("U-Profil UPE 220, S355J2, für Stiegenwangen", 2380, "kg", 1.44),
      ("Gitterroststufe 1000x270 mm, Masche 30/30, feuerverzinkt, mit Sicherheitskante", 64, "Stk", 38.90),
      ("Podestrost 30/3, Masche 30/30, feuerverzinkt, laut Verlegeplan", 28, "m²", 61.00),
      ("Tränenblech 5/7 mm, S235JR, Tafel 1250x2500 mm", 4, "Tafel", 212.00),
      ("Fracht Lkw mit Ladekran, Zone 2", 1, "pausch.", 120.00)],
     "Die Gitterroststufen wurden vom Vorlieferanten direkt geliefert, Lieferschein des Herstellers liegt bei."),
    ("06", "Stahlhandel_Murtal_RE_2024-06.pdf", "pdf", "SM-24-03377", "28.06.2024",
     ["Lieferscheine: LS-81688 vom 10.06.2024, LS-81742 vom 19.06.2024", "Kommission: P-2024-033 Tschermonegg, Pavillon Pfosten und Riegel",
      "Besteller: Hr. Feldhofer, technische Klärung Hr. Prettenthaler"],
     [("Formrohr 120x60x5 mm, S355J2H, Lagerlänge 6 m", 1960, "kg", 1.61),
      ("Flachstahl 100x12 mm, S355J2, für Schwerter", 540, "kg", 1.15),
      ("Edelstahl-Rundrohr 1.4301, 42,4x2 mm, geschliffen Korn 240", 72, "m", 14.80),
      ("Edelstahlblech 1.4301, 2 mm, 2B, Tafel 1250x2500 mm", 3, "Tafel", 286.00),
      ("Fracht Lkw mit Ladekran, Zone 2", 1, "pausch.", 95.00)],
     "Edelstahl wurde getrennt vom Schwarzmaterial auf eigenen Paletten mit Folienschutz geliefert."),
]
STAHL_BRUTTO: dict[str, float] = {}
for _m, _datei, _art, _nr, _datum, _kopf, _pos, _hinweis in STAHL_MONATE:
    STAHL_BRUTTO[_m] = summe(_pos)[1]
    _opt = dict(fusszeile=STAHL["fuss"])
    if _art == "scan":
        _opt["stempel"] = ("EINGELANGT|04.03.2024|Buchhaltung PK" if _m == "02" else "EINGELANGT|05.06.2024|Buchhaltung PK")
    if _datei.startswith("scan_"):
        _opt["nn"] = True
    dok(ER + "Stahlhandel/" + _datei, _art, rechnung(
        STAHL, _nr, _datum, _pos, art="Sammelrechnung", kundennr="11840", zeilen_kopf=_kopf,
        vortext=f"Wir verrechnen Ihnen die Lieferungen des Monats {_m}/2024 wie folgt:",
        schluss=[_hinweis] + STAHL_SCHLUSS), **_opt)

dok(ER + "Stahlhandel/Stahlhandel_Murtal_Gutschrift_Verbandsrohre.pdf", "pdf", rechnung(
    STAHL, "GS-24-0098", "14.05.2024", [
        ("Rundrohr 139,7x5 mm, S355J2H, Rücknahme von 6 Stangen mit falscher Fixlänge (5.840 statt 6.480 mm)", 598, "kg", 1.72),
        ("Sägezuschnitt, irrtümlich verrechnet", 6, "Schnitt", 4.50),
        ("Abholung durch unseren Lkw am 07.05.2024", 1, "pausch.", 0.00),
    ], art="Gutschrift", nummer_wort="Gutschriftnummer", kundennr="11840",
    zeilen_kopf=["zu Sammelrechnung SM-24-02104 vom 30.04.2024", "Reklamation Hr. Feldhofer vom 02.05.2024"],
    vortext="Aufgrund Ihrer Reklamation schreiben wir Ihnen folgende Positionen gut. Die Ersatzstangen in richtiger Länge wurden am 07.05.2024 geliefert und werden mit der Sammelrechnung Mai nicht nochmals berechnet.",
    schluss=["Der Gutschriftsbetrag wird mit der nächsten Zahlung verrechnet. Wir bedauern das Versehen unseres Zuschnitts.",
             "Sachbearbeiterin: Marlies Pichler, Innendienst"]), fusszeile=STAHL["fuss"])


# --- Serie 2: Stromrechnungen Energie Murfeld (Scans) -------------------------------
def _p4(x: float) -> str:
    return f"{x:.4f}".replace(".", ",")


def strom(nr: str, datum: str, zeitraum: str, ht: int, nt: int, spitze: int, hinweis: str, abzug: float = 0.0) -> str:
    zeilen = [("Energie Wirkarbeit Hochtarif", ht, "kWh", 0.1486), ("Energie Wirkarbeit Niedertarif", nt, "kWh", 0.1129),
              ("Netznutzung Arbeit, Netzebene 6", ht + nt, "kWh", 0.0412), ("Netznutzung Leistung (Monatsspitze)", spitze, "kW", 4.85),
              ("Elektrizitätsabgabe", ht + nt, "kWh", 0.0150), ("Grundpreis und Messentgelt Lastprofilzähler", 1, "Monat", 38.60)]
    z = list(ENERGIE["kopf"]) + [""] + EMPF + ["", f">> Rechnungsnummer: {nr}", f">> Rechnungsdatum: {datum}",
                                               ">> Kundennummer: 300418", ">> Vertragskonto: 7700 418 002", "",
                                               f"# Stromrechnung {zeitraum}", "",
                                               "Anlage: Werk und Büro, Industriestraße 8, 8472 Sankt Veit am Forst",
                                               "Zählpunkt: AT00999900000000000000000300418 · Zähler Nr. 55504187 · Tarif Gewerbe Aktiv 100",
                                               "", "| Position | Menge | Einheit | Preis EUR | Betrag EUR |"]
    netto = 0.0
    for bez, m, einh, preis in zeilen:
        betrag = round(m * preis, 2)
        netto += betrag
        z.append(f"| {bez} | {f'{m:,}'.replace(',', '.')} | {einh} | {_p4(preis)} | {eur(betrag)} |")
    netto = round(netto, 2)
    ust = round(netto * 0.2, 2)
    z += ["", f">> Summe netto: {eur(netto)} EUR", f">> 20 % Umsatzsteuer: {eur(ust)} EUR",
          f">> Rechnungsbetrag: {eur(netto + ust)} EUR"]
    if abzug:
        z += [f">> abzüglich Guthaben aus der Jahresabrechnung 2023: - {eur(abzug)} EUR",
              f">> Einzugsbetrag: {eur(netto + ust - abzug)} EUR"]
    z += ["", hinweis, "",
          "Der Betrag wird mit SEPA-Firmenlastschrift zum 15. des Folgemonats von Ihrem Konto AT22 9999 7000 0815 4400 eingezogen.",
          "Ihr Ansprechpartner für Gewerbekunden: Christoph Neuhold, Durchwahl 914."]
    STROM_BRUTTO[nr] = round(netto + ust - abzug, 2)
    return "\n".join(z)


STROM_BRUTTO: dict[str, float] = {}
dok(ER + "Energie/Strom_Werk_2024-01.pdf", "scan", strom(
    "EM-2024-0118833", "05.02.2024", "Jänner 2024", 14820, 5310, 96,
    "Verbrauch im Vergleich zum Jänner des Vorjahres: plus 3,1 %."),
    fusszeile=ENERGIE["fuss"], stempel="EINGELANGT|07.02.2024|Buchhaltung PK")
dok(ER + "Energie/Strom_Werk_2024-02.pdf", "scan", strom(
    "EM-2024-0231907", "05.03.2024", "Februar 2024", 13940, 4980, 91,
    "Bitte beachten Sie: Die Lastschrift für Jänner 2024 wurde von Ihrer Bank nicht eingelöst. Der Betrag wird gemeinsam mit dieser Rechnung neuerlich eingezogen, Rücklastspesen 6,50 EUR."),
    fusszeile=ENERGIE["fuss"], guete="schlecht")
dok(ER + "Energie/Strom_Werk_2024-03.pdf", "scan", strom(
    "EM-2024-0345120", "04.04.2024", "März 2024", 15260, 5640, 104,
    "Die Monatsspitze von 104 kW wurde am 14.03.2024 in der Viertelstunde ab 10:15 Uhr gemessen. Ab einer Spitze von 100 kW empfehlen wir ein Gespräch über ein Lastmanagement."),
    fusszeile=ENERGIE["fuss"], stempel="EINGELANGT|08.04.2024|Buchhaltung PK")
dok(ER + "Energie/scan_0131.pdf", "scan", strom(
    "EM-2024-0458266", "06.05.2024", "April 2024", 12480, 4120, 88,
    "Mit dieser Rechnung haben wir Ihr Guthaben aus der Jahresabrechnung 2023 berücksichtigt.", abzug=412.60),
    fusszeile=ENERGIE["fuss"], nn=True)

# --- weitere Eingangsrechnungen ------------------------------------------------------
dok(ER + "Verzinkerei_Obersteier_VO-2024-1188.pdf", "scan", rechnung(
    VERZ, "VO-2024-1188", "22.03.2024", [
        ("Feuerverzinken nach EN ISO 1461, Stahlkonstruktion Stützen und Binder, Los 1", 9480, "kg", 0.62),
        ("Feuerverzinken nach EN ISO 1461, Stahlkonstruktion Kopfplatten und Kleinteile, Los 2", 1310, "kg", 0.78),
        ("Zinkpreiszuschlag März 2024", 10790, "kg", 0.04),
        ("Nacharbeit Zinkspitzen entfernen, Passflächen freischleifen", 6.5, "h", 58.00),
        ("Rücktransport Sattelzug nach Sankt Veit am Forst", 1, "Fuhre", 290.00),
    ], kundennr="K-2207", zeilen_kopf=["Ihr Lieferschein: 24-0311 vom 13.03.2024", "Kommission: P-2024-015 Kernstock Hallenzubau",
                                      "Übernahme im Werk Erzbach: 14.03.2024, Rücklieferung: 21.03.2024"],
    schluss=["Schichtdickenprotokoll liegt der Lieferung bei, mittlere Schichtdicke 96 µm.",
             "Zahlbar innerhalb von 21 Tagen ohne Abzug. Bei Beanstandungen bitte Kommission und Losnummer angeben."]),
    fusszeile=VERZ["fuss"], stempel="EINGELANGT|26.03.2024|Buchhaltung PK", schrift="serif")

dok(ER + "doc04418.pdf", "pdf", rechnung(
    HIRSCH, "R2405518", "31.05.2024", [
        ("Argon 4.6, Flasche 50 l / 200 bar, Füllung", 14, "Fl.", 61.40),
        ("Mischgas M21 (82 % Argon, 18 % CO2), Bündel 12 x 50 l, Füllung", 2, "Bündel", 548.00),
        ("Sauerstoff technisch, Flasche 50 l, Füllung", 6, "Fl.", 29.80),
        ("Acetylen, Flasche 40 l, Füllung", 3, "Fl.", 88.50),
        ("Flaschen- und Bündelmiete Mai 2024 laut Bestandsliste", 1, "Monat", 212.00),
        ("Massivdraht G3Si1, 1,2 mm, Fassspule 250 kg", 2, "Fass", 472.50),
        ("Gefahrgut- und Mautzuschlag je Anlieferung", 3, "Tour", 18.00),
    ], kundennr="40112", zeilen_kopf=["Lieferscheine: 77105, 77268, 77391", "Zustellung: Werk Industriestraße, Gaselager"],
    schluss=["Zahlbar innerhalb von 14 Tagen ohne Abzug. Leergut bitte bei der nächsten Tour bereitstellen.",
             "Flaschenbestand per 31.05.2024: 38 Flaschen, 4 Bündel."]), fusszeile=HIRSCH["fuss"], nn=True)

dok(ER + "scan_0122.pdf", "scan", rechnung(
    KAINZ, "2024-0719", "19.04.2024", [
        ("HV-Garnitur M20x70, Festigkeitsklasse 10.9, feuerverzinkt, nach EN 14399-4", 480, "Stk", 2.18),
        ("HV-Garnitur M16x55, Festigkeitsklasse 10.9, feuerverzinkt, nach EN 14399-4", 320, "Stk", 1.34),
        ("Verbundankerstange M16x190, Stahl 8.8, feuerverzinkt", 96, "Stk", 3.95),
        ("Injektionsmörtel Vinylester, Kartusche 420 ml, inkl. Statikmischer", 30, "Stk", 17.60),
        ("Sechskantschraube M12x40, 8.8, verzinkt, Paket zu 100 Stk", 6, "Pkg", 21.40),
    ], kundennr="1094", zeilen_kopf=["Abholung durch Hr. Gschier am 18.04.2024", "Kommission: Kernstock Montage"],
    schluss=["Chargenzeugnisse der HV-Garnituren wurden per Post an Ihr Qualitätsmanagement gesandt.",
             "Zahlbar innerhalb von 10 Tagen mit 3 % Skonto oder 30 Tagen netto."]),
    fusszeile=KAINZ["fuss"], guete="schlecht", nn=True)

dok(ER + "Glas_Lackner_AZ-24-0212.pdf", "scan", rechnung(
    GLAS, "AZ-24-0212", "03.07.2024", [
        ("Anzahlung 40 % auf Auftrag 24-1177: Fassadenverglasung Pavillon, 2-fach-Isolierglas mit VSG 2x8 mm außen, 38 Elemente, 142 m²", 1, "pausch.", 23856.00),
    ], art="Anzahlungsrechnung", kundennr="30771",
    zeilen_kopf=["Auftragsbestätigung: 24-1177 vom 28.06.2024", "Kommission: P-2024-033 Tschermonegg", "Auftragswert netto: 59.640,00 EUR"],
    vortext="Laut Auftragsbestätigung stellen wir Ihnen vor Beginn der Produktion die vereinbarte Anzahlung in Rechnung.",
    schluss=["Die Produktion wird nach Eingang der Anzahlung eingeplant, Fertigungszeit rund fünf Wochen.",
             "Zahlbar sofort nach Erhalt ohne Abzug. Die Anzahlung wird in der Schlussrechnung abgezogen."]),
    fusszeile=GLAS["fuss"], stempel="EINGELANGT|05.07.2024|Buchhaltung PK")

LACK_POS = [
    ("Pulverlack Polyester Fassadenqualität, RAL 7016 Anthrazitgrau, Feinstruktur matt, Karton 25 kg", 24, "Kart.", 168.00),
    ("Pulverlack Polyester Fassadenqualität, RAL 9006 Weißaluminium, glatt seidenglänzend, Karton 25 kg", 8, "Kart.", 181.50),
    ("Zinkphosphat-Vorbehandlung, Konzentrat, Kanister 30 kg", 4, "Kan.", 96.00),
    ("Abdeckstopfen Silikon, Sortiment konisch 8 bis 30 mm", 2, "Sort.", 54.00),
]
LACK_BRUTTO = summe(LACK_POS)[1]
dok(ER + "scan_0127.pdf", "scan", rechnung(
    LACK, "LW-24-0733", "08.04.2024", LACK_POS, kundennr="5518",
    zeilen_kopf=["Lieferschein: 24-2290 vom 04.04.2024", "Lieferadresse: Lager Bahnhofstraße 31, Pulverbeschichtung"],
    schluss=["Chargen: RAL 7016 Charge 24-0388, RAL 9006 Charge 24-0291.",
             "Zahlbar innerhalb von 30 Tagen netto. Per Fax vorab, Original folgt mit der Post."]),
    fusszeile=LACK["fuss"], guete="fax", nn=True)

dok(ER + "Lackwerk_Mahnung_2024-06-05.pdf", "scan", brief(
    LACK, EMPF + ["z. Hd. Buchhaltung"], "Rebenau, 05.06.2024", "1. Mahnung zu Rechnung LW-24-0733 vom 08.04.2024", [
        "Sehr geehrte Damen und Herren,",
        f"bei der Durchsicht unserer Konten haben wir festgestellt, dass die oben genannte Rechnung über {eur(LACK_BRUTTO)} EUR nur zum Teil beglichen wurde. Am 10.05.2024 ist bei uns ein Betrag von {eur(LACK_BRUTTO - 2540.16)} EUR eingegangen, sodass noch 2.540,16 EUR offen sind.",
        "Eine Mängelrüge zu dieser Lieferung liegt unserem Verkauf zwar vor, eine Gutschrift wurde aber bisher nicht vereinbart. Ein Abzug vom Rechnungsbetrag ohne unsere Zustimmung ist nach unseren Lieferbedingungen nicht zulässig.",
        "Wir ersuchen Sie, den offenen Betrag bis spätestens 19.06.2024 auf unser Konto zu überweisen. Sollte sich Ihre Zahlung mit diesem Schreiben überschnitten haben, betrachten Sie es bitte als gegenstandslos.",
        "Für Rückfragen zur Reklamation wenden Sie sich bitte an unseren Anwendungstechniker Herrn Ing. Robert Skoff, Durchwahl 622.",
    ], "Mit freundlichen Grüßen\nLackwerk Südsteiermark GmbH\nDebitorenbuchhaltung\ni. A. Gerlinde Wratschko"),
    fusszeile=LACK["fuss"], stempel="EINGELANGT|07.06.2024|Buchhaltung PK")

dok("Buchhaltung/Schriftverkehr/Lackwerk_Rechnungskuerzung_Antwort.docx", "docx", brief(
    AM, ["Lackwerk Südsteiermark GmbH", "Debitorenbuchhaltung, Frau Wratschko", "Rebenweg 15", "8461 Rebenau"],
    f"{ORT}, 11.06.2024", "Ihre Mahnung vom 05.06.2024, Rechnung LW-24-0733: Einbehalt wegen Farbtonabweichung", [
        "Sehr geehrte Frau Wratschko,",
        "Ihre Mahnung haben wir erhalten. Der Abzug von 2.540,16 EUR ist kein Versehen, sondern ein Einbehalt, den wir Ihrem Verkauf am 29.04.2024 schriftlich angekündigt haben.",
        "Zwölf der 24 Kartons RAL 7016 Feinstruktur aus der Charge 24-0388 weichen im Farbton sichtbar von der Charge ab, mit der wir die ersten beiden Häuser der Wohnanlage Sonnleiten beschichtet haben. Ihr Anwendungstechniker Herr Ing. Skoff hat das am 25.04.2024 bei uns in der Bahnhofstraße an Musterblechen selbst gemessen und bestätigt (Abweichung Delta E 1,9). Die zwölf Kartons stehen seither ungeöffnet zur Abholung bereit.",
        "Wir haben daher den Wert dieser zwölf Kartons von 2.016,00 EUR netto zuzüglich Umsatzsteuer, das sind 2.419,20 EUR, sowie die Kosten für das Entlacken und Neubeschichten von acht Geländerfeldern (pauschal 100,80 EUR netto, 120,96 EUR brutto) einbehalten.",
        "Wir ersuchen um eine Gutschrift in dieser Höhe und um Abholung der Ware. Sobald die Gutschrift vorliegt, ist die Rechnung aus unserer Sicht ausgeglichen. Weitere Mahnungen bitten wir bis zur Klärung zu unterlassen.",
    ], "Mit freundlichen Grüßen\nAchleitner Metallbau GmbH\nPetra Kaltenegger, Buchhaltung\nin Kopie: Jürgen Feldhofer, Einkauf"),
    fusszeile=FUSS_AM, autor="Petra Kaltenegger")

dok(ER + "IMG_2217.jpg", "foto", rechnung(
    HOEDL, "24-0466", "17.05.2024", [
        ("Mobilkran 60 t mit Fahrer, Einsatz 14.05. und 15.05.2024", 17.5, "h", 148.00),
        ("An- und Abfahrt Mobilkran, je Einsatztag", 2, "Tag", 180.00),
        ("Anschläger mit Funk, 14.05.2024", 8, "h", 52.00),
        ("Lastverteilplatten 4 Stk, Miete", 2, "Tag", 35.00),
    ], zeilen_kopf=["Einsatzort: Kernstock Logistik, Hallenzubau", "Einsatzbestätigung unterschrieben: A. Gschier"],
    schluss=["Zahlbar innerhalb von 14 Tagen ohne Abzug."]), fusszeile=HOEDL["fuss"], nn=True)

dok("Buchhaltung/Ablage/IMG_2291.jpg", "foto", """
>> Gasthof Zur Alten Schmiede
>> Familie Pronegg · Dorfplatz 3, 8472 Sankt Veit am Forst
>> UID ATU86110342

!! Rechnung Nr. 004417 · Tisch 12 · 18.04.2024 13:52

| Anz. | Artikel | EUR |
| 4 | Tagesteller Zwiebelrostbraten | 75,60 |
| 1 | Backhendlsalat | 14,90 |
| 5 | Frittatensuppe | 24,50 |
| 3 | Apfelsaft gespritzt 0,5 | 12,60 |
| 2 | Bier alkoholfrei 0,5 | 9,40 |
| 5 | Verlängerter | 16,50 |
| 2 | Topfenstrudel | 11,80 |

>> Summe: 165,30 EUR
>> darin 10 % USt: 11,90 · 20 % USt: 5,73
>> gegeben bar: 180,00 EUR

Bewirtungsbeleg, handschriftlich ergänzt:
Anlass: Besprechung Terminplan Sonnleiten Haus 2 bis 4
Gäste: Hr. Bmstr. Jauk und Fr. Reinisch (Raiffbau Wohnen)
von uns: G. Achleitner, M. Prettenthaler, K. Lesjak
Trinkgeld 14,70 · aus der Kassa ersetzt, Beleg K-04/11
""", nn=True, pt=12.0)

dok("Buchhaltung/Ablage/IMG_2304.jpg", "foto", """
>> Baumarkt Hagebichler GmbH
>> Filiale Murfeld · Gewerbezeile 30, 8470 Murfeld
>> UID ATU84007719

!! Kassabon 0871-22-5519 · 23.04.2024 07:41

| Artikel | Menge | EUR |
| Trennscheibe Inox 125x1,0 mm, 25er Dose | 2 | 37,80 |
| Fächerschleifscheibe 125 mm K60 | 10 | 28,90 |
| Kabelbinder schwarz 360 mm, 100 Stk | 3 | 14,70 |
| Markierspray neonrot 500 ml | 4 | 23,60 |
| Abdeckplane 4x6 m | 1 | 18,99 |

>> Summe inkl. 20 % USt: 123,99 EUR
>> Nettobetrag: 103,33 · USt: 20,66
>> Bar bezahlt: 130,00 · Rückgeld: 6,01

Es bediente Sie: Kassa 3. Umtausch nur mit Bon innerhalb von 14 Tagen.
Vermerk: Baustelle Kernstock, dringend, Lukas F. geschickt.
Kassa-Beleg K-04/14
""", nn=True, pt=12.0)

# --- Brightforge Tooling (englisch) --------------------------------------------------
BRIGHT_EMPF = ["Achleitner Metallbau GmbH", "Attn. Mr Juergen Feldhofer, Purchasing", "Industriestrasse 8", "8472 Sankt Veit am Forst", "AUSTRIA"]
dok(ER + "Brightforge/Brightforge_Invoice_Bandsaw.pdf", "pdf", "\n".join(BRIGHT["kopf"] + [""] + BRIGHT_EMPF + [
    "", ">> Invoice No.: INV-GB-24-0388", ">> Invoice date: 2 April 2024", ">> Customer account: AT-0417",
    ">> Your order: PO 24-0093 dated 29 January 2024", ">> Our sales order: SO-11842", "",
    "# Commercial Invoice INV-GB-24-0388", "",
    "| Item | Description | Qty | Unit price GBP | Amount GBP |",
    "| 1 | Horizontal semi-automatic bandsaw BF-460 HA, cutting capacity 460 mm round / 460 x 620 mm flat, hydraulic vice, variable blade speed 18 to 110 m/min, serial no. BF460-24-0173 | 1 | 16,900.00 | 16,900.00 |",
    "| 2 | Bi-metal saw blade 5,450 x 41 x 1.3 mm, 3/4 TPI | 6 | 78.00 | 468.00 |",
    "| 3 | Roller conveyor, infeed side, length 2 m, load 600 kg/m | 2 | 310.00 | 620.00 |",
    "| 4 | Export crating and road freight, DAP Sankt Veit am Forst (Incoterms 2020) | 1 | 472.00 | 472.00 |",
    "", ">> Total goods and freight: GBP 18,460.00", ">> UK VAT (zero-rated export): GBP 0.00", ">> Total due: GBP 18,460.00", "",
    "Country of origin: United Kingdom. Commodity code 8461 50 11. Gross weight 2,140 kg, one crate 3.2 x 1.4 x 1.9 m.",
    "Import VAT and any customs duty in the country of destination are payable by the buyer and are not included in this invoice.",
    "Payment terms: bank transfer in pounds sterling within 14 days of delivery. Please quote the invoice number with your payment.",
    "Warranty: 24 months on mechanical parts, 12 months on electrical and hydraulic components, starting with the date of commissioning.",
    "Commissioning and operator training by our service partner are booked for calendar week 16 and will be invoiced separately at cost.",
    "", "Thank you for your business.", "Helen Ashworth, Export Sales Administration"]), fusszeile=BRIGHT["fuss"])

dok(ER + "Brightforge/document(3).pdf", "pdf", "\n".join(BRIGHT["kopf"] + [""] + BRIGHT_EMPF + [
    "", ">> Credit Note No.: CN-GB-24-0051", ">> Date: 30 April 2024", ">> Customer account: AT-0417",
    ">> Relating to: sales order SO-11842", "",
    "# Credit Note CN-GB-24-0051", "",
    "Dear Mr Feldhofer,",
    "",
    "Further to your e-mail of 19 April 2024 and the photographs taken by your workshop manager when the crate was opened, we accept your claim in full and credit your account as follows:",
    "",
    "| Item | Reason for credit | Qty | Unit price GBP | Amount GBP |",
    "| 1 | Coolant pump with tank, housing cracked in transit. A replacement unit was dispatched by courier on 24 April 2024 free of charge; this amount is a goodwill allowance for the machine downtime. | 1 | 420.00 | 420.00 |",
    "| 2 | Bi-metal saw blade 5,450 x 41 x 1.3 mm short-shipped (five delivered instead of six) | 1 | 78.00 | 78.00 |",
    "", ">> Total credit: GBP 498.00", "",
    "As your payment for the machine has already reached us in full, the credit will be held on your account and set off against your next order. If you would prefer a refund by bank transfer, please let us know.",
    "The damaged pump does not need to be returned. Please dispose of it locally.",
    "We apologise for the inconvenience caused.",
    "", "Kind regards", "Helen Ashworth, Export Sales Administration"]), fusszeile=BRIGHT["fuss"], nn=True)

dok(ER + "Brightforge/scan_0158.pdf", "scan", "\n".join(BRIGHT["kopf"] + [""] + [
    "Achleitner Metallbau GmbH", "Accounts Payable", "Industriestrasse 8", "8472 Sankt Veit am Forst", "AUSTRIA", "",
    ">> By fax and post", ">> 5 August 2024", ">> Customer account: AT-0417", "",
    "!! Overdue account: first reminder", "",
    "Dear Sir or Madam,",
    "",
    "According to our records the following invoice remains unpaid although it fell due more than 30 days ago:",
    "",
    "| Invoice | Date | Due date | Description | Amount GBP |",
    "| INV-GB-24-0611 | 3 June 2024 | 3 July 2024 | Spare parts: carbide blade guides (2 sets), drive belt, wire chip brush (4), service kit | 2,184.50 |",
    "| less credit CN-GB-24-0051 | 30 April 2024 | | set off as agreed | - 498.00 |",
    "", ">> Balance outstanding: GBP 1,686.50", "",
    "We would be grateful if you could settle this balance by 19 August 2024. Under our terms of sale we are entitled to charge interest on late payments at 8 % above the Bank of England base rate; we have not done so on this occasion.",
    "If there is a query on the invoice, or if payment has been made in the last few days, please contact me directly so that we can update our ledger.",
    "Please note that further spare part orders can only be dispatched once the account is in order.",
    "", "Yours faithfully", "Daniel Okafor, Credit Control", "Direct line +44 114 555 0147"]),
    fusszeile=BRIGHT["fuss"], guete="fax", nn=True)

dok("Buchhaltung/Schriftverkehr/Brightforge_Bankdaten_Mail.txt", "txt", """
Von: Petra Kaltenegger
An: Sabine Achleitner-Roth; Jürgen Feldhofer
Datum: Mi, 21.08.2024 08:12
Betreff: WG: Important - updated remittance details for Brightforge Tooling

Bitte NICHT umstellen, bevor ich das geklärt habe. Die Absenderadresse hat ein "s" zu viel,
und wir haben erst vor zwei Wochen ganz normal auf die alte Verbindung gezahlt. Ich rufe heute
Herrn Okafor unter der Nummer von der Originalrechnung an. PK

-----Ursprüngliche Nachricht-----
From: Accounts Receivable <accounts@brightforge-toolings.example>
Sent: Tuesday, 20 August 2024 17:46
To: buchhaltung@achleitner-metallbau.example
Subject: Important - updated remittance details for Brightforge Tooling

Dear valued customer,

Please be informed that due to an ongoing audit our usual bank account is temporarily
not available for incoming payments. With immediate effect, kindly remit all outstanding
and future invoices to our new account held with our subsidiary:

Beneficiary: BF Tooling Trade Services
IBAN: GB61 9999 4004 5522 7190 03
Reference: your invoice number

We kindly ask you to confirm by return e-mail that your vendor master data has been
updated, and to send us the remittance advice for the balance of GBP 1,686.50 today,
as the old account will reject transfers from tomorrow.

Thank you for your prompt cooperation.

Best regards
Accounts Receivable Team
Brightforge Tooling Ltd.

-----
Nachtrag PK, 21.08.2024 11:30: Telefonat mit Daniel Okafor (Credit Control, Sheffield).
Die Nachricht stammt nicht von Brightforge, die Bankdaten sind unverändert. Er kennt
solche Fälle von zwei anderen Abnehmern. Stammdaten bleiben wie sie sind. Dominik Pölzl
sperrt die Absenderdomain, ich habe die Volksbank (Hr. Krenn) informiert.
""")

# --- Ausgangsrechnungen: Serie Teilrechnungen Wohnanlage Sonnleiten -----------------
RAIFF = ["Raiffbau Wohnen GmbH", "Rechnungsprüfung, z. Hd. Frau Reinisch", "Grazer Straße 40", "8010 Graz"]
AR_SCHLUSS = ["Zahlbar innerhalb von 30 Tagen netto nach Rechnungseingang auf unser Konto bei der Volksbank Murfeld, IBAN AT22 9999 7000 0815 4400.",
              "Der Deckungsrücklass wird mit der Schlussrechnung abgerechnet. Die Leistung wurde im angegebenen Zeitraum erbracht.",
              "Für Rückfragen zur Abrechnung: Petra Kaltenegger, Durchwahl 14. Technische Rückfragen: Markus Prettenthaler, Durchwahl 22."]
TEILRECHNUNGEN = [
    ("1", "AR-2024-0031", "28.02.2024", "Haus 1", "08.01. bis 23.02.2024", [
        ("Balkonkonstruktion Stahl feuerverzinkt, vorgestellt auf Stützen, geliefert und montiert", 12, "Stk", 4850.00),
        ("Balkongeländer Flachstahl mit Füllstäben, pulverbeschichtet RAL 7016, Höhe 1,10 m", 86, "m", 286.00),
        ("Stiegengeländer Stiegenhaus mit Edelstahlhandlauf, 4 Geschoße", 1, "pausch.", 9800.00)]),
    ("2", "AR-2024-0074", "24.04.2024", "Haus 2", "26.02. bis 19.04.2024", [
        ("Balkonkonstruktion Stahl feuerverzinkt, vorgestellt auf Stützen, geliefert und montiert", 12, "Stk", 4850.00),
        ("Balkongeländer Flachstahl mit Füllstäben, pulverbeschichtet RAL 7016, Höhe 1,10 m", 84.5, "m", 286.00),
        ("Stiegengeländer Stiegenhaus mit Edelstahlhandlauf, 4 Geschoße", 1, "pausch.", 9800.00),
        ("Regiearbeiten laut Regiebericht 07: Anpassung Konsolen an geänderte Attika", 14, "h", 68.00)]),
    ("3", "AR-2024-0118", "26.06.2024", "Haus 3", "22.04. bis 21.06.2024", [
        ("Balkonkonstruktion Stahl feuerverzinkt, vorgestellt auf Stützen, geliefert und montiert", 10, "Stk", 4850.00),
        ("Balkongeländer Flachstahl mit Füllstäben, pulverbeschichtet RAL 7016, Höhe 1,10 m", 71, "m", 286.00),
        ("Stiegengeländer Stiegenhaus mit Edelstahlhandlauf, 3 Geschoße", 1, "pausch.", 7600.00),
        ("Absturzsicherung für bodentiefe Fenster, Flachstahl pulverbeschichtet, Breite 1,20 m", 8, "Stk", 412.00)]),
    ("4", "AR-2024-0163", "28.08.2024", "Haus 4", "24.06. bis 23.08.2024", [
        ("Balkonkonstruktion Stahl feuerverzinkt, vorgestellt auf Stützen, geliefert und montiert", 10, "Stk", 4850.00),
        ("Balkongeländer Flachstahl mit Füllstäben, pulverbeschichtet RAL 7016, Höhe 1,10 m", 70.5, "m", 286.00),
        ("Stiegengeländer Stiegenhaus mit Edelstahlhandlauf, 3 Geschoße", 1, "pausch.", 7600.00),
        ("Einhausung Müllplatz, Stahlrahmen mit Lochblechfüllung, zweiflügeliges Tor", 1, "pausch.", 11350.00)]),
]
TR_ZAHLUNG: dict[str, float] = {}
for _n, _nr, _datum, _haus, _zeit, _pos in TEILRECHNUNGEN:
    _brutto = summe(_pos)[1]
    _rueck = round(_brutto * 0.05, 2)
    TR_ZAHLUNG[_n] = round(_brutto - _rueck, 2)
    dok(AR + f"Raiffbau/{_nr}_Raiffbau_Teilrechnung_{_n}.pdf", "pdf", rechnung(
        AM, _nr, _datum, _pos, empf=RAIFF, betreff=f"{_n}. Teilrechnung {_nr}: Wohnanlage Sonnleiten, {_haus}",
        kundennr="20117", zeilen_kopf=["Projekt: P-2024-007", "Ihr Auftrag: 4500-23-0871 vom 14.11.2023", f"Leistungszeitraum: {_zeit}"],
        vortext=f"Für die im Leistungszeitraum fertiggestellten und von Ihrer örtlichen Bauaufsicht bestätigten Arbeiten an {_haus} erlauben wir uns, wie folgt zu verrechnen:",
        abzug=("abzüglich 5 % Deckungsrücklass", _rueck), schluss=AR_SCHLUSS), fusszeile=FUSS_AM)

dok(AR + "AR-2024-0171_Kernstock_Schlussrechnung.pdf", "pdf", rechnung(
    AM, "AR-2024-0171", "12.09.2024", [
        ("Stahltragwerk Hallenzubau laut Auftrag: Stützen, Binder, Pfetten, Verbände, feuerverzinkt, geliefert und montiert (Pauschale)", 1, "pausch.", 318000.00),
        ("Nachtrag N1: zusätzliche Kranbahnkonsolen Achse C, 12 Stk, inkl. Statik", 1, "pausch.", 11400.00),
        ("Nachtrag N2: Vordach über der Verladerampe, 14 x 3,5 m, Stahlkonstruktion ohne Eindeckung", 1, "pausch.", 8250.00),
    ], empf=["Kernstock Logistik GmbH", "Geschäftsleitung, Herrn Mag. Kernstock", "Frachtstraße 2", "8471 Auwiesen"],
    betreff="Schlussrechnung AR-2024-0171: Lagerhalle Zubau, Stahltragwerk", kundennr="20131",
    zeilen_kopf=["Projekt: P-2024-015", "Ihr Auftrag vom 19.01.2024", "Leistungszeitraum: 04.03. bis 30.08.2024", "Förmliche Übernahme: 05.09.2024"],
    vortext="Nach der förmlichen Übernahme am 05.09.2024 legen wir die Schlussrechnung über sämtliche Leistungen samt den beiden beauftragten Nachträgen.",
    abzug=("abzüglich erhaltene Abschlagszahlungen (86.400,00 EUR und 172.800,00 EUR)", 259200.00),
    schluss=["Zahlbar innerhalb von 30 Tagen netto. Der vereinbarte Haftrücklass von 3 % der Schlussrechnungssumme wird durch eine Bankgarantie der Volksbank Murfeld abgelöst, die Ihnen gesondert zugeht.",
             "Wir bedanken uns für die gute Zusammenarbeit auf der Baustelle."]), fusszeile=FUSS_AM)

RANFTL = ["Tischlerei Ranftl GmbH", "Herrn Josef Ranftl", "Sägewerkstraße 3", "8473 Lindenegg"]
dok(AR + "AR-2024-0048_Ranftl_Silostiege.pdf", "pdf", rechnung(
    AM, "AR-2024-0048", "14.03.2024", [
        ("Stahlstiege gerade zum Spänesilo, 14 Stufen Gitterrost, Wangen UPE 180, feuerverzinkt", 1, "Stk", 5980.00),
        ("Podest 2,4 x 1,2 m mit Geländer und Fußleiste, feuerverzinkt", 1, "Stk", 2340.00),
        ("Steigleiter mit Rückenschutz, Steighöhe 4,2 m, zum Silodach", 1, "Stk", 1150.00),
        ("Montage inklusive Befestigungsmaterial und Hubsteiger", 1, "pausch.", 400.00),
    ], empf=RANFTL, kundennr="20244", zeilen_kopf=["Unser Angebot: A-2024-011 vom 22.01.2024", "Montage abgeschlossen: 08.03.2024"],
    schluss=["Zahlbar innerhalb von 14 Tagen ohne Abzug auf unser Konto bei der Volksbank Murfeld, IBAN AT22 9999 7000 0815 4400.",
             "Wir danken für Ihren Auftrag und wünschen viel Freude mit der neuen Anlage."]), fusszeile=FUSS_AM)

dok(MAHN + "Ranftl_Zahlungserinnerung_2024-04-19.docx", "docx", brief(
    AM, RANFTL, f"{ORT}, 19.04.2024", "Zahlungserinnerung zu Rechnung AR-2024-0048 vom 14.03.2024", [
        "Sehr geehrter Herr Ranftl,",
        "im Tagesgeschäft kann eine Rechnung leicht einmal liegen bleiben. Bei der Durchsicht unserer Konten ist uns aufgefallen, dass der Betrag von 11.844,00 EUR für die Silostiege samt Podest und Steigleiter noch nicht bei uns eingegangen ist. Die Rechnung war am 28.03.2024 fällig.",
        "Wir bitten Sie, die Überweisung in den nächsten Tagen nachzuholen. Sollten Sie inzwischen bezahlt haben, ist dieses Schreiben gegenstandslos.",
        "Falls es an der Anlage etwas zu beanstanden gibt, lassen Sie es uns bitte wissen. Herr Prettenthaler kommt gern noch einmal vorbei.",
    ], "Mit freundlichen Grüßen\nAchleitner Metallbau GmbH\nPetra Kaltenegger\nBuchhaltung"), fusszeile=FUSS_AM, autor="Petra Kaltenegger")

dok(MAHN + "Ranftl_2_Mahnung_2024-05-10.docx", "docx", brief(
    AM, RANFTL, f"{ORT}, 10.05.2024", "2. Mahnung zu Rechnung AR-2024-0048 vom 14.03.2024", [
        "Sehr geehrter Herr Ranftl,",
        "auf unsere Zahlungserinnerung vom 19.04.2024 haben wir weder eine Zahlung noch eine Nachricht von Ihnen erhalten. Auch telefonisch konnten wir Sie am 02.05. und am 07.05.2024 nicht erreichen.",
        "Offen sind der Rechnungsbetrag von 11.844,00 EUR und Mahnspesen von 15,00 EUR, zusammen 11.859,00 EUR. Wir ersuchen Sie, diesen Betrag bis spätestens 24.05.2024 zu überweisen.",
        "Nach Ablauf dieser Frist müssten wir Verzugszinsen in der gesetzlichen Höhe für Unternehmergeschäfte (9,2 Prozentpunkte über dem Basiszinssatz) ab dem Fälligkeitstag verrechnen und die Forderung unserem Rechtsanwalt übergeben. Das möchten wir uns und Ihnen ersparen.",
        "Wenn Sie die Summe derzeit nicht auf einmal aufbringen können, rufen Sie bitte Frau Mag. Achleitner-Roth an (Durchwahl 11). Über eine Zahlung in Raten lässt sich reden, über Schweigen nicht.",
    ], "Mit freundlichen Grüßen\nAchleitner Metallbau GmbH\nPetra Kaltenegger\nBuchhaltung"), fusszeile=FUSS_AM, autor="Petra Kaltenegger")

dok(MAHN + "scan_0149.pdf", "scan", "\n".join([
    "# Vereinbarung über Ratenzahlung", "",
    "abgeschlossen zwischen der Achleitner Metallbau GmbH, Industriestraße 8, 8472 Sankt Veit am Forst, vertreten durch Mag. Sabine Achleitner-Roth (Gläubigerin), und der Tischlerei Ranftl GmbH, Sägewerkstraße 3, 8473 Lindenegg, vertreten durch den Geschäftsführer Josef Ranftl (Schuldnerin).", "",
    "## 1. Anerkenntnis",
    "Die Schuldnerin anerkennt, der Gläubigerin aus der Rechnung AR-2024-0048 vom 14.03.2024 (Silostiege, Podest, Steigleiter) 11.844,00 EUR sowie Mahnspesen von 15,00 EUR, insgesamt 11.859,00 EUR, zu schulden. Einwendungen gegen die Leistung bestehen nicht.", "",
    "## 2. Raten",
    "Die Schuldnerin zahlt diese Summe in sechs Raten: fünf Raten zu je 2.000,00 EUR, fällig jeweils am 15., erstmals am 15.06.2024, und eine Schlussrate von 1.859,00 EUR am 15.11.2024. Maßgeblich ist der Eingang auf dem Konto der Gläubigerin, IBAN AT22 9999 7000 0815 4400.", "",
    "## 3. Zinsen",
    "Hält die Schuldnerin alle Termine ein, verzichtet die Gläubigerin auf Verzugszinsen. Die Mahnspesen sind in der Schlussrate enthalten.", "",
    "## 4. Terminverlust",
    "Ist die Schuldnerin mit einer Rate länger als zehn Tage in Verzug, wird der gesamte noch offene Rest sofort fällig. In diesem Fall werden Verzugszinsen von 9,2 Prozentpunkten über dem Basiszinssatz ab 28.03.2024 verrechnet, und die Gläubigerin darf die Forderung ohne weitere Mahnung gerichtlich geltend machen.", "",
    "## 5. Sonstiges",
    "Bis zur vollständigen Zahlung führt die Gläubigerin für die Schuldnerin neue Aufträge nur gegen Vorauskasse durch. Änderungen dieser Vereinbarung bedürfen der Schriftform.", "",
    "Sankt Veit am Forst, am 28.05.2024", "",
    "gez. Mag. Sabine Achleitner-Roth          gez. Josef Ranftl",
    "Achleitner Metallbau GmbH                 Tischlerei Ranftl GmbH (Firmenstempel)",
]), stempel="ORIGINAL|im Tresor Buchhaltung", stempel_pos=(0.55, 0.86), nn=True)

dok(AR + "AR-2024-0109_Koinegg_Einfahrtstor.docx", "docx", rechnung(
    AM, "AR-2024-0109", "13.06.2024", [
        ("Einfahrtstor zweiflügelig, lichte Breite 4,00 m, Rahmen Formrohr mit senkrechten Stäben, feuerverzinkt und pulverbeschichtet RAL 7016", 1, "Stk", 3480.00),
        ("Drehtorantrieb Unterflur, zwei Motoren, Steuerung, zwei Handsender, Lichtschranke", 1, "Satz", 2150.00),
        ("Gehtür passend zum Tor, Breite 1,10 m, mit Schloss und Drückergarnitur Edelstahl", 1, "Stk", 1120.00),
        ("Zaunfeld passend zum Tor, Höhe 1,20 m, inklusive Steher zum Einbetonieren", 18, "m", 168.00),
        ("Montage, Einbetonieren der Steher, Einstellen des Antriebs", 22, "h", 68.00),
    ], empf=["Familie Christa und Bernhard Koinegg", "Am Kogel 14", "8472 Sankt Veit am Forst"], kundennr="20267",
    zeilen_kopf=["Unser Angebot: A-2024-038 vom 03.04.2024", "Montage: 05.06. bis 07.06.2024"],
    schluss=["Die Elektrozuleitung zum Tor wurde bauseits durch Ihren Elektriker hergestellt und ist nicht Teil dieser Rechnung.",
             "Zahlbar innerhalb von 14 Tagen ohne Abzug. Wir danken für Ihren Auftrag."]), fusszeile=FUSS_AM, autor="Petra Kaltenegger")

dok(AR + "GU-2024-006_Wohlmuth_Carport.pdf", "pdf", rechnung(
    AM, "GU-2024-006", "09.07.2024", [
        ("Preisnachlass wegen Kratzern in der Pulverbeschichtung an zwei Stehern des Carports (Transportschaden, vor Ort ausgebessert)", 1, "pausch.", 350.00),
        ("Rückvergütung nicht benötigter Regenrinnenhalter", 6, "Stk", 9.50),
    ], art="Gutschrift", nummer_wort="Gutschriftnummer", empf=["Herrn Dr. Hannes Wohlmuth", "Rosenhang 7", "8470 Murfeld"], kundennr="20259",
    zeilen_kopf=["zu Rechnung AR-2024-0102 vom 29.05.2024", "Besichtigung durch Hrn. Prettenthaler am 02.07.2024"],
    vortext="Wie bei der Besichtigung besprochen, schreiben wir Ihnen für die optischen Mängel an Ihrem Carport folgenden Betrag gut:",
    schluss=["Da die Rechnung AR-2024-0102 bereits zur Gänze bezahlt ist, überweisen wir den Gutschriftsbetrag in den nächsten Tagen auf Ihr Konto.",
             "Wir bedauern die Unannehmlichkeit und hoffen, dass Sie mit dem Carport nun rundum zufrieden sind."]), fusszeile=FUSS_AM)

# --- Serie 3: Umsatzsteuervoranmeldungen ---------------------------------------------
# (Monat, Umsatz 20 %, Bauleistungen § 19 Abs. 1a, ig. Erwerb, Vorsteuer, EUSt, eingebracht, fällig, Bemerkung)
UVA_DATEN = [
    ("01", "Jänner", 212480.00, 96300.00, 0.0, 38914.62, 0.0, "12.03.2024", "15.03.2024",
     "Abstimmung mit den Konten 3500 und 2500 durchgeführt, keine Differenz."),
    ("02", "Februar", 187350.00, 142800.00, 0.0, 31206.40, 0.0, "11.04.2024", "15.04.2024",
     "Die Anzahlungsrechnung an das Landesklinikum Murfeld ist in Kennzahl 022 enthalten (Vereinnahmung im Februar)."),
    ("03", "März", 264900.00, 171500.00, 12640.00, 61774.15, 0.0, "13.05.2024", "15.05.2024",
     "Überschuss wegen der hohen Vorsteuern aus dem Stahleinkauf und der Verzinkung für den Hallenzubau. Eine Rückzahlung wurde nicht beantragt, das Guthaben bleibt am Abgabenkonto stehen und wird mit den Lohnabgaben verrechnet. Innergemeinschaftlicher Erwerb: Zugstabsysteme von Niedermayr Verbindungstechnik GmbH, München."),
    ("04", "April", 231700.00, 118200.00, 0.0, 36480.90, 4319.64, "12.06.2024", "17.06.2024",
     "Kennzahl 061: Einfuhrumsatzsteuer laut Mitteilung des Zollamts vom 16.04.2024 für die Bandsäge aus dem Vereinigten Königreich (Bemessungsgrundlage 21.598,20 EUR)."),
    ("05", "Mai", 248260.00, 205400.00, 0.0, 41930.75, 0.0, "11.07.2024", "15.07.2024",
     "Vorsteuerkorrektur aus der Gutschrift des Stahlhändlers ist berücksichtigt. Abstimmung mit Konto 2500 durchgeführt."),
    ("06", "Juni", 301840.00, 164750.00, 3980.00, 44615.30, 0.0, "12.08.2024", "16.08.2024",
     "Innergemeinschaftlicher Erwerb: Ersatzteile für die Abkantpresse vom Hersteller in Deutschland. In Kennzahl 022 sind die Sonderumsätze aus dem Schrottverkauf (Halbjahresabrechnung) enthalten."),
]
ZAHLLAST: dict[str, float] = {}
for _m, _name, _u20, _bau, _ige, _vst, _eust, _ein, _faellig, _bem in UVA_DATEN:
    _ust = round(_u20 * 0.2, 2)
    _erw = round(_ige * 0.2, 2)
    _zahl = round(_ust + _erw - _vst - _eust - _erw, 2)
    ZAHLLAST[_m] = _zahl
    _z = ["Finanzamt Österreich · FinanzOnline", "Ausdruck einer elektronisch eingebrachten Erklärung (Formular U 30)", "",
          f"# Umsatzsteuervoranmeldung {_m}/2024", "",
          "Abgabepflichtige: Achleitner Metallbau GmbH, Industriestraße 8, 8472 Sankt Veit am Forst",
          "Steuernummer: 68 412/5550 · UID: ATU91234567 · Voranmeldungszeitraum: " + f"{_name} 2024", "",
          "| Kennzahl | Bezeichnung | Bemessungsgrundlage EUR | Steuer EUR |",
          f"| 000 | Gesamtbetrag der Bemessungsgrundlage für Lieferungen und sonstige Leistungen | {eur(_u20 + _bau)} | |",
          f"| 021 | davon Bauleistungen mit Übergang der Steuerschuld auf den Leistungsempfänger (§ 19 Abs. 1a UStG) | {eur(_bau)} | |",
          f"| 022 | davon zu versteuern mit 20 % Normalsteuersatz | {eur(_u20)} | {eur(_ust)} |",
          f"| 070 | Innergemeinschaftliche Erwerbe | {eur(_ige)} | |",
          f"| 072 | davon zu versteuern mit 20 % | {eur(_ige)} | {eur(_erw)} |",
          f"| 060 | Gesamtbetrag der Vorsteuern (ohne die gesondert anzuführenden) | | - {eur(_vst)} |",
          f"| 061 | Vorsteuern betreffend die entrichtete Einfuhrumsatzsteuer | | - {eur(_eust)} |",
          f"| 065 | Vorsteuern aus dem innergemeinschaftlichen Erwerb | | - {eur(_erw)} |",
          f"| 095 | {'Vorauszahlung (Zahllast)' if _zahl >= 0 else 'Überschuss (Gutschrift)'} | | {eur(_zahl)} |", "",
          (f"Die Zahllast von {eur(_zahl)} EUR ist am {_faellig} fällig und wird vom Konto bei der Volksbank Murfeld überwiesen."
           if _zahl >= 0 else
           f"Für diesen Zeitraum ergibt sich keine Zahllast, sondern ein Überschuss von {eur(-_zahl)} EUR zu unseren Gunsten."),
          "", "!! Bemerkung der Buchhaltung", _bem, "",
          f"Eingebracht am {_ein} über FinanzOnline, Teilnehmerin: Petra Kaltenegger. Übermittlungsbestätigung liegt im Ordner UVA 2024.",
          "Kontrolliert und abgelegt: PK. Kopie an Steuerberatung Mag. Url & Partner mit der Monatsmappe."]
    dok(UVA + f"UVA_2024-{_m}.pdf", "pdf", "\n".join(_z))

# --- Serie 4: Kontoauszüge Volksbank Murfeld -----------------------------------------
_s = lambda m: round(STAHL_BRUTTO[m] * 0.98, 2)  # noqa: E731  Zahlung mit 2 % Skonto
_gs = summe([("", 598, "", 1.72), ("", 6, "", 4.50)])[1]
_verz = summe([("", 9480, "", 0.62), ("", 1310, "", 0.78), ("", 10790, "", 0.04), ("", 6.5, "", 58.0), ("", 1, "", 290.0)])[1]
_kainz = round(summe([("", 480, "", 2.18), ("", 320, "", 1.34), ("", 96, "", 3.95), ("", 30, "", 17.6), ("", 6, "", 21.4)])[1] * 0.97, 2)
_hoedl = summe([("", 17.5, "", 148.0), ("", 2, "", 180.0), ("", 8, "", 52.0), ("", 2, "", 35.0)])[1]
_koinegg = summe([("", 1, "", 3480.0), ("", 1, "", 2150.0), ("", 1, "", 1120.0), ("", 18, "", 168.0), ("", 22, "", 68.0)])[1]
_st = STROM_BRUTTO
MIETE = ("Dauerauftrag Hausverwaltung Kollmann, Miete Lager Bahnhofstraße 31", -3840.00)
HYPO = ("Hypothekarkredit 0815-4400-12 Halle 2, Rate Tilgung und Zinsen", -6240.00)
KONTO_MONATE = [
    ("01", "31.01.2024", [
        ("02.01.", *MIETE),
        ("05.01.", "Eingang Gemeinde Sankt Veit am Forst, AR-2023-0412 Schlussrechnung Steg", 48960.00),
        ("10.01.", "Murfelder Versicherung AG, Jahresprämie Betriebshaftpflicht 2024", -9184.20),
        ("15.01.", "Finanzamt Österreich, Lohnabgaben 12/2023", -24618.40),
        ("15.01.", "Finanzamt Österreich, Umsatzsteuer 11/2023", -9412.75),
        ("15.01.", "Österreichische Gesundheitskasse, Beiträge 12/2023", -51207.36),
        ("15.01.", "SEPA-Firmenlastschrift Energie Murfeld, Strom 12/2023", -4688.12),
        ("18.01.", "Eingang Raiffbau Wohnen GmbH, AR-2023-0398 Anzahlung Sonnleiten", 41200.00),
        ("22.01.", "Schweißtechnik Hirschmugl KG, Gase und Draht Dezember", -2914.56),
        ("24.01.", "Eingang Stadtwerke Murfeld, AR-2023-0405 Rohrbrücke Fernwärme", 96480.00),
        ("29.01.", "Sammelgutschrift Kleinaufträge laut Beilage, 11 Posten", 38214.60),
        ("31.01.", "Löhne und Gehälter 01/2024, Sammelauftrag 46 Posten", -109866.31),
        ("31.01.", *HYPO)]),
    ("02", "29.02.2024", [
        ("01.02.", *MIETE),
        ("13.02.", "Stahlhandel Murtal GmbH, SM-24-00412 abzüglich 2 % Skonto", -_s("01")),
        ("15.02.", "Finanzamt Österreich, Lohnabgaben 01/2024", -21930.18),
        ("15.02.", "Finanzamt Österreich, Umsatzsteuer 12/2023", -12086.40),
        ("15.02.", "Finanzamt Österreich, Körperschaftsteuer Vorauszahlung 1. Vierteljahr", -6250.00),
        ("15.02.", "Österreichische Gesundheitskasse, Beiträge 01/2024", -46318.90),
        ("15.02.", "SEPA-Firmenlastschrift Energie Murfeld, EM-2024-0118833", -_st["EM-2024-0118833"]),
        ("16.02.", "Rückbuchung SEPA-Firmenlastschrift Energie Murfeld, Grund: kein gültiges Mandat hinterlegt", _st["EM-2024-0118833"]),
        ("16.02.", "Spesen Rücklastschrift", -4.80),
        ("20.02.", "Eingang Dr. Hannes Wohlmuth, Anzahlung Carport", 2400.00),
        ("23.02.", "Eingang Landesklinikum Murfeld, AR-2024-0019 Anzahlung Fluchtstiege", 38400.00),
        ("26.02.", "Eingang Hallenbau Pirker GmbH, AR-2024-0008 Stahlbühne", 118800.00),
        ("27.02.", "Sammelgutschrift Kleinaufträge laut Beilage, 9 Posten", 44906.20),
        ("28.02.", "Löhne und Gehälter 02/2024, Sammelauftrag 46 Posten", -108412.77),
        ("29.02.", *HYPO)]),
    ("03", "29.03.2024", [
        ("01.03.", *MIETE),
        ("04.03.", "Eingang Kernstock Logistik GmbH, AR-2024-0027 1. Abschlagsrechnung", 86400.00),
        ("13.03.", "Stahlhandel Murtal GmbH, SM-24-00958 abzüglich 2 % Skonto", -_s("02")),
        ("15.03.", "Finanzamt Österreich, Lohnabgaben 02/2024", -21544.02),
        ("15.03.", "Finanzamt Österreich, Umsatzsteuer 01/2024", -ZAHLLAST["01"]),
        ("15.03.", "Österreichische Gesundheitskasse, Beiträge 02/2024", -45990.12),
        ("15.03.", "SEPA-Firmenlastschrift Energie Murfeld, Strom 01 und 02/2024 samt Spesen",
         -round(_st["EM-2024-0118833"] + _st["EM-2024-0231907"] + 6.50, 2)),
        ("28.03.", "Eingang Raiffbau Wohnen GmbH, AR-2024-0031 1. Teilrechnung", TR_ZAHLUNG["1"]),
        ("28.03.", "Sammelgutschrift Kleinaufträge laut Beilage, 12 Posten", 52377.90),
        ("29.03.", "Löhne und Gehälter 03/2024, Sammelauftrag 47 Posten", -110204.58),
        ("29.03.", *HYPO),
        ("29.03.", "Kontoführungsentgelt und Buchungsposten I. Quartal", -186.40)]),
    ("04", "30.04.2024", [
        ("02.04.", *MIETE),
        ("08.04.", "Eingang Kernstock Logistik GmbH, AR-2024-0061 2. Abschlagsrechnung", 172800.00),
        ("11.04.", "Stahlhandel Murtal GmbH, SM-24-01533 abzüglich 2 % Skonto", -_s("03")),
        ("12.04.", "Verzinkerei Obersteier GmbH, Verzinkung Hallenzubau", -_verz),
        ("15.04.", "Finanzamt Österreich, Lohnabgaben 03/2024", -22106.77),
        ("15.04.", "Finanzamt Österreich, Umsatzsteuer 02/2024", -ZAHLLAST["02"]),
        ("15.04.", "Österreichische Gesundheitskasse, Beiträge 03/2024", -47012.05),
        ("15.04.", "SEPA-Firmenlastschrift Energie Murfeld, EM-2024-0345120", -_st["EM-2024-0345120"]),
        ("17.04.", "Auslandsüberweisung GBP 18.460,00 an Brightforge Tooling Ltd., Sheffield, Kurs 1,1700", -21598.20),
        ("17.04.", "Spesen Auslandszahlungsverkehr", -28.50),
        ("22.04.", "Spedition Trummer GmbH, Einfuhrabgaben und Verzollung", -4502.14),
        ("24.04.", "Eingang Stadtwerke Murfeld, AR-2024-0041 Wartungsstege Kläranlage", 64320.00),
        ("26.04.", "Sammelgutschrift Kleinaufträge laut Beilage, 8 Posten", 31045.10),
        ("29.04.", "Befestigungsprofi Kainz e.U., Rechnung 2024-0719 abzüglich 3 % Skonto", -_kainz),
        ("30.04.", "Löhne und Gehälter 04/2024, Sammelauftrag 47 Posten", -110871.93),
        ("30.04.", *HYPO)]),
    ("05", "31.05.2024", [
        ("02.05.", *MIETE),
        ("10.05.", "Lackwerk Südsteiermark GmbH, LW-24-0733 Teilzahlung", -round(LACK_BRUTTO - 2540.16, 2)),
        ("13.05.", "Stahlhandel Murtal GmbH, SM-24-02104 abzüglich 2 % Skonto", -_s("04")),
        ("15.05.", "Finanzamt Österreich, Abgabenkonto 68 412/5550, Saldo laut Buchungsmitteilung", -13420.61),
        ("15.05.", "Finanzamt Österreich, Körperschaftsteuer Vorauszahlung 2. Vierteljahr", -6250.00),
        ("15.05.", "Österreichische Gesundheitskasse, Beiträge 04/2024", -46775.40),
        ("15.05.", "SEPA-Firmenlastschrift Energie Murfeld, EM-2024-0458266", -_st["EM-2024-0458266"]),
        ("24.05.", "Eingang Raiffbau Wohnen GmbH, AR-2024-0074 2. Teilrechnung", TR_ZAHLUNG["2"]),
        ("27.05.", "Eingang Hallenbau Pirker GmbH, AR-2024-0066 Treppenturm", 82560.00),
        ("29.05.", "Sammelgutschrift Kleinaufträge laut Beilage, 10 Posten", 47118.35),
        ("31.05.", "Kranverleih Hödl GmbH, Rechnung 24-0466", -_hoedl),
        ("31.05.", "Löhne und Gehälter 05/2024, Sammelauftrag 47 Posten", -111038.22),
        ("31.05.", *HYPO)]),
    ("06", "28.06.2024", [
        ("03.06.", *MIETE),
        ("13.06.", "Stahlhandel Murtal GmbH, SM-24-02689 abzüglich Gutschrift Verbandsrohre und 2 % Skonto", -round(_s("05") - _gs, 2)),
        ("14.06.", "Schweißtechnik Hirschmugl KG, Gase und Draht Mai", -5106.48),
        ("17.06.", "Finanzamt Österreich, Lohnabgaben 05/2024", -22340.90),
        ("17.06.", "Finanzamt Österreich, Umsatzsteuer 04/2024", -ZAHLLAST["04"]),
        ("17.06.", "Österreichische Gesundheitskasse, Beiträge 05/2024", -47330.18),
        ("17.06.", "SEPA-Firmenlastschrift Energie Murfeld, Strom 05/2024", -4512.06),
        ("17.06.", "Eingang Tischlerei Ranftl GmbH, 1. Rate laut Vereinbarung vom 28.05.2024", 2000.00),
        ("20.06.", "Eingang Landesklinikum Murfeld, AR-2024-0092 2. Abschlagsrechnung", 57600.00),
        ("24.06.", "Eingang Maschinenbau Gradwohl GmbH, AR-2024-0085 Schweißbaugruppen", 141600.00),
        ("26.06.", "Sammelgutschrift Kleinaufträge laut Beilage, 13 Posten", 58930.75),
        ("27.06.", "Eingang Christa und Bernhard Koinegg, AR-2024-0109", _koinegg),
        ("28.06.", "Löhne und Gehälter 06/2024 samt Urlaubszuschuss, Sammelauftrag 47 Posten", -198455.10),
        ("28.06.", *HYPO),
        ("28.06.", "Kontoführungsentgelt und Buchungsposten II. Quartal", -192.10)]),
]
_saldo = 84312.40
for _m, _bis, _buchungen in KONTO_MONATE:
    _z = list(VB["kopf"]) + [""] + EMPF + ["", f">> Kontoauszug Nr. {int(_m)}/2024", f">> Zeitraum: 01.{_m}.2024 bis {_bis}",
                                           "", f"# Kontoauszug {int(_m)}/2024", "",
                                           "Kommerzkonto · IBAN AT22 9999 7000 0815 4400 · BIC VBMUAT2X999 · Währung EUR",
                                           "Kontoinhaberin: Achleitner Metallbau GmbH · eingeräumter Rahmen: 450.000,00 EUR", "",
                                           f">> Saldo alt per 01.{_m}.2024: {eur(_saldo)} EUR", "",
                                           "| Valuta | Buchungstext | Betrag EUR | Saldo EUR |"]
    _soll = _haben = 0.0
    for _tag, _text, _betrag in _buchungen:
        _saldo = round(_saldo + _betrag, 2)
        if _betrag < 0:
            _soll += -_betrag
        else:
            _haben += _betrag
        _z.append(f"| {_tag} | {_text} | {eur(_betrag)} | {eur(_saldo)} |")
    _z += ["", f">> Summe Belastungen: {eur(_soll)} EUR", f">> Summe Gutschriften: {eur(_haben)} EUR",
           f">> Saldo neu per {_bis}: {eur(_saldo)} EUR", "",
           "Einwendungen gegen diesen Auszug sind innerhalb von zwei Monaten schriftlich zu erheben. Guthaben sind nach Maßgabe der gesetzlichen Einlagensicherung gesichert.",
           "Ihr Betreuer: Mag. Stefan Krenn, Kommerzkundenbetreuung, Durchwahl 131."]
    dok(KTO + f"Kontoauszug_2024_{_m}.pdf", "pdf", "\n".join(_z), fusszeile=VB["fuss"], pt=9.0)

# --- Serie 5: Kassabuch je Monat (XLSX) ------------------------------------------------
KASSA_KOPF = ["Beleg", "Datum", "Text", "Einnahme", "Ausgabe", "Bestand", "Gegenkonto", "USt %"]
KASSA_MONATE = [
    ("03", "März", "Kassabuch_2024-03.xlsx", [
        ("01.03.", "Briefmarken, Postpartner Sankt Veit", -46.00, "7380", 0),
        ("04.03.", "Barverkauf Flachstahl-Abschnitte an Privat", 60.00, "4020", 20),
        ("06.03.", "Jause Montagepartie Sonnleiten, Samstagseinsatz", -38.40, "7690", 10),
        ("08.03.", "Parkgebühr Graz, Termin bei Raiffbau Wohnen", -9.60, "7340", 20),
        ("12.03.", "Trauerkranz zum Begräbnis von Alois Hirzer (Pensionist, früher Schlosser bei uns)", -85.00, "7690", 13),
        ("14.03.", "Abhebung Volksbank für die Kassa", 800.00, "2890", 0),
        ("15.03.", "Kaffee, Milch, Zucker für das Büro", -31.75, "7690", 10),
        ("19.03.", "Reinigungsmittel Werkstatt und Sanitärräume", -22.90, "7200", 20),
        ("21.03.", "Trinkgeld Fahrer Sattelzug Stahlhandel, Abladen bei Regen", -20.00, "7690", 0),
        ("26.03.", "Schlüsseldienst, drei Schlüssel Lager Bahnhofstraße", -27.00, "7200", 20),
        ("28.03.", "Osterhasen für die Belegschaft, 48 Stück", -96.00, "7690", 10)]),
    ("04", "April", "Kassabuch_2024-04.xlsx", [
        ("02.04.", "Barverkauf Winkel-Abschnitte an Privat", 35.00, "4020", 20),
        ("03.04.", "Paketporto, Rücksendung Musterprofil", -14.20, "7380", 0),
        ("05.04.", "Blumenstrauß zum 25-jährigen Dienstjubiläum von Roswitha Temmel", -42.00, "7690", 13),
        ("08.04.", "Druckerpapier, Notkauf Trafik", -12.90, "7600", 20),
        ("09.04.", "Autowäsche Pkw Geschäftsführung", -18.50, "7320", 20),
        ("10.04.", "Batterien für Schichtdickenmessgerät", -11.60, "7200", 20),
        ("11.04.", "Jause Baustellenbesprechung Kernstock", -27.30, "7690", 10),
        ("12.04.", "Barverkauf Lochblech-Rest an Privat", 25.00, "4020", 20),
        ("15.04.", "Abhebung Volksbank für die Kassa", 600.00, "2890", 0),
        ("16.04.", "Parkgebühr Landesklinikum, Aufmaß Fluchtstiege", -6.00, "7340", 20),
        ("18.04.", "Bewirtung Raiffbau Wohnen, Gasthof Zur Alten Schmiede, samt Trinkgeld", -180.00, "7650", 10),
        ("19.04.", "Vignette digital, Ersatzfahrzeug eine Woche", -11.50, "7320", 0),
        ("22.04.", "Milch und Kaffee für das Büro", -19.80, "7690", 10),
        ("23.04.", "Baumarkt Hagebichler, Trennscheiben und Kleinmaterial Baustelle Kernstock", -123.99, "5400", 20),
        ("26.04.", "Geburtstagsjause Werkstatt, Elvir Hodžić 50 Jahre", -64.00, "7690", 10)]),
    ("05", "Mai", "Mappe1.xlsx", [
        ("03.05.", "Spende Freiwillige Feuerwehr Sankt Veit am Forst, Maibaumfest", -100.00, "7780", 0),
        ("06.05.", "Briefmarken, Postpartner Sankt Veit", -46.00, "7380", 0),
        ("08.05.", "Barverkauf Reststücke Edelstahlrohr an Privat", 45.00, "4020", 20),
        ("10.05.", "Jause Kranmontage Kernstock, 14 Personen", -71.40, "7690", 10),
        ("14.05.", "Abhebung Volksbank für die Kassa", 500.00, "2890", 0),
        ("16.05.", "Gutschein Babyausstattung zur Geburt, Familie Zmugg", -50.00, "7690", 0),
        ("21.05.", "Parkgebühr Graz, Termin Glas Lackner", -8.40, "7340", 20),
        ("23.05.", "Gewindeschneider M10, Notkauf Eisenwaren", -23.80, "5400", 20),
        ("27.05.", "Eingeschriebener Brief an Tischlerei Ranftl", -4.90, "7380", 0),
        ("29.05.", "Mineralwasser für die Werkstatt, sechs Kisten", -40.80, "7690", 20)]),
    ("06", "Juni", "Kassabuch_2024-06.xlsx", [
        ("03.06.", "Barverkauf Riffelblech-Abschnitt an Privat", 30.00, "4020", 20),
        ("05.06.", "Apotheke, Verbandsmaterial für die Erste-Hilfe-Kästen", -44.80, "7200", 20),
        ("07.06.", "Trinkgeld Busfahrer Betriebsausflug Weinstraße", -30.00, "7690", 0),
        ("11.06.", "Abhebung Volksbank für die Kassa", 400.00, "2890", 0),
        ("13.06.", "Eis für die Werkstatt, Hitzetag", -36.00, "7690", 10),
        ("18.06.", "Paketporto, Ersatzteil an Brightforge retour", -31.20, "7380", 0),
        ("20.06.", "Kaffee, Milch, Zucker für das Büro", -33.10, "7690", 10),
        ("25.06.", "Parkgebühr Graz, Termin Steuerberatung Außenstelle", -7.20, "7340", 20),
        ("27.06.", "Blumen Krankenbesuch Anton Gschier", -24.00, "7690", 13),
        ("28.06.", "Kassadifferenz laut Kassasturz vom 28.06. (Fehlbetrag)", -2.40, "7790", 0)]),
]
_bestand = 612.35
for _m, _name, _datei, _zeilen in KASSA_MONATE:
    _rows = [[f"Kassabuch {_name} 2024 · Achleitner Metallbau GmbH · Kassa Büro"], [],
             KASSA_KOPF, ["", f"01.{_m}.", "Anfangsbestand", None, None, _bestand, "", ""]]
    for _i, (_tag, _text, _betrag, _kto, _ust) in enumerate(_zeilen, 1):
        _bestand = round(_bestand + _betrag, 2)
        _rows.append([f"K-{_m}/{_i:02d}", _tag, _text, _betrag if _betrag > 0 else None, -_betrag if _betrag < 0 else None,
                      _bestand, _kto, _ust])
    _rows += [[], ["", "", f"Endbestand {_name} 2024", None, None, _bestand, "", ""],
              ["", "", "Kassasturz durchgeführt und Bestand bestätigt: P. Kaltenegger, gegengezeichnet S. Achleitner-Roth"]]
    dok(KASSA + _datei, "xlsx", blaetter=[(f"Kassa {_m}-2024", _rows)], autor="Petra Kaltenegger",
        **({"nn": True} if _datei.startswith("Mappe") else {}))

# --- Listen der Buchhaltung (XLSX) -----------------------------------------------------
dok("Buchhaltung/Offene_Posten/OP_Debitoren_2024-09-30.xlsx", "xlsx", blaetter=[
    ("OP Debitoren", [
        ["Offene Posten Debitoren zum 30.09.2024"],
        [],
        ["Debitor", "Rechnungsnr.", "Rechnungsdatum", "fällig am", "Rechnungsbetrag", "offen", "Tage überfällig", "Mahnstufe", "Anmerkung"],
        ["Raiffbau Wohnen GmbH", "AR-2024-0163", "28.08.2024", "27.09.2024", 105135.60, TR_ZAHLUNG["4"], 3, 0, "5 % Deckungsrücklass abgezogen, Freigabe der Bauaufsicht liegt vor"],
        ["Tischlerei Ranftl GmbH", "AR-2024-0048", "14.03.2024", "28.03.2024", 11859.00, 3859.00, 186, 2, "Ratenplan vom 28.05., vier Raten pünktlich eingegangen"],
        ["Landesklinikum Murfeld", "AR-2024-0149", "12.08.2024", "11.09.2024", 48000.00, 48000.00, 19, 1, "Zahlungslauf des Landes nur am Monatsletzten"],
        ["Weingut Tschermonegg", "AR-2024-0158", "21.08.2024", "04.09.2024", 37800.00, 37800.00, 26, 1, "Anzahlung 30 %, Zahlung nach der Lese zugesagt"],
        ["Hausverwaltung Kollmann", "AR-2024-0139", "31.07.2024", "14.08.2024", 1284.00, 1284.00, 47, 2, "Reparatur Tiefgaragentor Bahnhofstraße, Eigentümer uneinig"],
        ["Familie Zirngast", "AR-2024-0152", "19.08.2024", "02.09.2024", 864.00, 864.00, 28, 1, "Handlauf Außenstiege"],
        ["Schlosserei Maunz KG", "AR-2023-0377", "07.11.2023", "21.11.2023", 2916.00, 2916.00, 314, 3, "Insolvenz im Februar 2024 eröffnet, Forderung angemeldet, Quote offen"],
        ["Gemeinde Sankt Veit am Forst", "AR-2024-0166", "03.09.2024", "03.10.2024", 3492.00, 3492.00, 0, 0, "Brückengeländer nach Verkehrsunfall, zahlt die Versicherung des Lenkers"],
        ["Autohaus Pichlmaier", "AR-2024-0169", "09.09.2024", "09.10.2024", 2400.00, 2400.00, 0, 0, "Planungsanteil Werbepylon"],
        ["Maschinenbau Gradwohl GmbH", "AR-2024-0160", "26.08.2024", "25.09.2024", 68640.00, 68640.00, 5, 0, "zahlt erfahrungsgemäß eine Woche nach Ziel"],
        [],
        ["Summe", "", "", "", 282390.60, round(TR_ZAHLUNG["4"] + 3859.00 + 48000.00 + 37800.00 + 1284.00 + 864.00 + 2916.00 + 3492.00 + 2400.00 + 68640.00, 2), "", "", ""],
        [],
        ["Erstellt: P. Kaltenegger, 01.10.2024. Besprochen mit S. Achleitner-Roth am 02.10.2024."],
    ]),
    ("Altersstruktur", [
        ["Altersstruktur der offenen Posten zum 30.09.2024"],
        [],
        ["Klasse", "Anzahl Posten", "offen EUR", "Anteil %"],
        ["noch nicht fällig", 2, 5892.00, 2.2],
        ["1 bis 30 Tage", 5, round(TR_ZAHLUNG["4"] + 48000.00 + 37800.00 + 864.00 + 68640.00, 2), 94.8],
        ["31 bis 60 Tage", 1, 1284.00, 0.5],
        ["61 bis 90 Tage", 0, 0.00, 0.0],
        ["über 90 Tage", 2, 6775.00, 2.5],
    ]),
], autor="Petra Kaltenegger")

dok("Buchhaltung/Offene_Posten/Tabelle1.xlsx", "xlsx", blaetter=[
    ("Tabelle1", [
        ["Offene Posten Kreditoren zum 30.09.2024 (offene Lieferantenrechnungen)"],
        [],
        ["Kreditor", "Belegnr.", "Belegdatum", "fällig am", "Betrag brutto", "Skonto bis", "Skonto %", "Zahllauf", "Anmerkung"],
        ["Stahlhandel Murtal GmbH", "SM-24-05102", "30.09.2024", "30.10.2024", 18744.48, "14.10.2024", 2, "10.10.", "Sammelrechnung September, Pavillon und Lager"],
        ["Verzinkerei Obersteier GmbH", "VO-2024-3391", "18.09.2024", "09.10.2024", 4218.72, "", 0, "08.10.", "Fluchtstiege Trakt C, Los 3"],
        ["Glas Lackner GmbH", "SR-24-0388", "24.09.2024", "24.10.2024", 42940.80, "", 0, "22.10.", "Schlussrechnung Pavillon nach Abzug der Anzahlung"],
        ["Lackwerk Südsteiermark GmbH", "LW-24-0733", "08.04.2024", "08.05.2024", 2540.16, "", 0, "gesperrt", "strittig wegen Farbton, Gutschrift angefordert am 11.06."],
        ["Lackwerk Südsteiermark GmbH", "LW-24-1620", "12.09.2024", "12.10.2024", 3912.00, "", 0, "10.10.", "Pulver RAL 9007 Pavillon"],
        ["Schweißtechnik Hirschmugl KG", "R2409102", "30.09.2024", "14.10.2024", 4688.16, "", 0, "10.10.", "Gase und Draht September"],
        ["Kranverleih Hödl GmbH", "24-0902", "20.09.2024", "04.10.2024", 2246.40, "", 0, "03.10.", "Autokran Pavillon, ein Einsatztag"],
        ["Befestigungsprofi Kainz e.U.", "2024-1655", "26.09.2024", "26.10.2024", 1387.92, "06.10.2024", 3, "03.10.", "Glashalter und Ankerschienen"],
        ["Energie Murfeld GmbH", "EM-2024-1022871", "04.10.2024", "15.10.2024", 4391.55, "", 0, "Lastschrift", "Strom September, wird eingezogen"],
        ["Murfelder Versicherung AG", "V-24-77120", "16.09.2024", "01.10.2024", 3104.00, "", 0, "01.10.", "Kfz-Flotte, Prämie IV. Quartal"],
        ["Spedition Trummer GmbH", "T-240917", "17.09.2024", "01.10.2024", 612.00, "", 0, "01.10.", "Sondertransport Pavillonrahmen"],
        [],
        ["Summe", "", "", "", 88786.19, "", "", "", ""],
        [],
        ["Zahlläufe: Dienstag und Donnerstag. Skontofristen haben Vorrang. Gesperrte Posten nur nach Rücksprache mit dem Einkauf (J. Feldhofer)."],
    ]),
], autor="Petra Kaltenegger", nn=True)

dok("Buchhaltung/Abschluss/Anlagenverzeichnis_2024_vorlaeufig.xlsx", "xlsx", blaetter=[
    ("Anlagen", [
        ["Anlagenverzeichnis 2024 (vorläufig, Stand 30.09.2024)"],
        [],
        ["Inv.-Nr.", "Bezeichnung", "Standort", "Anschaffung", "Anschaffungskosten", "Nutzungsdauer Jahre", "Abschreibung 2024", "Restbuchwert 31.12.2024", "Anmerkung"],
        ["0210", "Laserschneidanlage 4 kW mit Wechseltisch", "Halle 1", "03/2019", 486000.00, 8, 60750.00, 121500.00, "Nutzungsdauer laut Außenprüfung"],
        ["0188", "Abkantpresse 220 t, 3 m", "Halle 1", "06/2017", 164000.00, 10, 16400.00, 41000.00, ""],
        ["0231", "Pulverkabine mit Rückgewinnung und Förderkette", "Bahnhofstraße 31", "02/2021", 138000.00, 10, 13800.00, 82800.00, ""],
        ["0232", "Einbrennofen gasbeheizt, Nutzlänge 7 m", "Bahnhofstraße 31", "02/2021", 96500.00, 10, 9650.00, 57900.00, ""],
        ["0144", "Brückenkran 5 t, Spannweite 18 m", "Halle 2", "09/2012", 58400.00, 15, 3893.33, 11031.15, ""],
        ["0262", "Bandsäge BF-460 HA mit Rollenbahn", "Halle 1", "04/2024", 22415.00, 8, 2801.88, 19613.12, "Kaufpreis umgerechnet zuzüglich Verzollung und Aufstellung"],
        ["0263", "Photovoltaikanlage 99 kWp, Dach Halle 2", "Halle 2", "08/2024", 94600.00, 20, 2365.00, 92235.00, "Halbjahresabschreibung"],
        ["0219", "Lkw 18 t mit Ladekran", "Fuhrpark", "05/2020", 148000.00, 8, 18500.00, 61666.67, ""],
        ["0247", "Pritschenwagen 3,5 t, Doppelkabine", "Fuhrpark", "03/2022", 41800.00, 6, 6966.67, 22061.11, ""],
        ["0251", "Elektrostapler 2,5 t", "Halle 2", "10/2022", 33900.00, 8, 4237.50, 24718.75, ""],
        ["0226", "Schweißstromquellen MAG, 6 Stück", "Halle 1", "11/2020", 27600.00, 7, 3942.86, 11500.00, ""],
        ["0255", "Server und Speichersystem", "Büro", "01/2023", 14200.00, 4, 3550.00, 7100.00, ""],
        ["0258", "CAD- und Abwicklungssoftware Stahlbau, Lizenz", "Büro", "07/2023", 24600.00, 5, 4920.00, 17220.00, ""],
        [],
        ["Geringwertige Wirtschaftsgüter bis 1.000 EUR werden im Zugangsjahr voll abgesetzt und hier nicht geführt."],
    ]),
], autor="Petra Kaltenegger")

dok("Buchhaltung/Abschluss/Saldenliste_Erfolgskonten_2024-09.xlsx", "xlsx", blaetter=[
    ("Erfolgskonten", [
        ["Saldenliste Erfolgskonten, Jänner bis September 2024, mit Vorjahresvergleich"],
        [],
        ["Konto", "Bezeichnung", "September 2024", "kumuliert 2024", "kumuliert 2023", "Abweichung %"],
        ["4000", "Erlöse Stahlbau und Hallenbau", 284600.00, 2618400.00, 2294800.00, 14.1],
        ["4010", "Erlöse Geländer, Stiegen, Balkone", 196300.00, 1742900.00, 1803500.00, -3.4],
        ["4015", "Erlöse Fassaden", 88200.00, 412700.00, 506100.00, -18.5],
        ["4020", "Erlöse Schlosserei und Barverkauf", 61400.00, 548300.00, 521900.00, 5.1],
        ["4030", "Erlöse Lohnbeschichtung", 9800.00, 71200.00, 64400.00, 10.6],
        ["4400", "Erlösschmälerungen, Skonti", -3900.00, -31800.00, -28600.00, 11.2],
        ["5000", "Stahl und Halbzeug", 171200.00, 1598700.00, 1502300.00, 6.4],
        ["5100", "Fremdleistung Verzinkung", 21600.00, 218400.00, 190900.00, 14.4],
        ["5200", "Glas und Fassadenelemente", 36800.00, 142600.00, 171800.00, -17.0],
        ["5300", "Pulver, Lacke, Vorbehandlung", 8100.00, 78900.00, 74200.00, 6.3],
        ["5400", "Verbindungsmittel, Kleinmaterial, Werkzeug", 12400.00, 108300.00, 99700.00, 8.6],
        ["5500", "Gase und Schweißzusätze", 5200.00, 47800.00, 46100.00, 3.7],
        ["5800", "Fremdleistungen Montage und Kran", 18900.00, 164200.00, 121500.00, 35.1],
        ["6000", "Löhne", 118700.00, 1126400.00, 1061200.00, 6.1],
        ["6200", "Gehälter", 61300.00, 571800.00, 540600.00, 5.8],
        ["6500", "Lohnnebenkosten", 54100.00, 512900.00, 484300.00, 5.9],
        ["7010", "Abschreibungen", 24900.00, 221400.00, 223800.00, -1.1],
        ["7200", "Instandhaltung, Reinigung", 6400.00, 61700.00, 55900.00, 10.4],
        ["7250", "Strom und Gas", 9300.00, 96800.00, 118400.00, -18.2],
        ["7320", "Fuhrpark", 11200.00, 98600.00, 93100.00, 5.9],
        ["7400", "Miete Lager Bahnhofstraße", 3840.00, 34560.00, 33120.00, 4.3],
        ["7700", "Versicherungen", 4100.00, 37900.00, 35200.00, 7.7],
        ["7750", "Rechts- und Beratungsaufwand", 2600.00, 31400.00, 22800.00, 37.7],
        ["8280", "Zinsaufwand", 5300.00, 49100.00, 45700.00, 7.4],
    ]),
], autor="Petra Kaltenegger")

_liq = [  # (Woche, Einzahlungen Debitoren, sonstige Einzahlungen, Kreditoren, Personal, Abgaben, Tilgung und Zinsen, Anmerkung)
    ("KW 36", 126400.00, 0.0, -84200.00, 0.0, 0.0, 0.0, ""),
    ("KW 37", 88100.00, 0.0, -61900.00, 0.0, -116800.00, 0.0, "Finanzamt und Gesundheitskasse am 16.09."),
    ("KW 38", 142700.00, 1800.00, -47300.00, 0.0, 0.0, 0.0, "Schrotterlös III. Quartal"),
    ("KW 39", 101300.00, 0.0, -52600.00, -112400.00, 0.0, -6240.00, "Löhne und Gehälter September"),
    ("KW 40", 129880.00, 0.0, -38900.00, 0.0, 0.0, -11875.00, "Teilrechnung 4 Sonnleiten erwartet; Rate Investitionskredit"),
    ("KW 41", 78000.00, 0.0, -66400.00, 0.0, 0.0, 0.0, "Landesklinikum zahlt verspätet"),
    ("KW 42", 67800.00, 0.0, -29700.00, 0.0, -121300.00, 0.0, "Weingut nach der Lese; Abgaben am 15.10."),
    ("KW 43", 98640.00, 0.0, -78500.00, 0.0, 0.0, 0.0, "Schlussrechnung Glas Lackner"),
    ("KW 44", 175980.00, 0.0, -41200.00, -113900.00, 0.0, -6240.00, "Rest Schlussrechnung Kernstock; Löhne Oktober"),
    ("KW 45", 82400.00, 0.0, -58300.00, 0.0, 0.0, 0.0, ""),
    ("KW 46", 74900.00, 0.0, -49800.00, 0.0, -124600.00, -6250.00, "Abgaben und Körperschaftsteuer am 15.11."),
    ("KW 47", 91200.00, 0.0, -57100.00, 0.0, 0.0, 0.0, ""),
    ("KW 48", 113500.00, 0.0, -44600.00, -231800.00, 0.0, -6240.00, "Löhne November samt Weihnachtsremuneration"),
]
_rows = [["Liquiditätsvorschau KW 36 bis KW 48/2024 · Stand 02.09.2024 · Kommerzkonto Volksbank, Rahmen 450.000"], [],
         ["Woche", "Anfangsbestand", "Einzahlungen Debitoren", "sonstige Einzahlungen", "Kreditoren", "Personal", "Abgaben",
          "Tilgung und Zinsen", "Endbestand", "freier Rahmen", "Anmerkung"]]
_b = 61480.00
for _w, _e1, _e2, _k, _p, _a, _t, _anm in _liq:
    _end = round(_b + _e1 + _e2 + _k + _p + _a + _t, 2)
    _rows.append([_w, _b, _e1, _e2, _k, _p, _a, _t, _end, round(450000.00 + min(_end, 0.0), 2), _anm])
    _b = _end
_rows += [[], ["Ergebnis: Bis KW 47 bleibt der Bestand im Haben, in KW 46 ist er nach den Abgaben fast aufgebraucht. Ende KW 48 dreht er mit der Weihnachtsremuneration ins Soll (rund 134.000). Der Rahmen reicht in jeder Woche aus."],
          ["Annahmen: Debitoren laut OP-Liste mit üblichem Zahlungsverhalten, Kreditoren laut Zahlläufen, keine neuen Anzahlungen eingerechnet."],
          ["Offen: Auszahlung der Förderung für die Photovoltaikanlage (rund 19.000) ist nicht enthalten, Termin unbekannt."]]
dok("Bank/Mappe2.xlsx", "xlsx", blaetter=[("Vorschau", _rows)], autor="Sabine Achleitner-Roth", nn=True)

# --- Steuer: Jahresabschluss 2023 (lang) ------------------------------------------------
dok("Steuer/Jahresabschluss/Jahresabschluss_2023_Achleitner_Metallbau.pdf", "pdf", """
>> Steuerberatung Mag. Url & Partner
>> Hauptplatz 5, 8470 Murfeld

# Jahresabschluss zum 31. Dezember 2023

!! Achleitner Metallbau GmbH, Industriestraße 8, 8472 Sankt Veit am Forst
Firmenbuchnummer FN 912345 k, Landesgericht Murfeld · Geschäftsjahr 1. Jänner bis 31. Dezember 2023
Aufgestellt nach den Vorschriften des Unternehmensgesetzbuches für mittelgroße Gesellschaften mit beschränkter Haftung.

## Bilanz zum 31. Dezember 2023: Aktiva

| Posten | 31.12.2023 EUR | 31.12.2022 EUR |
| A. Anlagevermögen | | |
| I. Immaterielle Vermögensgegenstände (Software, Lizenzen) | 18.420,00 | 4.100,00 |
| II. Sachanlagen | | |
| 1. Grundstücke und Bauten | 1.284.600,00 | 1.331.900,00 |
| 2. Technische Anlagen und Maschinen | 742.380,00 | 861.200,00 |
| 3. Betriebs- und Geschäftsausstattung, Fuhrpark | 213.900,00 | 238.700,00 |
| 4. Anlagen in Bau | 46.200,00 | 0,00 |
| III. Finanzanlagen (Wertpapiere des Anlagevermögens) | 62.000,00 | 62.000,00 |
| Summe Anlagevermögen | 2.367.500,00 | 2.497.900,00 |
| B. Umlaufvermögen | | |
| I. Vorräte | | |
| 1. Roh-, Hilfs- und Betriebsstoffe | 318.740,00 | 296.300,00 |
| 2. Noch nicht abrechenbare Leistungen | 402.160,00 | 315.760,00 |
| II. Forderungen und sonstige Vermögensgegenstände | | |
| 1. Forderungen aus Lieferungen und Leistungen | 884.300,00 | 792.450,00 |
| 2. Sonstige Forderungen und Vermögensgegenstände | 57.650,00 | 48.900,00 |
| III. Kassenbestand, Guthaben bei Kreditinstituten | 196.840,00 | 141.270,00 |
| Summe Umlaufvermögen | 1.859.690,00 | 1.594.680,00 |
| C. Rechnungsabgrenzungsposten | 21.310,00 | 19.420,00 |
| Summe Aktiva | 4.248.500,00 | 4.112.000,00 |
===
## Bilanz zum 31. Dezember 2023: Passiva

| Posten | 31.12.2023 EUR | 31.12.2022 EUR |
| A. Eigenkapital | | |
| I. Eingefordertes und einbezahltes Stammkapital | 100.000,00 | 100.000,00 |
| II. Gewinnrücklagen (freie Rücklagen) | 620.000,00 | 560.000,00 |
| III. Bilanzgewinn | 452.300,00 | 381.800,00 |
| davon Gewinnvortrag | 301.800,00 | 303.400,00 |
| Summe Eigenkapital | 1.172.300,00 | 1.041.800,00 |
| B. Rückstellungen | | |
| 1. Rückstellungen für Abfertigungen | 186.400,00 | 179.900,00 |
| 2. Steuerrückstellungen | 14.200,00 | 9.800,00 |
| 3. Sonstige Rückstellungen | 232.600,00 | 207.300,00 |
| Summe Rückstellungen | 433.200,00 | 397.000,00 |
| C. Verbindlichkeiten | | |
| 1. Verbindlichkeiten gegenüber Kreditinstituten | 1.386.500,00 | 1.498.200,00 |
| 2. Erhaltene Anzahlungen auf Bestellungen | 348.000,00 | 301.500,00 |
| 3. Verbindlichkeiten aus Lieferungen und Leistungen | 512.700,00 | 487.900,00 |
| 4. Sonstige Verbindlichkeiten | 381.600,00 | 372.400,00 |
| davon aus Steuern | 96.300,00 | 91.700,00 |
| davon im Rahmen der sozialen Sicherheit | 88.400,00 | 84.100,00 |
| Summe Verbindlichkeiten | 2.628.800,00 | 2.660.000,00 |
| D. Rechnungsabgrenzungsposten | 14.200,00 | 13.200,00 |
| Summe Passiva | 4.248.500,00 | 4.112.000,00 |

Die Eigenkapitalquote nach § 23 URG beträgt 27,6 % (Vorjahr 25,3 %), die fiktive Schuldentilgungsdauer nach § 24 URG 4,7 Jahre (Vorjahr 5,6 Jahre). Ein Reorganisationsbedarf im Sinne des Unternehmensreorganisationsgesetzes ist nicht zu vermuten.
===
## Gewinn- und Verlustrechnung für das Geschäftsjahr 2023

| Posten | 2023 EUR | 2022 EUR |
| 1. Umsatzerlöse | 7.412.600,00 | 6.884.300,00 |
| 2. Veränderung des Bestands an noch nicht abrechenbaren Leistungen | 86.400,00 | - 41.200,00 |
| 3. Sonstige betriebliche Erträge | 48.200,00 | 36.900,00 |
| Betriebsleistung | 7.547.200,00 | 6.880.000,00 |
| 4. Aufwendungen für Material und bezogene Leistungen | - 3.684.900,00 | - 3.402.700,00 |
| 5. Personalaufwand | - 2.716.300,00 | - 2.561.400,00 |
| davon Löhne | - 1.412.800,00 | - 1.338.100,00 |
| davon Gehälter | - 718.900,00 | - 672.600,00 |
| davon Aufwendungen für Abfertigungen und Leistungen an Vorsorgekassen | - 46.700,00 | - 44.300,00 |
| davon gesetzlicher Sozialaufwand und Abgaben | - 537.900,00 | - 506.400,00 |
| 6. Abschreibungen auf immaterielle Gegenstände und Sachanlagen | - 298.400,00 | - 301.100,00 |
| 7. Sonstige betriebliche Aufwendungen | - 512.700,00 | - 471.900,00 |
| 8. Betriebsergebnis | 334.900,00 | 142.900,00 |
| 9. Sonstige Zinsen und ähnliche Erträge | 2.100,00 | 300,00 |
| 10. Zinsen und ähnliche Aufwendungen | - 61.800,00 | - 38.900,00 |
| 11. Finanzergebnis | - 59.700,00 | - 38.600,00 |
| 12. Ergebnis vor Steuern | 275.200,00 | 104.300,00 |
| 13. Steuern vom Einkommen und vom Ertrag | - 64.700,00 | - 25.900,00 |
| 14. Jahresüberschuss | 210.500,00 | 78.400,00 |
| 15. Zuweisung zu Gewinnrücklagen | - 60.000,00 | 0,00 |
| 16. Gewinnvortrag aus dem Vorjahr | 301.800,00 | 303.400,00 |
| 17. Bilanzgewinn | 452.300,00 | 381.800,00 |

Vom Bilanzgewinn des Vorjahres von 381.800,00 EUR wurden laut Gesellschafterbeschluss vom 14.06.2023 an den Alleingesellschafter 80.000,00 EUR ausgeschüttet, der Rest wurde vorgetragen.
===
## Anhang: Bilanzierungs- und Bewertungsmethoden

Der Jahresabschluss wurde unter Beachtung der Grundsätze ordnungsmäßiger Buchführung und der Generalnorm aufgestellt, ein getreues Bild der Vermögens-, Finanz- und Ertragslage zu vermitteln. Die Gesellschaft ist eine mittelgroße Kapitalgesellschaft im Sinne des § 221 UGB. Von den größenabhängigen Erleichterungen wurde Gebrauch gemacht. Die Gewinn- und Verlustrechnung folgt dem Gesamtkostenverfahren. Die bisher angewandten Methoden wurden beibehalten.

Erworbene immaterielle Vermögensgegenstände und Sachanlagen sind zu Anschaffungs- oder Herstellungskosten angesetzt, vermindert um planmäßige lineare Abschreibungen. Zugrunde gelegt werden folgende Nutzungsdauern: Software 4 bis 5 Jahre, Betriebsgebäude 33 bis 40 Jahre, Maschinen und technische Anlagen 7 bis 15 Jahre, Fahrzeuge 6 bis 8 Jahre, Betriebs- und Geschäftsausstattung 4 bis 10 Jahre. Für Zugänge in der zweiten Jahreshälfte wird die halbe Jahresabschreibung verrechnet. Geringwertige Vermögensgegenstände bis 1.000,00 EUR werden im Zugangsjahr voll abgeschrieben und als Abgang behandelt.

Wertpapiere des Anlagevermögens sind zu Anschaffungskosten oder zum niedrigeren Kurs am Abschlussstichtag bewertet. Sie dienen der Deckung der Abfertigungsrückstellung.

Roh-, Hilfs- und Betriebsstoffe sind nach dem gleitenden Durchschnittspreisverfahren zu Anschaffungskosten oder zum niedrigeren Tagespreis bewertet. Für Lagerhüter und Restlängen ohne absehbare Verwendung wurde ein Abschlag von 40 % angesetzt. Der Bestand wurde durch körperliche Aufnahme am 29. und 30. Dezember 2023 ermittelt.

Noch nicht abrechenbare Leistungen sind zu Herstellungskosten bewertet. Diese umfassen Materialeinzelkosten, Fertigungslöhne sowie angemessene Teile der Material- und Fertigungsgemeinkosten. Verwaltungs- und Vertriebskosten sowie Fremdkapitalzinsen wurden nicht aktiviert. Erkennbare Verluste aus schwebenden Aufträgen werden durch Abwertung oder durch Rückstellung berücksichtigt. Zum Stichtag war das bei keinem Auftrag erforderlich.

Forderungen sind zum Nennwert angesetzt. Erkennbare Einzelrisiken wurden durch Einzelwertberichtigungen berücksichtigt (Stand 31.12.2023: 9.400,00 EUR), für das allgemeine Ausfallsrisiko besteht eine pauschale Wertberichtigung von 0,5 % der nicht einzeln berichtigten Nettoforderungen.

Rückstellungen sind mit dem Erfüllungsbetrag angesetzt, der nach vernünftiger unternehmerischer Beurteilung notwendig ist. Die Rückstellungen für Abfertigungen wurden nach versicherungsmathematischen Grundsätzen mit einem Rechnungszinssatz von 3,4 % und einer Bezugssteigerung von 3,0 % ermittelt. Sie betreffen elf Dienstnehmer im alten Abfertigungssystem. Verbindlichkeiten sind mit dem Erfüllungsbetrag angesetzt. Fremdwährungsposten bestanden zum Stichtag nicht.
===
## Anhang: Erläuterungen zur Bilanz

!! Anlagevermögen
Die Entwicklung der einzelnen Posten ist im Anlagenspiegel auf der letzten Seite dargestellt. Die Zugänge bei den immateriellen Vermögensgegenständen betreffen die neue Software für Konstruktion und Auftragsabwicklung. Unter den Anlagen in Bau sind Planungsleistungen und Anzahlungen für die Photovoltaikanlage auf dem Dach der Halle 2 ausgewiesen, die 2024 in Betrieb geht. Der Grundwert der Liegenschaften beträgt unverändert 284.000,00 EUR.

!! Forderungen und sonstige Vermögensgegenstände
Sämtliche Forderungen haben eine Restlaufzeit von weniger als einem Jahr. In den Forderungen aus Lieferungen und Leistungen sind Deckungs- und Haftrücklässe von 71.300,00 EUR enthalten, die erst nach Ablauf der jeweiligen Fristen fällig werden. Die sonstigen Forderungen enthalten Guthaben gegenüber dem Finanzamt von 22.800,00 EUR sowie eine zugesagte, noch nicht ausbezahlte Lehrlingsförderung von 6.400,00 EUR.

!! Sonstige Rückstellungen

| Zusammensetzung | 31.12.2023 EUR | 31.12.2022 EUR |
| Nicht konsumierte Urlaube und Zeitguthaben | 61.300,00 | 57.800,00 |
| Gewährleistungen | 84.000,00 | 71.500,00 |
| Jubiläumsgelder | 28.900,00 | 27.200,00 |
| Beratungs- und Abschlusskosten | 12.400,00 | 11.800,00 |
| Ausstehende Eingangsrechnungen | 46.000,00 | 39.000,00 |
| Summe | 232.600,00 | 207.300,00 |

Die Rückstellung für Gewährleistungen wurde wie in den Vorjahren mit 0,5 % der gewährleistungsbehafteten Umsatzerlöse der letzten beiden Geschäftsjahre gebildet, das sind gerundet 72.000,00 EUR. Hinzu kommt eine Einzelvorsorge von 12.000,00 EUR für die Sanierung von Korrosionsstellen an den Handlaufstößen des Fußgängerstegs über den Forstbach, die bei der Jahresbegehung im November 2023 festgestellt wurden. Die Arbeiten werden im Frühjahr 2024 auf eigene Rechnung ausgeführt.

!! Verbindlichkeiten
Von den Verbindlichkeiten gegenüber Kreditinstituten haben 248.600,00 EUR eine Restlaufzeit bis zu einem Jahr, 702.400,00 EUR eine Restlaufzeit zwischen einem und fünf Jahren und 435.500,00 EUR eine Restlaufzeit von mehr als fünf Jahren. Sie sind durch eine Höchstbetragshypothek auf der Betriebsliegenschaft sowie durch die Abtretung von Forderungen besichert. Alle übrigen Verbindlichkeiten sind innerhalb eines Jahres fällig.

!! Haftungsverhältnisse und sonstige finanzielle Verpflichtungen
Zum Stichtag bestehen von Kreditinstituten zugunsten von Auftraggebern ausgestellte Erfüllungs- und Haftrücklassgarantien über insgesamt 138.200,00 EUR. Aus Miet- und Leasingverträgen bestehen Verpflichtungen von 71.800,00 EUR für das Folgejahr und von 289.000,00 EUR für die folgenden fünf Jahre.
===
## Anhang: Sonstige Angaben

Im Jahresdurchschnitt 2023 waren 47 Arbeitnehmer beschäftigt, davon 31 Arbeiter, 14 Angestellte und 2 Lehrlinge (Vorjahr 45). Geschäftsführer war im gesamten Geschäftsjahr Herr Gerhard Achleitner. Die Angabe der Bezüge der Geschäftsführung unterbleibt nach § 242 Abs. 4 UGB. Ein Aufsichtsrat ist nicht eingerichtet.

Nach dem Abschlussstichtag sind keine Ereignisse eingetreten, die für die Beurteilung der Vermögens-, Finanz- und Ertragslage von wesentlicher Bedeutung sind. Die Geschäftsführung schlägt vor, aus dem Bilanzgewinn von 452.300,00 EUR einen Betrag von 90.000,00 EUR auszuschütten und den Rest auf neue Rechnung vorzutragen.

## Anlagenspiegel 2023

| Posten | Anschaffungskosten 01.01. | Zugänge | Abgänge | Anschaffungskosten 31.12. | kumulierte Abschreibungen | Buchwert 31.12.2023 | Abschreibung 2023 |
| Software, Lizenzen | 41.300,00 | 24.600,00 | 0,00 | 65.900,00 | 47.480,00 | 18.420,00 | 10.280,00 |
| Grundstücke und Bauten | 2.218.400,00 | 0,00 | 0,00 | 2.218.400,00 | 933.800,00 | 1.284.600,00 | 47.300,00 |
| Technische Anlagen und Maschinen | 2.064.900,00 | 37.800,00 | 21.400,00 | 2.081.300,00 | 1.338.920,00 | 742.380,00 | 156.620,00 |
| Betriebs- und Geschäftsausstattung, Fuhrpark | 812.600,00 | 59.400,00 | 48.200,00 | 823.800,00 | 609.900,00 | 213.900,00 | 84.200,00 |
| Anlagen in Bau | 0,00 | 46.200,00 | 0,00 | 46.200,00 | 0,00 | 46.200,00 | 0,00 |
| Wertpapiere des Anlagevermögens | 62.000,00 | 0,00 | 0,00 | 62.000,00 | 0,00 | 62.000,00 | 0,00 |
| Summe | 5.199.200,00 | 168.000,00 | 69.600,00 | 5.297.600,00 | 2.930.100,00 | 2.367.500,00 | 298.400,00 |

Sankt Veit am Forst, am 22. Mai 2024

Gerhard Achleitner, Geschäftsführer

Erstellt auf Grundlage der uns vorgelegten Bücher und Aufzeichnungen sowie der erteilten Auskünfte. Eine Abschlussprüfung im Sinne der §§ 268 ff. UGB haben wir nicht durchgeführt.
Murfeld, am 22. Mai 2024 · Mag. Friedrich Url, Steuerberater
""", fusszeile="Achleitner Metallbau GmbH · Jahresabschluss zum 31.12.2023 · erstellt von Mag. Url & Partner", pt=9.5)

# --- Steuer: Außenprüfung 2019 bis 2021 (langer Scan) ------------------------------------
dok("Steuer/Aussenpruefung_2019-2021/scan_0412.pdf", "scan", """
>> Finanzamt Österreich
>> Dienststelle Murfeld, Amtsplatz 2, 8470 Murfeld
>> Auftragsbuch-Nr. 123055/23

# Niederschrift über die Schlussbesprechung

gemäß § 149 Abs. 1 Bundesabgabenordnung anlässlich der Außenprüfung bei

!! Achleitner Metallbau GmbH, Industriestraße 8, 8472 Sankt Veit am Forst
Steuernummer 68 412/5550 · geprüfte Abgaben: Umsatzsteuer, Körperschaftsteuer, Kapitalertragsteuer · Zeitraum 2019 bis 2021

Prüfungsbeginn: 09.10.2023 · Schlussbesprechung: 23.01.2024, 9:00 bis 11:40 Uhr, in den Räumen der steuerlichen Vertretung

Anwesend für die Abgabepflichtige: Gerhard Achleitner (Geschäftsführer), Mag. Sabine Achleitner-Roth (Prokuristin), Petra Kaltenegger (Buchhaltung), Mag. Friedrich Url (steuerlicher Vertreter).
Anwesend für die Abgabenbehörde: ADir. Helga Maierhofer (Prüferin), HR Mag. Norbert Stangl (Teamleiter).

## Tz. 1 Allgemeines
Die Gesellschaft betreibt einen Stahl- und Metallbaubetrieb mit rund 45 Dienstnehmern. Der Gewinn wird nach § 5 EStG durch doppelte Buchführung ermittelt, die Bücher werden im Haus geführt, die Abschlüsse erstellt die steuerliche Vertretung. Die Umsatzsteuer wird nach vereinbarten Entgelten berechnet. Alle angeforderten Unterlagen und Datenträger wurden vollständig und fristgerecht übergeben.

## Tz. 2 Ordnungsmäßigkeit der Bücher
Die Bücher und Aufzeichnungen sind formell ordnungsgemäß. Die Belege sind fortlaufend nummeriert und den Buchungen eindeutig zugeordnet. Die Kassa wird täglich geführt, Kassenfehlbeträge wurden nicht festgestellt. Die sachlichen Feststellungen der folgenden Textziffern berühren die Ordnungsmäßigkeit nicht. Eine Schätzung nach § 184 BAO war nicht erforderlich.
===
## Tz. 3 Privatnutzung des Personenkraftwagens der Geschäftsführung
Dem Geschäftsführer steht ein firmeneigener Pkw auch für private Fahrten zur Verfügung. In der Lohnverrechnung wurde in allen drei Jahren der halbe Sachbezug angesetzt. Voraussetzung dafür ist der Nachweis, dass im Jahresdurchschnitt nicht mehr als 500 Kilometer je Monat privat gefahren werden. Das vorgelegte Fahrtenbuch weist für 2020 und 2021 Lücken von mehreren Wochen auf. Die Kilometerstände laut Werkstattrechnungen stimmen mit den Eintragungen nicht überein (Abweichung 2021: rund 4.200 Kilometer).

Der Nachweis ist für 2020 und 2021 nicht erbracht, es ist der volle Sachbezug anzusetzen. Die Feststellung betrifft die Lohnabgaben und wird der dafür zuständigen Prüfstelle mitgeteilt. Auf Körperschaft- und Umsatzsteuer hat sie keine Auswirkung. Für 2019 ist das Fahrtenbuch vollständig, es bleibt beim halben Sachbezug.

## Tz. 4 Vorsteuerabzug aus mangelhafter Rechnung
Im Oktober 2020 wurde aus der Rechnung eines Montageunternehmens über 9.200,00 EUR netto Vorsteuer von 1.840,00 EUR abgezogen. Auf der Rechnung fehlen die Umsatzsteuer-Identifikationsnummer des Ausstellers und der Leistungszeitraum. Der Abzug war daher im Jahr 2020 nicht zulässig.

Die Abgabepflichtige hat während der Prüfung eine berichtigte Rechnung mit Datum 14.11.2023 beigebracht. Die Vorsteuer steht im Voranmeldungszeitraum November 2023 zu. Für 2020 ergibt sich eine Kürzung der Vorsteuer um 1.840,00 EUR.
===
## Tz. 5 Bewirtungsspesen
Auf dem Konto 7650 wurden Aufwendungen für die Bewirtung von Geschäftsfreunden verbucht und in allen drei Jahren zur Gänze als Betriebsausgabe abgesetzt: 2019 6.825,00 EUR, 2020 2.372,00 EUR, 2021 5.908,60 EUR.

Nach § 20 Abs. 1 Z 3 EStG in Verbindung mit § 12 Abs. 1 Z 3 KStG sind Bewirtungsspesen nur dann und nur zur Hälfte abzugsfähig, wenn die Bewirtung der Werbung dient und die betriebliche Veranlassung weitaus überwiegt. Die Belege tragen überwiegend einen Vermerk über Anlass und Teilnehmer, bei etwa einem Fünftel fehlen diese Angaben. Nach Erörterung wird einvernehmlich davon ausgegangen, dass sämtliche Bewirtungen der Anbahnung oder Abwicklung von Aufträgen dienten.

Es ist daher in jedem Jahr die Hälfte der Aufwendungen dem Gewinn hinzuzurechnen: 2019 3.412,50 EUR, 2020 1.186,00 EUR, 2021 2.954,30 EUR. Die Aufwendungen für Belegschaftsfeiern auf dem Konto 7690 sind nicht betroffen und bleiben voll abzugsfähig. Der Abgabepflichtigen wird empfohlen, Anlass und Teilnehmer künftig lückenlos auf dem Beleg zu vermerken und den nicht abzugsfähigen Anteil schon bei der Buchung auf ein eigenes Konto zu stellen.

## Tz. 6 Nutzungsdauer der Laserschneidanlage
Die im März 2019 um 486.000,00 EUR angeschaffte Laserschneidanlage wurde auf fünf Jahre abgeschrieben (97.200,00 EUR jährlich). Begründet wurde das mit dem raschen technischen Fortschritt bei Faserlasern. Nach den Erfahrungen der Abgabenbehörde und den Angaben des Herstellers zur Lebensdauer der Strahlquelle beträgt die betriebsgewöhnliche Nutzungsdauer derartiger Anlagen im Einschichtbetrieb mindestens acht Jahre. Die Anlage ist nach wie vor ohne Einschränkung im Einsatz, ein Ersatz ist nicht geplant.

Die Absetzung für Abnutzung ist daher mit 60.750,00 EUR jährlich anzusetzen. Daraus ergibt sich in jedem der drei geprüften Jahre eine Gewinnerhöhung von 36.450,00 EUR. Der höhere Restbuchwert wird ab 2022 über die verbleibende Nutzungsdauer verteilt.
===
## Tz. 7 Bewertung der noch nicht abrechenbaren Leistungen
Zum 31.12.2021 wurden die in Arbeit befindlichen Aufträge nur mit Materialeinzelkosten und Fertigungslöhnen bewertet. Nach § 6 Z 2 lit. a EStG gehören zu den Herstellungskosten auch angemessene Teile der Material- und Fertigungsgemeinkosten. Anhand des Betriebsabrechnungsbogens 2021 wurde ein Gemeinkostenzuschlag von 22 % auf die Fertigungslöhne und von 6 % auf das Material ermittelt.

Der Bilanzansatz zum 31.12.2021 ist um 28.600,00 EUR zu erhöhen. In den Vorjahren waren die Bestände an unfertigen Aufträgen zum Stichtag unwesentlich, eine Änderung unterbleibt. Die Abgabepflichtige hat die Bewertung ab dem Abschluss 2022 bereits umgestellt.

## Tz. 8 Repräsentationsaufwendungen
Im Dezember 2020 wurden 62 Weinkartons zu je 20,00 EUR netto als Weihnachtsgeschenke an Auftraggeber und Planer verteilt und als Werbeaufwand abgesetzt. Geschenke dieser Art sind Repräsentationsaufwendungen und nach § 12 Abs. 1 Z 3 KStG nicht abzugsfähig. Dem Gewinn 2020 sind 1.240,00 EUR hinzuzurechnen. Der Vorsteuerabzug wurde von der Abgabepflichtigen schon bisher nicht vorgenommen.

## Tz. 9 Kapitalertragsteuer
Die Ausschüttungen an den Alleingesellschafter wurden ordnungsgemäß angemeldet, die Kapitalertragsteuer wurde fristgerecht abgeführt. Verdeckte Ausschüttungen wurden nicht festgestellt. Das Verrechnungskonto des Gesellschafters wird fremdüblich verzinst.
===
## Tz. 10 Zusammenstellung der Änderungen

| Feststellung | 2019 EUR | 2020 EUR | 2021 EUR |
| Tz. 5 Bewirtungsspesen | 3.412,50 | 1.186,00 | 2.954,30 |
| Tz. 6 Laserschneidanlage | 36.450,00 | 36.450,00 | 36.450,00 |
| Tz. 7 Noch nicht abrechenbare Leistungen | 0,00 | 0,00 | 28.600,00 |
| Tz. 8 Repräsentation | 0,00 | 1.240,00 | 0,00 |
| Erhöhung des Einkommens | 39.862,50 | 38.876,00 | 68.004,30 |
| Körperschaftsteuer 25 % | 9.965,63 | 9.719,00 | 17.001,08 |
| Tz. 4 Kürzung Vorsteuer | 0,00 | 1.840,00 | 0,00 |

Die Nachforderung an Körperschaftsteuer beträgt insgesamt 36.685,71 EUR, an Umsatzsteuer 1.840,00 EUR. Dazu kommen Anspruchszinsen nach § 205 BAO, die mit gesondertem Bescheid festgesetzt werden. Die Körperschaftsteuerbescheide 2019 bis 2021 und der Umsatzsteuerbescheid 2020 werden nach Wiederaufnahme der Verfahren gemäß § 303 BAO neu erlassen.

## Schlussbemerkungen
Die Feststellungen wurden mit den Vertretern der Abgabepflichtigen ausführlich erörtert. Zu Tz. 6 hält der steuerliche Vertreter fest, dass die Abgabepflichtige die kürzere Nutzungsdauer weiterhin für sachgerecht hält, auf ein Rechtsmittel in diesem Punkt aber voraussichtlich verzichten wird. Im Übrigen besteht Einvernehmen. Ein Rechtsmittelverzicht wurde nicht abgegeben. Finanzstrafrechtliche Maßnahmen sind nicht vorgesehen.

Eine Ausfertigung dieser Niederschrift wurde dem steuerlichen Vertreter ausgefolgt.

Murfeld, am 23.01.2024

gez. ADir. Helga Maierhofer          gez. Gerhard Achleitner          gez. Mag. Friedrich Url
""", stempel="KOPIE|Original bei StB Url", stempel_pos=(0.60, 0.05), nn=True, pt=10.5)

dok("Steuer/Bescheide/scan_0066.pdf", "scan", """
>> Finanzamt Österreich
>> Dienststelle Murfeld, Amtsplatz 2, 8470 Murfeld
>> Steuernummer 68 412/5550

Achleitner Metallbau GmbH
z. H. Steuerberatung Mag. Url & Partner
Hauptplatz 5
8470 Murfeld

>> 19. Jänner 2024

# Vorauszahlungsbescheid 2024

!! Körperschaftsteuer

Die Vorauszahlungen an Körperschaftsteuer für 2024 und die Folgejahre werden festgesetzt mit 25.000,00 EUR.

Bisher war vorgeschrieben: 16.800,00 EUR. Die Vorauszahlungen sind zu je einem Viertel an folgenden Terminen zu entrichten:

| Fälligkeit | Betrag EUR |
| 15.02.2024 | 6.250,00 |
| 15.05.2024 | 6.250,00 |
| 16.08.2024 | 6.250,00 |
| 15.11.2024 | 6.250,00 |

## Begründung
Die für die Festsetzung der Vorauszahlungen maßgebliche Veranlagung betrifft das Jahr 2021. Gemäß § 24 Abs. 3 KStG in Verbindung mit § 45 Abs. 1 EStG wurde die maßgebliche Abgabenschuld von 21.000,00 EUR um 19 % erhöht, das ergibt gerundet 25.000,00 EUR.

## Rechtsmittelbelehrung
Gegen diesen Bescheid kann innerhalb eines Monats nach Zustellung Beschwerde bei der oben bezeichneten Dienststelle eingebracht werden. Ein Antrag auf Herabsetzung der Vorauszahlungen kann bis 30. September gestellt werden und ist mit einer Prognoserechnung zu begründen. Durch die Beschwerde wird die Wirksamkeit des Bescheides nicht gehemmt.
""", stempel="EINGELANGT|23.01.2024|Url & Partner", stempel_pos=(0.58, 0.20), nn=True)

dok("Steuer/Schriftverkehr/Url_Honorarnote_HN-2024-0412.pdf", "pdf", rechnung(
    URL, "HN-2024-0412", "18.07.2024", [
        ("Erstellung des Jahresabschlusses 2023 samt Anhang und Anlagenspiegel", 1, "pausch.", 6800.00),
        ("Körperschaftsteuer- und Umsatzsteuererklärung 2023, elektronische Einreichung", 1, "pausch.", 1450.00),
        ("Offenlegung des Jahresabschlusses beim Firmenbuch, ohne Gerichtsgebühr", 1, "pausch.", 380.00),
        ("Vertretung bei der Außenprüfung 2019 bis 2021: Schlussbesprechung, Prüfung der Bescheide, Stundenaufwand Mag. Url", 21.5, "h", 165.00),
        ("Laufende Beratung II. Quartal 2024 laut Leistungsaufstellung, Stundenaufwand Mag. Poglitsch", 9, "h", 128.00),
        ("Barauslagen: Firmenbuchauszüge, Eingabegebühr, Porto", 1, "pausch.", 86.40),
    ], art="Honorarnote", nummer_wort="Honorarnote Nr.", kundennr="K 0417",
    zeilen_kopf=["Leistungszeitraum: Jänner bis Juni 2024", "Sachbearbeitung: Mag. Christine Poglitsch"],
    vortext="Für unsere Leistungen erlauben wir uns, nach den Allgemeinen Auftragsbedingungen für Wirtschaftstreuhandberufe wie folgt zu verrechnen:",
    schluss=["Zahlbar innerhalb von 14 Tagen ohne Abzug. Die Leistungsaufstellung mit den einzelnen Terminen liegt bei.",
             "Wir danken für das Vertrauen und die gute Zusammenarbeit mit Ihrer Buchhaltung."]), fusszeile=URL["fuss"], schrift="serif")

dok("Steuer/Schriftverkehr/Url_Anforderung_Unterlagen_Abschluss_2023.pdf", "pdf", brief(
    URL, EMPF + ["z. Hd. Frau Mag. Achleitner-Roth"], "Murfeld, 12.02.2024", "Jahresabschluss zum 31.12.2023: benötigte Unterlagen", [
        "Sehr geehrte Frau Mag. Achleitner-Roth,",
        "wir möchten mit den Arbeiten am Jahresabschluss 2023 in der zweiten Märzhälfte beginnen. Damit wir zügig vorankommen, ersuchen wir Sie, uns bis 15.03.2024 folgende Unterlagen zu übermitteln, soweit sie uns nicht ohnehin mit den Monatsmappen zugegangen sind:",
        "1. Saldenliste der Sach- und Personenkonten zum 31.12.2023 nach Verbuchung aller Dezemberbelege, dazu die Datensicherung der Buchhaltung.",
        "2. Inventurlisten für Roh-, Hilfs- und Betriebsstoffe mit Mengen und Preisen, unterschrieben von den Aufnahmeteams, samt einer Aufstellung der Lagerhüter und Restlängen.",
        "3. Aufstellung der noch nicht abrechenbaren Leistungen je Auftrag mit Material, Fertigungsstunden und Fremdleistungen bis zum Stichtag sowie den bis dahin gelegten Abschlagsrechnungen.",
        "4. Offene-Posten-Listen der Debitoren und Kreditoren zum Stichtag, mit Ihrer Einschätzung zur Einbringlichkeit überfälliger Posten.",
        "5. Bankbestätigungen und Kontoauszüge zum 31.12.2023 für alle Konten, die Tilgungspläne der Kredite und die Zinsabrechnungen des IV. Quartals.",
        "6. Stand der nicht konsumierten Urlaube und Zeitguthaben je Dienstnehmer zum Stichtag, Liste der Dienstnehmer mit Anspruch auf Jubiläumsgeld.",
        "7. Zugänge und Abgänge im Anlagevermögen mit Rechnungskopien, Angaben zu Verschrottungen und Verkäufen.",
        "8. Laufende Gewährleistungsfälle und Rechtsstreitigkeiten, Verträge mit Bedeutung über den Stichtag hinaus (Miete, Leasing, Wartung), neu abgeschlossen oder geändert im Jahr 2023.",
        "9. Kassabuch Dezember mit Kassasturz zum 31.12.2023 und das Fahrtenbuch für den Pkw der Geschäftsführung.",
        "Für die Besprechung des Entwurfs haben wir den 14.05.2024 um 14:00 Uhr bei Ihnen im Haus vorgemerkt. Die Offenlegung beim Firmenbuch muss bis 30.09.2024 erfolgen.",
    ], "Mit freundlichen Grüßen\nMag. Friedrich Url\nSteuerberater", zeichen=["Unser Zeichen: FU/cp 0417-JA23"]), fusszeile=URL["fuss"], schrift="serif")

dok("Steuer/Jahresabschluss/Checkliste_Abschlussunterlagen_2023.docx", "docx", """
# Abschluss 2023: Wer liefert was bis wann

Stand: 08.03.2024, geführt von Petra Kaltenegger. Grundlage ist das Schreiben der Steuerberatung vom 12.02.2024. Abgabe der gesammelten Mappe: Freitag, 15.03.2024, persönlich in Murfeld.

| Nr. | Unterlage | zuständig | Termin | Stand |
| 1 | Saldenliste 31.12.2023 und Datensicherung | P. Kaltenegger | 01.03. | erledigt, Sicherung auf Stick von D. Pölzl |
| 2 | Inventurlisten Stahllager, Kleinteilelager, Pulverlager | E. Hodžić, J. Feldhofer | 19.01. | erledigt, Restlängenliste fehlt noch für Halle 2 |
| 3 | Unfertige Aufträge je Projekt mit Stunden und Material | K. Lesjak, M. Prettenthaler | 08.03. | Stahlbau erledigt, Geländer und Fassaden offen |
| 4 | OP-Listen Debitoren und Kreditoren mit Einschätzung | P. Kaltenegger, S. Achleitner-Roth | 08.03. | erledigt |
| 5 | Bankbestätigungen, Tilgungspläne | S. Achleitner-Roth | 23.02. | angefordert bei Hrn. Krenn, noch nicht da |
| 6 | Urlaubs- und Zeitguthaben, Jubiläumsgelder | M. Stradner | 23.02. | erledigt |
| 7 | Anlagenzugänge und -abgänge mit Rechnungskopien | P. Kaltenegger | 01.03. | erledigt, Verschrottung alte Tafelschere dokumentiert |
| 8 | Gewährleistungsfälle, neue Verträge | T. Wurzinger, S. Achleitner-Roth | 08.03. | Liste von T. Wurzinger kommt am Montag |
| 9 | Kassabuch Dezember, Fahrtenbuch | P. Kaltenegger, G. Achleitner | 01.03. | Kassabuch erledigt, Fahrtenbuch: zwei Wochen im August nachzutragen |

## Offene Punkte
Die Restlängenliste Halle 2 macht Lukas Ferstl am Dienstag gemeinsam mit dem Werkstattleiter. Das Fahrtenbuch ist seit der Außenprüfung Chefsache, bitte nicht wieder liegen lassen. Für Punkt 5 ruft Sabine am Montag noch einmal bei der Volksbank an.

## Termine
Besprechung des Entwurfs: 14.05.2024, 14:00 Uhr, Besprechungsraum. Gesellschafterbeschluss bis Ende Juni. Offenlegung bis 30.09.2024.
""", autor="Petra Kaltenegger")

dok("Steuer/Schriftverkehr/Neues Textdokument.txt", "txt", """
Von: Christine Poglitsch <c.poglitsch@url-partner.example>
An: Petra Kaltenegger
Datum: Do, 05.09.2024 16:21
Betreff: AW: Barverkäufe Schrott und Abschnitte - brauchen wir eine Registrierkasse?

Liebe Frau Kaltenegger,

kurze Antwort: nein, derzeit nicht.

Die Registrierkassenpflicht greift erst, wenn der Jahresumsatz des Betriebes über 15.000 EUR
netto liegt UND davon die Barumsätze 7.500 EUR netto übersteigen. Die erste Grenze ist bei
Ihnen natürlich erfüllt, die zweite nicht: Laut Ihrem Kassabuch hatten Sie von Jänner bis
August Bareinnahmen aus dem Verkauf von Abschnitten und Kleinteilen an Private von 1.386 EUR.
Der Schrott geht ja per Gutschrift und Überweisung an den Altmetallhändler und zählt nicht
als Barumsatz. Zahlungen mit Bankomatkarte würden übrigens mitzählen, falls Sie an ein
Terminal denken.

Was Sie trotzdem beachten müssen:
- Belegerteilungspflicht gilt immer. Für jeden Barverkauf einen nummerierten Beleg mit
  Datum, Menge, Bezeichnung und Betrag ausstellen, Durchschrift sieben Jahre aufheben.
  Der Paragon-Block, den Sie verwenden, reicht dafür.
- Die Einnahmen einzeln im Kassabuch erfassen, keine Sammelbuchung am Monatsende.
- Sollte die Grenze von 7.500 EUR einmal überschritten werden, beginnt die Pflicht mit dem
  viertfolgenden Monat nach Ablauf des Voranmeldungszeitraums. Sie hätten also Vorlauf.

Wenn Herr Hodžić künftig mehr Reststücke über den Hof verkaufen will, behalten Sie bitte
die Summe im Auge. Ab etwa 6.000 EUR im Jahr würde ich mit der Anschaffung nicht mehr warten.

Herzliche Grüße
Christine Poglitsch

Mag. Christine Poglitsch
Steuerberatung Mag. Url & Partner, Hauptplatz 5, 8470 Murfeld
Tel. 03452 555 300-14

> Am 04.09.2024 um 10:02 schrieb Petra Kaltenegger:
> Liebe Frau Mag. Poglitsch, bei uns kommen immer öfter Private, die ein Stück Flachstahl
> oder einen Blechrest kaufen wollen und bar zahlen. Müssen wir uns dafür eine
> Registrierkasse zulegen? Danke und liebe Grüße, Petra Kaltenegger
""", nn=True)

dok("Steuer/Schriftverkehr/Dokument2.docx", "docx", """
# Aktenvermerk: Investitionsfreibetrag 2024

Telefonat mit Mag. Url am 26.06.2024, aufgeschrieben von Sabine Achleitner-Roth. Anlass: Wir wollten wissen, was die beiden großen Anschaffungen heuer steuerlich bringen und ob wir bei der Säge etwas versäumt haben.

## Was gilt
Für abnutzbare Wirtschaftsgüter des Anlagevermögens mit einer Nutzungsdauer von mindestens vier Jahren kann zusätzlich zur normalen Abschreibung ein Investitionsfreibetrag als Betriebsausgabe abgesetzt werden: 10 % der Anschaffungskosten, bei Investitionen im Bereich der Ökologisierung 15 %. Die Bemessungsgrundlage ist mit einer Million Euro im Wirtschaftsjahr gedeckelt. Der Freibetrag wird in der Steuererklärung geltend gemacht und muss im Anlagenverzeichnis ausgewiesen sein.

## Unsere Fälle
| Anschaffung | Anschaffungskosten | Satz | Freibetrag |
| Bandsäge BF-460 HA samt Rollenbahn | 22.415,00 | 10 % | 2.241,50 |
| Photovoltaikanlage 99 kWp, Dach Halle 2 | 94.600,00 | 15 % | 14.190,00 |
| Summe | 117.015,00 | | 16.431,50 |

Bei 23 % Körperschaftsteuer macht das eine Ersparnis von rund 3.780 EUR.

## Worauf wir achten müssen
Behaltefrist vier Jahre: Wird die Säge oder die Anlage vorher verkauft oder stillgelegt, ist der Freibetrag nachzuversteuern. Gebrauchte Maschinen, Pkw und geringwertige Wirtschaftsgüter sind ausgeschlossen. Die Förderung für die Photovoltaik kürzt die Anschaffungskosten und damit die Bemessungsgrundlage, sobald sie zugesagt ist. Herr Url rechnet das beim Abschluss neu.

## Erledigen
Petra trägt in der Anlagenbuchhaltung bei beiden Inventarnummern das Kennzeichen für den Freibetrag ein. Förderzusage sofort an die Steuerberatung weiterleiten, wenn sie kommt. Für den geplanten Stapler im Herbst gilt dasselbe, gebraucht kaufen wäre steuerlich schlechter.
""", autor="Sabine Achleitner-Roth", nn=True)

dok("Steuer/Jahresabschluss/Bilanzbesprechung_2023_Url.pptx", "pptx", folien=[
    ("Bilanzbesprechung 2023", ["Achleitner Metallbau GmbH", "14. Mai 2024 · Mag. Friedrich Url, Mag. Christine Poglitsch", "Steuerberatung Mag. Url & Partner"]),
    ("Das Jahr 2023 in Zahlen", ["Umsatzerlöse 7,41 Mio. EUR (plus 7,7 %)", "Betriebsergebnis 334.900 EUR nach 142.900 EUR im Vorjahr",
                                "Jahresüberschuss 210.500 EUR", "Materialquote 48,8 % der Betriebsleistung (Vorjahr 49,5 %)",
                                "Personalquote 36,0 % (Vorjahr 37,2 %)"]),
    ("Bilanzbild", ["Bilanzsumme 4,25 Mio. EUR", "Eigenkapitalquote 27,6 %, Ziel der Hausbank ist erfüllt",
                    "Schuldentilgungsdauer 4,7 Jahre", "Bankverbindlichkeiten um 111.700 EUR abgebaut",
                    "Vorräte und unfertige Aufträge binden 720.900 EUR"]),
    ("Was uns aufgefallen ist", ["Forderungslaufzeit 43 Tage, im Branchenvergleich gut", "Zinsaufwand um 59 % gestiegen, variable Verzinsung",
                                 "Fremdleistungen Montage wachsen schneller als der Umsatz", "Fassadensparte mit schwachem Deckungsbeitrag",
                                 "Lager: Restlängen von 38.000 EUR ohne absehbare Verwendung"]),
    ("Steuern", ["Körperschaftsteuer 2023: 64.700 EUR", "Nachzahlung nach Abzug der Vorauszahlungen: 14.200 EUR",
                 "Vorauszahlungen 2024 auf 25.000 EUR angehoben", "Körperschaftsteuersatz 2024: 23 %",
                 "Außenprüfung 2019 bis 2021 ist abgeschlossen, Bescheide sind rechtskräftig"]),
    ("Empfehlungen für 2024", ["Investitionsfreibetrag für Photovoltaik und Säge nutzen", "Zinsabsicherung für einen Teil der Kredite prüfen",
                               "Monatliche Nachkalkulation je Sparte einführen", "Restlängenlager bis zur nächsten Inventur bereinigen",
                               "Ausschüttung höchstens 90.000 EUR, Rest vortragen"]),
    ("Nächste Schritte", ["Unterschrift Jahresabschluss: 22. Mai 2024", "Gesellschafterbeschluss bis 28. Juni 2024",
                          "Einreichung der Steuererklärungen im Juli", "Offenlegung beim Firmenbuch bis 30. September 2024"]),
], autor="Mag. Friedrich Url")

# --- Bank ---------------------------------------------------------------------------------
dok("Bank/Kredite/Kreditzusage_Volksbank_2024-02-06.pdf", "pdf", "\n".join(VB["kopf"] + [""] + EMPF + ["z. Hd. Herrn Gerhard Achleitner und Frau Mag. Sabine Achleitner-Roth"]) + """

>> Unser Zeichen: KK/SK 0815-4400
>> Murfeld, 6. Februar 2024

# Kreditzusage und Konditionenvereinbarung

Sehr geehrter Herr Achleitner, sehr geehrte Frau Mag. Achleitner-Roth,

wir danken für das Jahresgespräch vom 17. Jänner 2024 und die übergebenen Unterlagen. Unser Kreditausschuss hat Ihren Antrag in der Sitzung vom 1. Februar 2024 genehmigt. Wir freuen uns, Ihnen auf dieser Grundlage die folgende Zusage zu machen. Sie ersetzt hinsichtlich des Kontokorrentkredits die Vereinbarung vom 24. Jänner 2023.

## 1. Kreditnehmerin
Achleitner Metallbau GmbH, FN 912345 k, Industriestraße 8, 8472 Sankt Veit am Forst, in der Folge kurz Kreditnehmerin.

## 2. Kredite und Beträge
!! Kredit A: Kontokorrentkredit (Betriebsmittelrahmen) auf dem Kommerzkonto AT22 9999 7000 0815 4400
Rahmen 450.000,00 EUR (unverändert), verlängert bis 31. Jänner 2025. Im Rahmen können auch Haftungen (Bietungs-, Erfüllungs- und Haftrücklassgarantien) bis zu einem Obligo von 150.000,00 EUR herausgelegt werden. Ausgestellte Garantien verringern den in bar ausnützbaren Rahmen nicht.

!! Kredit B: Investitionskredit, Kreditkonto 0815-4400-37
380.000,00 EUR, einmal ausnützbar, Abruf in höchstens vier Teilbeträgen bis 30. Juni 2024 gegen Vorlage der Rechnungen.

## 3. Verwendungszweck
Kredit A dient der Finanzierung des laufenden Geschäfts, insbesondere der Vorfinanzierung von Material und Löhnen bis zum Eingang der Abschlags- und Schlussrechnungen. Kredit B dient ausschließlich folgenden Investitionen laut Investitionsplan vom 10. Jänner 2024: Photovoltaikanlage auf dem Dach der Halle 2, Bandsägeautomat samt Rollenbahnen, Erneuerung der Absaug- und Filteranlage in Halle 1, vier Sektionaltore, Umbau der Sozialräume. Eine andere Verwendung bedarf unserer schriftlichen Zustimmung.
===
## 4. Laufzeit und Rückführung
Kredit A ist bis 31. Jänner 2025 befristet. Wir werden rechtzeitig vor Ablauf, spätestens im Zuge des nächsten Jahresgesprächs, über eine Verlängerung entscheiden. Ein Anspruch auf Verlängerung besteht nicht. Wird nicht verlängert, ist ein aushaftender Saldo am Tag des Ablaufs abzudecken.

Kredit B hat eine Laufzeit von acht Jahren ab dem ersten Abruf, längstens bis 30. Juni 2032. Er ist in 32 gleich hohen Kapitalraten von je 11.875,00 EUR zurückzuführen, fällig jeweils am letzten Bankarbeitstag eines Kalendervierteljahres, erstmals am 30. September 2024. Die Zinsen werden gesondert zum selben Termin verrechnet. Die Raten werden dem Kommerzkonto angelastet.

Vorzeitige Rückführungen von Kredit B sind zu jedem Ratentermin ganz oder in Teilbeträgen von mindestens 10.000,00 EUR zulässig, wenn sie uns einen Monat vorher angekündigt werden. Ein Entgelt fällt dafür nicht an, solange die variable Verzinsung gilt.

## 5. Verzinsung
Kredit A: Sollzinssatz in Höhe des 3-Monats-Euribor zuzüglich eines Aufschlags von 2,25 Prozentpunkten. Kredit B: Sollzinssatz in Höhe des 3-Monats-Euribor zuzüglich eines Aufschlags von 1,75 Prozentpunkten.

Maßgeblich ist der zwei Bankarbeitstage vor Beginn eines Kalendervierteljahres veröffentlichte Wert des Indikators, kaufmännisch gerundet auf drei Nachkommastellen. Der Zinssatz wird zum 1. Jänner, 1. April, 1. Juli und 1. Oktober angepasst. Über jede Anpassung von Kredit B informieren wir Sie mit einem eigenen Schreiben, bei Kredit A auf dem Kontoauszug. Ist der Indikator negativ, wird er mit null angesetzt. Auf Grundlage des Wertes vom 28. Dezember 2023 (3,909 %) beträgt der Sollzinssatz derzeit für Kredit A 6,159 % p. a. und für Kredit B 5,659 % p. a.

Die Zinsen werden kalendermäßig auf Basis von 360 Tagen berechnet und vierteljährlich im Nachhinein abgeschlossen. Eine Umstellung von Kredit B auf einen Fixzinssatz ist zu jedem Anpassungstermin zu den dann geltenden Marktkonditionen möglich; sprechen Sie uns bitte mindestens zwei Wochen vorher an.
===
## 6. Provisionen und Entgelte
Für die Bearbeitung von Kredit B verrechnen wir ein einmaliges Entgelt von 0,5 % des Kreditbetrags, das sind 1.900,00 EUR, fällig mit dem ersten Abruf. Für die Verlängerung von Kredit A fällt kein Bearbeitungsentgelt an.

Für den jeweils nicht ausgenützten Teil des Rahmens von Kredit A verrechnen wir eine Bereitstellungsprovision von 0,25 % p. a., abgerechnet mit dem Quartalsabschluss.

Wird der Rahmen von Kredit A ohne vorherige Vereinbarung überschritten, verrechnen wir für den übersteigenden Betrag zusätzlich zum Sollzinssatz eine Überziehungsprovision von 4,5 % p. a. Aus der Duldung einer Überschreitung kann kein Anspruch auf eine Erhöhung des Rahmens abgeleitet werden. Überschreitungen sind unverzüglich abzudecken.

Für Garantien verrechnen wir eine Haftungsprovision von 1,5 % p. a. des Garantiebetrags, mindestens 60,00 EUR je Kalendervierteljahr und Garantie, sowie ein Ausstellungsentgelt von 85,00 EUR je Urkunde.

Für die Kontoführung des Kommerzkontos gelten die Entgelte laut Konditionenblatt für Kommerzkunden in der jeweils gültigen Fassung. Die Eintragungsgebühr und allfällige Barauslagen im Zusammenhang mit den Sicherheiten trägt die Kreditnehmerin.

## 7. Auszahlungsvoraussetzungen für Kredit B
Der erste Abruf ist möglich, sobald uns Folgendes vorliegt: die von beiden Zeichnungsberechtigten firmenmäßig unterfertigte Annahme dieser Zusage; die Bestätigung des Notars über die Einverleibung beziehungsweise den Rang der Hypothek laut Punkt 8; die unterfertigte Zessionsvereinbarung; der Nachweis der Feuer- und Betriebsunterbrechungsversicherung für die Betriebsliegenschaft mit Vinkulierung zugunsten der Volksbank Murfeld; die Auftragsbestätigungen der Lieferanten zu den einzelnen Investitionen. Jeder Abruf erfolgt durch Überweisung direkt an den jeweiligen Rechnungsaussteller oder, bei bereits bezahlten Rechnungen, auf das Kommerzkonto.
===
## 8. Sicherheiten
Für beide Kredite und alle sonstigen Forderungen aus der Geschäftsverbindung haften folgende Sicherheiten:

a) Höchstbetragshypothek über 600.000,00 EUR ob der Liegenschaft EZ 214, Katastralgemeinde 66412 Sankt Veit am Forst (Betriebsareal Industriestraße 8), im ersten Rang. Die bestehende Hypothek über 480.000,00 EUR wird um 120.000,00 EUR ausgedehnt.

b) Globalzession sämtlicher bestehender und künftiger Forderungen aus Lieferungen und Leistungen. Die Zession wird vorerst still gehandhabt. Die Kreditnehmerin vermerkt die Abtretung in ihren Büchern in der Offene-Posten-Liste und übermittelt uns diese vierteljährlich. Forderungen gegen öffentliche Auftraggeber mit Abtretungsverbot sind ausgenommen.

c) Sicherungsübereignung der mit Kredit B finanzierten Photovoltaikanlage und des Bandsägeautomaten durch Anbringung von Übereignungstafeln.

d) Verpfändung des Wertpapierdepots 0815-4400-90 (Kurswert derzeit rund 62.000,00 EUR). Die Verpfändung dient daneben weiterhin der Deckung der Abfertigungsansprüche.

Eine persönliche Haftung des Gesellschafters wird nicht verlangt. Die Volksbank Murfeld ist berechtigt, eine Verstärkung der Sicherheiten zu fordern, wenn sich deren Wert oder die wirtschaftliche Lage der Kreditnehmerin wesentlich verschlechtert.

## 9. Finanzkennzahlen und Informationspflichten
Die Kreditnehmerin verpflichtet sich, während der gesamten Laufzeit folgende Kennzahlen einzuhalten, gemessen jeweils am festgestellten Jahresabschluss: Eigenkapitalquote nach § 23 URG von mindestens 22 %; fiktive Schuldentilgungsdauer nach § 24 URG von höchstens neun Jahren. Wird eine Kennzahl verfehlt, erhöht sich der Aufschlag beider Kredite ab dem folgenden Anpassungstermin um 0,5 Prozentpunkte, bis die Einhaltung wieder nachgewiesen ist. Weitere Rechte der Bank bleiben unberührt.

Der Jahresabschluss ist uns unaufgefordert binnen sechs Monaten nach dem Stichtag vorzulegen, die Saldenliste samt Offene-Posten-Listen binnen sechs Wochen nach jedem Quartalsende. Über Auftragsstand und größere Einzelaufträge berichtet die Kreditnehmerin im Jahresgespräch. Ausschüttungen an den Gesellschafter von mehr als 50 % des Jahresüberschusses bedürfen unserer vorherigen Zustimmung, ebenso die Aufnahme weiterer Finanzverbindlichkeiten von mehr als 100.000,00 EUR bei anderen Kreditgebern.
===
## 10. Kündigung
Die Volksbank Murfeld kann die Kredite aus wichtigem Grund jederzeit mit sofortiger Wirkung fällig stellen. Ein wichtiger Grund liegt insbesondere vor, wenn die Kreditnehmerin mit einer Rate oder mit Zinsen trotz Mahnung und Nachfrist von 14 Tagen in Verzug ist, wenn sie unrichtige Angaben über ihre Vermögensverhältnisse gemacht hat, wenn über ihr Vermögen ein Insolvenzverfahren beantragt wird, wenn Sicherheiten nicht bestellt oder nicht verstärkt werden oder wenn der Kreditbetrag widmungswidrig verwendet wird.

Die Kreditnehmerin kann Kredit A jederzeit ohne Frist, Kredit B unter den Bedingungen von Punkt 4 zurückführen und kündigen.

## 11. Allgemeine Bestimmungen
Ergänzend gelten die Allgemeinen Geschäftsbedingungen der Volksbank Murfeld in der Fassung 2023, die der Kreditnehmerin ausgehändigt wurden. Änderungen dieser Vereinbarung bedürfen der Schriftform. Erfüllungsort und Gerichtsstand ist Murfeld. Es gilt österreichisches Recht.

Die Rechtsgeschäftsgebühr ist für Kreditverträge entfallen. Die gerichtliche Eintragungsgebühr für die Ausdehnung der Hypothek beträgt 1,2 % des Ausdehnungsbetrags, das sind 1.440,00 EUR.

## 12. Annahme
An diese Zusage halten wir uns bis 29. Februar 2024 gebunden. Wir ersuchen Sie, die beiliegende Zweitschrift firmenmäßig unterfertigt an uns zu retournieren. Für Fragen steht Ihnen Herr Mag. Krenn unter der Durchwahl 131 gern zur Verfügung.

Mit freundlichen Grüßen
Volksbank Murfeld eG
Dir. Johann Trattnig, Marktfolge · Mag. Stefan Krenn, Kommerzkundenbetreuung

!! Annahmeerklärung
Wir nehmen die Kreditzusage vom 6. Februar 2024 vollinhaltlich an.
Sankt Veit am Forst, am 14. Februar 2024
Achleitner Metallbau GmbH · gez. Gerhard Achleitner · gez. Mag. Sabine Achleitner-Roth
""", fusszeile=VB["fuss"])

dok("Bank/Kredite/Volksbank_Schreiben_2024-06-28.pdf", "scan", brief(
    VB, EMPF + ["z. Hd. Frau Mag. Achleitner-Roth"], "Murfeld, 28.06.2024", "Investitionskredit 0815-4400-37: Zinssatz ab 1. Juli 2024", [
        "Sehr geehrte Frau Mag. Achleitner-Roth,",
        "laut unserer Konditionenvereinbarung vom 6. Februar 2024 wird der Zinssatz Ihres Investitionskredits vierteljährlich an den 3-Monats-Euribor angepasst. Der Indikator wurde am 27. Juni 2024 mit 3,712 % festgestellt.",
        "Zuzüglich des vereinbarten Aufschlags von 1,75 Prozentpunkten gilt daher ab 1. Juli 2024 ein Sollzinssatz von 5,462 % p. a. Bisher waren es 5,642 % p. a. Die nächste Anpassung erfolgt zum 1. Oktober 2024.",
        "Der Kredit ist seit dem vierten Abruf vom 21. Juni 2024 mit 380.000,00 EUR zur Gänze ausgenützt. Die erste Kapitalrate von 11.875,00 EUR und die Zinsen für das dritte Quartal werden Ihrem Kommerzkonto am 30. September 2024 angelastet.",
        "Sollten Sie angesichts der sinkenden Zinsen über eine Fixzinsvereinbarung für einen Teil der Laufzeit nachdenken, erstelle ich Ihnen gern ein Angebot. Derzeit läge der Satz für fünf Jahre fix bei rund 4,9 % p. a.",
    ], "Mit freundlichen Grüßen\nVolksbank Murfeld eG\nMag. Stefan Krenn\nKommerzkundenbetreuung"),
    fusszeile=VB["fuss"], stempel="EINGELANGT|02.07.2024|Buchhaltung PK")

dok("Bank/Garantien/Haftruecklassgarantie_G-2024-0117.pdf", "pdf", "\n".join(VB["kopf"]) + """

Gemeinde Sankt Veit am Forst
Bauamt
Hauptstraße 1
8472 Sankt Veit am Forst

>> Murfeld, 22. Jänner 2024

# Haftrücklassgarantie Nr. G-2024-0117

Wir haben davon Kenntnis, dass Sie mit der Achleitner Metallbau GmbH, Industriestraße 8, 8472 Sankt Veit am Forst, einen Werkvertrag über die Errichtung des Fußgängerstegs über den Forstbach (Projekt P-2023-041, Schlussrechnung AR-2023-0412 vom 11. Dezember 2023 über 163.200,00 EUR brutto) abgeschlossen haben und dass laut diesem Vertrag ein Haftrücklass von 3 % der Schlussrechnungssumme vereinbart ist, der durch eine Bankgarantie abgelöst werden kann.

Dies vorausgeschickt, verpflichten wir uns im Auftrag der Achleitner Metallbau GmbH unwiderruflich, Ihnen ohne Prüfung des zugrunde liegenden Rechtsverhältnisses und unter Verzicht auf jede Einwendung und Aufrechnung auf Ihre erste schriftliche Aufforderung hin binnen fünf Bankarbeitstagen jeden Betrag bis zu höchstens

!! 4.896,00 EUR (in Worten: viertausendachthundertsechsundneunzig Euro)

zu bezahlen.

Die Inanspruchnahme hat mit eingeschriebenem Brief an die Volksbank Murfeld eG, Hauptplatz 1, 8470 Murfeld, zu erfolgen und muss von den für die Gemeinde zeichnungsberechtigten Personen unterfertigt sein. Teilinanspruchnahmen sind zulässig und verringern den Garantiebetrag.

Diese Garantie tritt mit Rückzahlung des einbehaltenen Haftrücklasses an die Achleitner Metallbau GmbH in Kraft. Sie erlischt, auch ohne Rückstellung dieser Urkunde, am 30. November 2026, wenn Ihre Inanspruchnahme nicht spätestens an diesem Tag bei uns eingelangt ist.

Die Abtretung der Rechte aus dieser Garantie bedarf unserer Zustimmung. Es gilt österreichisches Recht, Gerichtsstand ist Murfeld.

Volksbank Murfeld eG
gez. Dir. Johann Trattnig · gez. Mag. Stefan Krenn
""", fusszeile=VB["fuss"], schrift="serif")

dok("Bank/scan_0019.pdf", "scan", """
>> Energie Murfeld GmbH
>> Kraftwerkstraße 1, 8470 Murfeld
>> Creditor-ID: AT72ZZZ00000099955

# SEPA-Firmenlastschrift-Mandat

Mandatsreferenz: EM-300418-01
Kundennummer: 300418 · Vertragskonto: 7700 418 002

Ich ermächtige / Wir ermächtigen die Energie Murfeld GmbH, Zahlungen von meinem / unserem Konto mittels SEPA-Firmenlastschrift einzuziehen. Zugleich weise ich mein / weisen wir unser Kreditinstitut an, die von der Energie Murfeld GmbH auf mein / unser Konto gezogenen SEPA-Firmenlastschriften einzulösen.

Hinweis: Dieses Mandat dient nur dem Einzug von Lastschriften, die auf Konten von Unternehmen gezogen sind. Ich bin / Wir sind nicht berechtigt, nach der erfolgten Einlösung eine Erstattung des belasteten Betrags zu verlangen. Ich bin / Wir sind berechtigt, mein / unser Kreditinstitut bis zum Fälligkeitstag anzuweisen, Lastschriften nicht einzulösen.

!! Zahlungspflichtiger
Achleitner Metallbau GmbH, Industriestraße 8, 8472 Sankt Veit am Forst
IBAN: AT22 9999 7000 0815 4400 · BIC: VBMUAT2X999
Art der Zahlung: wiederkehrend

Sankt Veit am Forst, am 20.02.2024

gez. Mag. Sabine Achleitner-Roth (Prokuristin) · gez. Gerhard Achleitner (Geschäftsführer)

!! Bestätigung des Kreditinstituts des Zahlungspflichtigen
Das Mandat wurde am 21.02.2024 bei der Volksbank Murfeld hinterlegt und im System erfasst. Das bisherige Mandat EM-300418-00 aus dem Jahr 2016 wurde im Zuge der Kontoumstellung nicht übernommen und ist gelöscht.
Volksbank Murfeld eG, i. A. Kerstin Paar
""", stempel="KOPIE FÜR KUNDEN", stempel_pos=(0.60, 0.90), nn=True)

dok("Bank/Electronic_Banking_Verfueger_2024-09.txt", "txt", """
Von: Stefan Krenn <s.krenn@volksbank-murfeld.example>
An: Sabine Achleitner-Roth
Cc: Petra Kaltenegger
Datum: Di, 10.09.2024 09:48
Betreff: Electronic Banking - Verfügerin Stradner eingerichtet

Sehr geehrte Frau Mag. Achleitner-Roth,

wie letzte Woche besprochen, haben wir Frau Monika Stradner als zusätzliche Verfügerin
im Electronic Banking für das Kommerzkonto AT22 9999 7000 0815 4400 angelegt. Das von
Herrn Achleitner und Ihnen unterschriebene Unterschriftsprobenblatt ist am 06.09. bei
uns eingelangt.

Die Berechtigungen sehen damit ab Montag, 16.09.2024, so aus:

  Gerhard Achleitner         einzeln zeichnungsberechtigt, ohne Betragsgrenze
  Mag. Sabine Achleitner-Roth  einzeln zeichnungsberechtigt bis 50.000 EUR je Auftrag,
                             darüber kollektiv mit Hrn. Achleitner
  Petra Kaltenegger          erfassen und kollektiv zeichnen (immer gemeinsam mit
                             einer zweiten Person), keine Einzelzeichnung
  Monika Stradner            kollektiv zeichnen, nur gemeinsam mit Fr. Kaltenegger
                             oder Fr. Mag. Achleitner-Roth; Einsicht nur in den
                             Sammelauftrag Löhne und Gehälter, nicht in die Umsätze

Frau Stradner erhält den Aktivierungscode für die Signatur-App in den nächsten Tagen
per Post an die Privatadresse. Die Erstanmeldung muss innerhalb von 30 Tagen erfolgen,
sonst verfällt der Code.

Damit ist auch Ihr Anliegen gelöst, dass der Lohnlauf am Monatsende gezeichnet werden
kann, wenn Sie oder Frau Kaltenegger auf Urlaub sind.

Mit freundlichen Grüßen
Stefan Krenn

Mag. Stefan Krenn
Kommerzkundenbetreuung, Volksbank Murfeld eG
Tel. 03452 555 100-131
""")

dok("Bank/Unbenannt.pptx", "pptx", folien=[
    ("Jahresgespräch Volksbank Murfeld", ["Achleitner Metallbau GmbH", "17. Jänner 2024, 10:00 Uhr, Hauptplatz 1", "Unterlage: Mag. Sabine Achleitner-Roth"]),
    ("Wo wir stehen", ["Umsatz 2023 vorläufig 7,4 Mio. EUR, plus 8 %", "Ergebnis vor Steuern vorläufig rund 270.000 EUR",
                       "Eigenkapitalquote voraussichtlich über 27 %", "48 Mitarbeitende, zwei Lehrlinge, keine Kurzarbeit",
                       "Rahmen 2023 im Schnitt zu 31 % ausgenützt, Spitze im November"]),
    ("Auftragslage 2024", ["Auftragsstand per 15.01.: 3,1 Mio. EUR", "Wohnanlage Sonnleiten: vier Häuser, läuft bis August",
                           "Hallenzubau Kernstock: Stahltragwerk, Montage ab März", "Landesklinikum: Fluchtstiege Trakt C, Zuschlag erhalten",
                           "Pavillon Weingut Tschermonegg: in Verhandlung"]),
    ("Geplante Investitionen", ["Photovoltaik 99 kWp auf Halle 2: 95.000 EUR", "Bandsägeautomat mit Rollenbahnen: 23.000 EUR",
                                "Absaug- und Filteranlage Halle 1: 148.000 EUR", "Vier Sektionaltore: 46.000 EUR",
                                "Umbau Sozialräume: 68.000 EUR", "Summe 380.000 EUR"]),
    ("Was wir von der Bank brauchen", ["Investitionskredit 380.000 EUR, Laufzeit acht Jahre", "Rahmen 450.000 EUR um ein Jahr verlängern",
                                       "Garantielinie für Haftrücklässe bis 150.000 EUR", "Aufschlag beim Rahmen senken: derzeit 2,50 Punkte",
                                       "Keine persönliche Haftung des Gesellschafters"]),
    ("Was wir anbieten", ["Ausdehnung der Hypothek auf dem Betriebsareal", "Zession der Forderungen wie bisher",
                          "Quartalsweise Saldenliste und OP-Listen", "Jahresabschluss 2023 bis Ende Mai"]),
    ("Risiken, offen angesprochen", ["Stahlpreise schwanken, Preisgleitung nur bei zwei Großaufträgen", "Zinsaufwand 2023 deutlich gestiegen",
                                     "Fassadensparte schwach ausgelastet", "Fachkräfte: zwei Schweißer gehen 2025 in Pension"]),
], autor="Sabine Achleitner-Roth", nn=True)

dok("Bank/neu (2).docx", "docx", """
# Aktennotiz: Veranlagung freier Liquidität

Telefonat mit Mag. Krenn, Volksbank Murfeld, am 03.04.2024. Notiert von Sabine Achleitner-Roth.

## Ausgangslage
Nach dem Eingang der zweiten Abschlagszahlung für den Hallenzubau stehen am Kommerzkonto über 200.000 EUR im Haben. Für Guthaben am Kommerzkonto vergütet die Volksbank 0,125 % p. a. Bis zur Schlussrechnung im September rechnen wir nicht damit, dass wir den Rahmen brauchen.

## Angebot der Bank
Termineinlage mit fester Laufzeit, Mindestbetrag 50.000 EUR, Zinssätze freibleibend, Stand heute:
| Laufzeit | Zinssatz p. a. |
| 1 Monat | 2,60 % |
| 3 Monate | 3,05 % |
| 6 Monate | 3,10 % |
| 12 Monate | 2,85 % |

Eine vorzeitige Auflösung ist nur zur Gänze und gegen Verzicht auf die Zinsen der laufenden Periode vorgesehen. Die Kapitalertragsteuer von 25 % führt die Bank ab; bei uns als GmbH ist sie auf die Körperschaftsteuer anrechenbar.

## Rechnung
150.000 EUR auf 6 Monate zu 3,10 %: 2.325,00 EUR Zinsen. Am Kommerzkonto wären es im selben Zeitraum 93,75 EUR. Unterschied 2.231,25 EUR vor Steuern.
Gegenprobe: Sollten wir wider Erwarten für vier Wochen 100.000 EUR aus dem Rahmen ziehen müssen, kostet das bei 6,2 % rund 517 EUR. Das Risiko ist vertretbar.

## Entscheidung
Mit Gerhard abgestimmt: 150.000 EUR ab 08.04.2024 für 6 Monate, Fälligkeit 08.10.2024, Rückfluss samt Zinsen auf das Kommerzkonto. Keine automatische Verlängerung. Die restlichen rund 50.000 EUR bleiben als Puffer für Löhne und den Stahleinkauf stehen.

## Zu tun
Auftrag im Electronic Banking erteilen (SAR). Petra legt für die Einlage das Konto 2810 an und grenzt die Zinsen zum Quartalsende ab. Wiedervorlage 01.10.2024: neu entscheiden.
""", autor="Sabine Achleitner-Roth", nn=True)

# --- Organisation der Buchhaltung ----------------------------------------------------------
dok(ORG + "Arbeitsrichtlinie_Rechnungswesen_Fassung3.pdf", "pdf", "\n".join(AM["kopf"]) + """

# Arbeitsrichtlinie Rechnungswesen

!! Dokument RW-01 · Fassung 3 · gültig ab 2. Jänner 2024
Erstellt: Petra Kaltenegger · Geprüft: Mag. Sabine Achleitner-Roth · Freigegeben: Gerhard Achleitner
Verteiler: Buchhaltung, Lohnverrechnung, Einkauf, Projektleitungen, Werkstattleitung, Sekretariat

## 1. Zweck und Geltung
Diese Richtlinie legt fest, wie bei uns Rechnungen geprüft, gebucht und bezahlt werden, wie wir unsere eigenen Rechnungen stellen und einmahnen und wie mit Bargeld, Anlagen und Belegen umzugehen ist. Sie gilt für alle Mitarbeitenden, die bestellen, Leistungen bestätigen, Rechnungen freigeben oder Zahlungen veranlassen. Sie ist Teil des Managementsystems nach ISO 9001 und wird bei internen Audits geprüft. Abweichungen im Einzelfall entscheidet die kaufmännische Leitung und vermerkt sie am Beleg.

## 2. Zuständigkeiten

| Aufgabe | zuständig | Vertretung |
| Kreditoren- und Debitorenbuchhaltung, Mahnwesen, Kassa | Petra Kaltenegger | Roswitha Temmel (Kassa), Mag. Achleitner-Roth (Buchungen) |
| Lohnverrechnung, Abgaben aus Löhnen, Reisekosten | Monika Stradner | externes Lohnbüro der Steuerberatung |
| Zahlungsfreigabe, Bankkontakte, Liquiditätsvorschau | Mag. Sabine Achleitner-Roth | Gerhard Achleitner |
| Sachliche Rechnungsprüfung Material | Jürgen Feldhofer | der jeweilige Besteller |
| Sachliche Rechnungsprüfung Fremdleistungen und Montage | zuständige Projektleitung | Ing. Thomas Wurzinger |
| Ausgangsrechnungen: Leistungsmeldung und Aufmaß | zuständige Projektleitung | Ing. Thomas Wurzinger |
| Umsatzsteuervoranmeldung, Meldungen an die Statistik | Petra Kaltenegger | Steuerberatung |
| Jahresabschluss, Steuererklärungen | Steuerberatung Mag. Url & Partner | |

Niemand prüft oder gibt Rechnungen frei, die ihn selbst oder nahe Angehörige betreffen. In solchen Fällen entscheidet die Geschäftsführung.
===
## 3. Eingangsrechnungen

!! 3.1 Eingang
Rechnungen kommen mit der Post, als PDF an das Postfach der Buchhaltung oder werden von Monteuren und Fahrern mitgebracht. Jede Rechnung erhält am Tag des Eingangs den Eingangsstempel mit Datum und Kürzel. Papierrechnungen werden gescannt und im Laufwerk unter Buchhaltung, Eingangsrechnungen, Jahr abgelegt. Rechnungen, die direkt bei einer Projektleitung oder im Einkauf landen, sind am selben Tag an die Buchhaltung weiterzugeben. Liegen gebliebene Rechnungen kosten Skonto und Vertrauen.

!! 3.2 Formale und rechnerische Prüfung
Die Buchhaltung prüft, ob die Rechnung die Merkmale nach § 11 UStG aufweist: Name und Anschrift beider Seiten, unsere UID bei Beträgen über 10.000 EUR brutto, die UID des Ausstellers, fortlaufende Nummer, Datum, Menge und Bezeichnung, Tag oder Zeitraum der Leistung, Entgelt, Steuersatz und Steuerbetrag. Bei Bauleistungen ist auf den Hinweis zum Übergang der Steuerschuld zu achten. Mangelhafte Rechnungen gehen mit der Bitte um Berichtigung an den Aussteller und werden bis dahin nicht bezahlt. Mengen und Preise werden mit Bestellung und Lieferschein verglichen, die Summen nachgerechnet.

!! 3.3 Sachliche Prüfung und Freigabe
Die sachliche Richtigkeit bestätigt, wer bestellt oder die Leistung abgenommen hat, mit Kürzel, Datum und Kostenstelle oder Projektnummer am Beleg. Für die Freigabe zur Zahlung gelten folgende Wertgrenzen (netto je Rechnung):

| Rechnungsbetrag | Freigabe durch |
| bis 2.500 EUR | Besteller allein (Einkauf, Projektleitung, Werkstattleitung) |
| über 2.500 bis 25.000 EUR | Besteller und kaufmännische Leitung |
| über 25.000 EUR | Besteller, kaufmännische Leitung und Geschäftsführer |
| Dauerschuldverhältnisse (Miete, Leasing, Strom, Versicherung) | einmalig bei Vertragsabschluss, danach Buchhaltung |

Eine Rechnung darf nicht in Teile zerlegt werden, um eine Wertgrenze zu unterschreiten. Die Frist für die sachliche Prüfung beträgt drei Arbeitstage. Die Buchhaltung führt eine Liste der Rechnungen im Umlauf und erinnert am vierten Tag.

!! 3.4 Kontierung und Buchung
Kontiert wird nach dem Kontenplan und der Kontierungshilfe in der jeweils letzten Fassung. Materialrechnungen mit Projektbezug erhalten die Projektnummer, alle anderen eine Kostenstelle. Gebucht wird laufend, spätestens am fünften Arbeitstag nach Eingang. Gutschriften von Kreditoren werden der ursprünglichen Rechnung zugeordnet.
===
## 4. Zahlungsverkehr

!! 4.1 Zahlläufe
Zahlläufe finden am Dienstag und am Donnerstag statt. Die Buchhaltung erstellt aus den freigegebenen offenen Posten einen Vorschlag: zuerst Posten mit Skontofrist, dann Posten nach Fälligkeit. Skonto wird ab 2 % immer gezogen. Unter 2 % entscheidet die kaufmännische Leitung nach Kontostand. Strittige Posten werden gesperrt und bleiben es, bis der Einkauf die Sperre schriftlich aufhebt.

!! 4.2 Vier-Augen-Prinzip
Wer eine Zahlung erfasst, zeichnet sie nicht allein. Jeder Zahllauf wird im Electronic Banking von einer zweiten berechtigten Person gegen die Vorschlagsliste geprüft und gezeichnet. Die unterschriebene Vorschlagsliste wird mit dem Kontoauszug abgelegt. Eilüberweisungen außerhalb der Zahlläufe sind die Ausnahme und brauchen die Zustimmung der kaufmännischen Leitung.

!! 4.3 Stammdaten und Bankverbindungen
Neue Kreditoren legt nur die Buchhaltung an, auf Grundlage einer Rechnung oder Auftragsbestätigung mit vollständigen Firmendaten. Die UID wird vor der ersten Zahlung in der Stufe 2 abgefragt, der Ausdruck kommt zum Stammblatt. Eine geänderte Bankverbindung wird niemals nur aufgrund eines Schreibens oder einer elektronischen Nachricht übernommen. Die Buchhaltung ruft den uns bekannten Ansprechpartner unter der bisher gespeicherten Telefonnummer an und lässt sich die Änderung bestätigen. Rückruf, Datum und Name werden am Stammblatt vermerkt. Bis dahin wird auf die alte Verbindung oder gar nicht gezahlt.

!! 4.4 Auslandszahlungen und Fremdwährung
Zahlungen in Fremdwährung werden zum Tageskurs der Bank gebucht. Kursdifferenzen bis zur Zahlung gehen auf das Konto 8290. Bei Lieferungen aus Drittländern ist die Zollmitteilung zusammen mit der Rechnung abzulegen, weil sie die Grundlage für den Abzug der Einfuhrumsatzsteuer ist.

## 5. Ausgangsrechnungen
Die Projektleitung meldet der Buchhaltung jede abrechenbare Leistung innerhalb von fünf Arbeitstagen nach Lieferung, Montageende oder Erreichen eines Zahlungsplantermins, mit Aufmaß, Regieberichten und Abnahmeprotokoll. Die Buchhaltung stellt die Rechnung innerhalb von zwei Arbeitstagen aus. Rechnungen tragen eine Nummer aus dem Kreis AR-Jahr-laufende Zahl, Gutschriften aus dem Kreis GU-Jahr-laufende Zahl. Nummern werden lückenlos vergeben, stornierte Rechnungen bleiben mit Stornovermerk im Ordner.

Bei Bauleistungen an Unternehmer, die selbst Bauleistungen erbringen, geht die Steuerschuld auf den Empfänger über. Die Rechnung wird dann ohne Umsatzsteuer und mit dem gesetzlichen Hinweis ausgestellt. Im Zweifel fragt die Buchhaltung vor der ersten Rechnung beim Auftraggeber schriftlich an. Deckungs- und Haftrücklässe werden auf der Rechnung offen abgesetzt und auf dem Konto 2090 überwacht.
===
## 6. Mahnwesen
Die Buchhaltung wertet jeden Montag die offenen Posten der Debitoren aus. Gemahnt wird in drei Stufen:

| Stufe | Zeitpunkt | Form | Spesen |
| Zahlungserinnerung | 14 Tage nach Fälligkeit | freundliches Schreiben, vorher Anruf der Buchhaltung | keine |
| 2. Mahnung | 28 Tage nach Fälligkeit | Schreiben mit Frist von 14 Tagen, Hinweis auf Verzugszinsen | 15 EUR |
| Letzte Mahnung | 42 Tage nach Fälligkeit | eingeschrieben, Frist 7 Tage, Ankündigung der Übergabe an den Rechtsanwalt | 25 EUR |

Vor jeder Mahnung fragt die Buchhaltung bei der Projektleitung nach, ob Mängel gerügt wurden oder Verhandlungen laufen. Öffentliche Auftraggeber und Wohnbauträger mit festen Zahlungsläufen werden erst nach Rücksprache mit der kaufmännischen Leitung gemahnt. Ratenzahlungen vereinbart nur die kaufmännische Leitung, immer schriftlich und mit Terminverlust. Die Übergabe an den Rechtsanwalt und die Abschreibung einer Forderung entscheidet die Geschäftsführung.

## 7. Kassa
Die Kassa wird im Büro der Buchhaltung in der versperrten Stahlkassette im Tresor verwahrt. Den Schlüssel haben Petra Kaltenegger und, als Vertretung, Roswitha Temmel. Das Kassabuch wird als Tabelle je Monat geführt. Jede Bewegung wird am selben Tag mit fortlaufender Belegnummer eingetragen. Ohne Beleg wird nichts ausbezahlt. Fehlt ein Fremdbeleg, etwa bei Trinkgeldern oder Parkautomaten, ist ein Eigenbeleg mit Datum, Betrag, Zweck und Unterschrift auszustellen.

Der Bargeldbestand darf am Ende eines Arbeitstages 1.500 EUR nicht übersteigen. Was darüber liegt, wird am nächsten Bankarbeitstag auf das Kommerzkonto eingezahlt. Aufgefüllt wird durch Abhebung, in der Regel einmal im Monat. Einzelne Barauszahlungen über 200 EUR sowie Vorschüsse an Mitarbeitende brauchen die Unterschrift der kaufmännischen Leitung am Beleg. Vorschüsse sind binnen zwei Wochen abzurechnen.

Am letzten Arbeitstag jedes Monats und unangekündigt mindestens zweimal im Jahr wird ein Kassasturz gemacht, den eine zweite Person gegenzeichnet. Differenzen bis 5 EUR werden mit Vermerk ausgebucht, höhere sind der kaufmännischen Leitung am selben Tag zu melden. Private Entnahmen, das Wechseln privater Schecks und das Borgen aus der Kassa sind untersagt.
===
## 8. Anlagen und Inventur
Anschaffungen über 1.000 EUR netto mit einer Nutzungsdauer von mehr als einem Jahr werden im Anlagenverzeichnis geführt und erhalten eine Inventarnummer, die als Plakette am Gegenstand angebracht wird. Anschaffungen über 5.000 EUR brauchen vor der Bestellung einen Investitionsantrag mit zwei Vergleichsangeboten. Abgänge durch Verkauf, Verschrottung oder Diebstahl meldet die Werkstattleitung der Buchhaltung mit dem Formular Anlagenabgang. Einmal im Jahr, zur Inventur, werden die Anlagen anhand des Verzeichnisses durchgesehen.

Die körperliche Inventur der Vorräte findet zum Jahresende nach der jeweils gültigen Inventuranweisung statt. Unterjährig werden das Stahllager und das Pulverlager zum 30. Juni stichprobenweise aufgenommen.

## 9. Monatsabschluss
Bis zum zehnten Arbeitstag des Folgemonats sind alle Belege des Monats gebucht, die Bankkonten und die Kassa abgestimmt, die Verrechnungskonten ausgeglichen und die Abgrenzungen für Versicherungen, Mieten und Urlaube eingestellt. Die Projektleitungen melden bis zum fünften Arbeitstag den Fertigstellungsgrad der laufenden Aufträge. Die Buchhaltung erstellt daraus die kurzfristige Erfolgsrechnung mit Spartenergebnis und die Offene-Posten-Listen und legt sie der kaufmännischen Leitung vor. Die Umsatzsteuervoranmeldung wird nach der Abstimmung der Steuerkonten erstellt und spätestens am 15. des zweitfolgenden Monats über FinanzOnline eingebracht. Die Monatsmappe geht in Kopie an die Steuerberatung.

## 10. Schnittstelle zur Lohnverrechnung
Die Lohnverrechnung übergibt bis zum drittletzten Arbeitstag den Buchungsbeleg und die Überweisungsliste für Löhne und Gehälter, bis zum 10. des Folgemonats die Beitragsgrundlagen und die Aufstellung der Lohnabgaben. Reisekosten und Diäten werden mit dem Lohn abgerechnet und nicht über die Kassa bezahlt. Einsicht in die Lohnkonten haben außer der Lohnverrechnung nur die Geschäftsführung und die kaufmännische Leitung.
===
## 11. Aufbewahrung und Ablage
Bücher, Aufzeichnungen und Belege werden sieben Jahre aufbewahrt, gerechnet vom Ende des Jahres, auf das sie sich beziehen. Unterlagen zu Grundstücken und Gebäuden werden 22 Jahre aufbewahrt, Unterlagen zu anhängigen Verfahren bis zu deren Abschluss. Gescannte Belege gelten als Original, wenn die Wiedergabe vollständig, geordnet und unverändert möglich ist. Thermopapierbelege werden deshalb sofort gescannt. Papierbelege der letzten zwei Jahre stehen im Büro der Buchhaltung, ältere im Archivraum im Obergeschoß der Halle 2 in beschrifteten Kartons je Jahr. Zur Vernichtung freigegebene Jahrgänge holt im Jänner ein zertifizierter Entsorger ab. Die Freigabeliste unterschreibt die kaufmännische Leitung.

Die Buchhaltungsdaten werden täglich gesichert. Einmal im Quartal prüft die IT gemeinsam mit der Buchhaltung, ob sich eine Sicherung zurückspielen lässt.

## 12. Vertretung und Abwesenheit
Die Buchhaltung ist an jedem Arbeitstag besetzt. Urlaube von Buchhaltung und Lohnverrechnung werden so abgestimmt, dass Zahlläufe, Lohnlauf und Abgabentermine gesichert sind. Vor einer Abwesenheit von mehr als drei Tagen übergibt die Buchhaltung der Vertretung die Liste der fälligen Termine. Zugangsdaten werden nicht weitergegeben, jede Person arbeitet mit der eigenen Kennung.

## 13. Änderungsverzeichnis

| Fassung | Datum | Änderung |
| 1 | 01.03.2019 | Erstausgabe |
| 2 | 01.07.2021 | Wertgrenzen der Freigabe angehoben, Kapitel Stammdaten neu |
| 3 | 02.01.2024 | Mahnstufen an die Praxis angepasst, Kassa: Bestandsgrenze und Vorschüsse neu, Aufbewahrung gescannter Belege ergänzt |
""", fusszeile="Achleitner Metallbau GmbH · RW-01 Arbeitsrichtlinie Rechnungswesen · Fassung 3 · Ausdrucke unterliegen nicht dem Änderungsdienst")

dok("Buchhaltung/Controlling/Quartalsbericht_2024_Q3.pdf", "pdf", "\n".join(AM["kopf"]) + """

# Bericht der kaufmännischen Leitung zum III. Quartal 2024

!! Vorgelegt von Mag. Sabine Achleitner-Roth zur Führungskreissitzung am 22. Oktober 2024
Grundlage: Saldenliste und Spartenrechnung per 30.09.2024, Offene-Posten-Listen, Projektmeldungen der Projektleitungen. Alle Beträge in Euro, gerundet. Vertraulich, nur für den Führungskreis.

## 1. Das Wichtigste vorweg
Nach neun Monaten liegen wir beim Umsatz um 3,9 % über dem Vorjahr und um 1,2 % über Plan. Das Betriebsergebnis liegt mit 198.000 um 30.000 unter dem Vorjahr und knapp unter Plan, obwohl der Hallenzubau für Kernstock gut gelaufen ist und der Strom uns deutlich weniger kostet. Der Personalaufwand und die Fremdleistungen sind schneller gewachsen als die Erlöse. Sorgen machen außerdem die Fassadensparte, die steigenden Fremdleistungen bei der Montage und die Unterdeckung der Pulverbeschichtung in der Bahnhofstraße. Der Auftragsstand reicht bis in den März.

| Kennzahl | Jänner bis September 2024 | Jänner bis September 2023 | Plan 2024 |
| Nettoerlöse | 5.361.700 | 5.162.100 | 5.300.000 |
| Materialaufwand und Fremdleistungen | 2.358.900 | 2.206.500 | 2.340.000 |
| Personalaufwand | 2.211.100 | 2.086.100 | 2.190.000 |
| Abschreibungen | 221.400 | 223.800 | 225.000 |
| Übriger Aufwand | 372.300 | 417.700 | 340.000 |
| Betriebsergebnis | 198.000 | 228.000 | 205.000 |
| Auftragsstand zum 30.09. | 2.940.000 | 2.610.000 | |
| Mitarbeitende (Köpfe) | 48 | 47 | 48 |

Im dritten Quartal allein betrugen die Nettoerlöse 1.842.000. Das ist das stärkste Quartal seit Bestehen, getragen von der Schlussrechnung Kernstock und der vierten Teilrechnung Sonnleiten.
===
## 2. Sparten

| Sparte | Nettoerlöse | Deckungsbeitrag | in % der Erlöse | Vorjahr in % |
| Stahlbau und Hallenbau | 2.618.400 | 602.200 | 23,0 | 19,8 |
| Geländer, Stiegen, Balkone | 1.742.900 | 453.200 | 26,0 | 27,1 |
| Fassaden | 412.700 | 37.100 | 9,0 | 16,4 |
| Schlosserei und Barverkauf | 548.300 | 153.500 | 28,0 | 27,6 |
| Lohnbeschichtung | 71.200 | 12.100 | 17,0 | 15,9 |

!! Stahlbau und Hallenbau
Der Hallenzubau für Kernstock Logistik wurde mit 337.650 netto schlussgerechnet. Die Nachkalkulation zeigt einen Deckungsbeitrag von 27 %, vier Punkte über der Angebotskalkulation. Gründe: Die Träger wurden vor der Preiserhöhung im April bestellt, und die Montage war zwei Tage schneller als geplant. Der Fußgängersteg aus dem Vorjahr belastet die Sparte heuer mit 9.400 für die Sanierung der Handlaufstöße, gedeckt durch die Vorsorge im Abschluss 2023.

!! Geländer, Stiegen, Balkone
Die Wohnanlage Sonnleiten ist mit vier Teilrechnungen zu 96 % abgerechnet, es fehlen Schlussrechnung und Rücklässe. Der Deckungsbeitrag liegt mit 25 % im Plan. Die Fluchtstiege für das Landesklinikum läuft wegen der verschobenen Fundamente sechs Wochen hinter dem Terminplan, die Mehrkosten für die zweite Anfahrt des Krans sind als Nachtrag angemeldet.

!! Fassaden
Die Sparte hat heuer erst einen größeren Auftrag, den Pavillon für das Weingut Tschermonegg. Die Auslastung der beiden Fassadenmonteure lag von Jänner bis Juni bei 54 %, sie wurden bei den Balkonen eingesetzt. Für 2025 liegen zwei Anfragen von Architekten vor. Wenn bis Jahresende kein zweiter Auftrag kommt, schlagen wir vor, Fassaden nur noch zusammen mit Stahlbauaufträgen anzubieten und die eigene Sparte in der Kalkulation aufzulösen.
===
## 3. Entwicklung der Aufwendungen

!! Material
Stahl und Halbzeug kosteten in neun Monaten 1.598.700, um 6,4 % mehr als im Vorjahr bei 14 % mehr Stahlbauumsatz. Der Durchschnittspreis für Träger lag im Jahresverlauf zwischen 1,31 und 1,44 je Kilogramm. Mit dem Stahlhandel wurde im September für das vierte Quartal ein Fixpreis für 60 Tonnen Formrohr vereinbart. Die Verzinkung ist um 14 % teurer geworden, weil der Hallenzubau und die Fluchtstiege zur Gänze verzinkt wurden. Bei Glas hängt alles am Pavillon, die Schlussrechnung des Glasers ist im September gekommen.

!! Personal
Der Personalaufwand stieg um 6,0 %. Davon entfallen 4,8 Punkte auf die Erhöhung laut Kollektivvertrag, der Rest auf Überstunden bei der Montage im Mai und Juni und auf die Übernahme eines Lehrlings als Facharbeiter. Die Überstunden wurden zu zwei Dritteln ausbezahlt und zu einem Drittel als Zeitausgleich gutgeschrieben. Krankenstände lagen mit 3,6 % der Sollstunden unter dem Vorjahr.

!! Energie
Strom und Gas kosteten 96.800 nach 118.400 im Vorjahr. Der neue Stromliefervertrag seit Jänner bringt rund 15.000, die Photovoltaikanlage ist seit 12. August in Betrieb und hat bis Ende September 21.400 Kilowattstunden erzeugt, von denen wir 83 % selbst verbraucht haben. Die Leistungsspitze ist weiter ein Thema: Im März waren es 104 Kilowatt, weil Laser, Einbrennofen und zwei Kompressoren gleichzeitig angelaufen sind. Seit Mai startet der Ofen in der Bahnhofstraße zeitversetzt, die Spitze im Werk lag seither nie über 92 Kilowatt.

!! Fremdleistungen Montage und Kran
Dieser Posten ist um 35 % auf 164.200 gestiegen. Rund die Hälfte des Zuwachses erklärt sich durch den Mobilkran und die Leihmonteure beim Hallenzubau und war kalkuliert. Die andere Hälfte sind Leihmonteure bei den Balkonen, weil eigene Leute an der Fluchtstiege gebunden waren. Für 2025 sollten wir entweder zwei Monteure einstellen oder die Termine der Wohnbauträger weniger eng zusagen.

!! Beratung
Der Rechts- und Beratungsaufwand ist um 8.600 höher, das sind die Vertretung bei der Abgabenprüfung und die Vertragsprüfung für die Photovoltaikanlage. Beides ist einmalig.
===
## 4. Kostenstellen im Einzelnen

!! Kostenstelle 430: Pulverbeschichtung Bahnhofstraße
Die Anlage war von Jänner bis September an 109 von 188 Arbeitstagen in Betrieb, das sind 58 %. Den Kosten von 211.300 (Miete 34.560, Abschreibung Kabine und Ofen 17.590, Gas 28.400, Pulver und Chemie 78.900, zwei Beschichter 51.850) stehen intern verrechnete Leistungen von 101.900 und Erlöse aus Lohnbeschichtung von 71.200 gegenüber. Es bleibt eine Unterdeckung von 38.200.

Die Ursache liegt nicht in der Anlage, sondern in der Art der Aufträge. Die beiden größten Projekte des Jahres, Hallenzubau und Fluchtstiege, werden feuerverzinkt ausgeliefert und brauchen kein Pulver. Beschichtet wurden fast nur die Geländer für Sonnleiten und Kleinaufträge der Schlosserei. Miete, Abschreibung und ein Teil der Löhne laufen aber unabhängig von der Menge weiter, und der Ofen braucht für wenige Teile fast gleich viel Gas wie für eine volle Charge. Dazu kam die Reklamation wegen des Farbtons beim Pulver im April, die acht Geländerfelder ein zweites Mal durch die Anlage geschickt hat.

Vorschlag: Erstens nur noch an zwei festen Tagen je Woche beschichten, Dienstag und Donnerstag, und die Teile dafür sammeln. Zweitens die Lohnbeschichtung für fremde Schlossereien und Tischler aktiv anbieten; die Anfrage der Tischlerei aus Lindenegg haben wir wegen der offenen Rechnung vorerst abgelehnt. Drittens den verrechneten Satz je Quadratmeter von 14,50 auf 16,00 anheben, er wurde seit 2021 nicht angepasst. Ziel für 2025 ist eine Auslastung von 70 % und eine ausgeglichene Kostenstelle.

!! Kostenstelle 410: Laser und Zuschnitt
Die Laserschneidanlage lief 1.412 Stunden, um 6 % mehr als im Vorjahr. Der Stundensatz deckt die Kosten mit 104 %. Die neue Bandsäge hat den Engpass beim Trägerzuschnitt beseitigt, die Wartezeit vor der Säge ist von durchschnittlich zwei Tagen auf wenige Stunden gefallen. Die Lieferung war nicht reibungslos, die Kühlmittelpumpe kam beschädigt an und wurde vom Hersteller ersetzt.

!! Kostenstelle 510: Fuhrpark
Die Kosten liegen mit 98.600 um 5,9 % über dem Vorjahr. Der Lkw mit Ladekran hatte im Juli einen Getriebeschaden (Reparatur 7.800). Diesel war im Schnitt um 4 % billiger. Der zweite Pritschenwagen ist mit 212.000 Kilometern am Ende, ein Ersatz ist für das Frühjahr vorgemerkt.
===
## 5. Liquidität und Forderungen
Am 30.09. stand das Kommerzkonto mit 61.000 im Haben, die Termineinlage von 150.000 wird am 08.10. fällig. Der Rahmen wurde im dritten Quartal an elf Tagen beansprucht, höchstens mit 84.000. Die wöchentliche Vorschau wird von der kaufmännischen Leitung fortgeschrieben und der Bank vierteljährlich gezeigt. Vorschlag zur Termineinlage: 100.000 davon nicht neu binden.

Die offenen Forderungen betrugen zum Stichtag 269.100. Davon sind 95 % jünger als 30 Tage. Zwei Posten sind älter als 90 Tage: die Tischlerei mit dem Ratenplan, die pünktlich zahlt, und die insolvente Schlosserei, für die wir die volle Wertberichtigung von 2.430 netto gebildet haben. Die Forderungslaufzeit liegt bei 41 Tagen.

Der Investitionskredit ist seit Juni voll ausgenützt, die erste Rate wurde am 30.09. bezahlt. Der Zinssatz ist seit Juli um 0,18 Punkte gesunken. Die Finanzkennzahlen der Bank werden wir zum Jahresende nach heutigem Stand mit einer Eigenkapitalquote von rund 28 % klar einhalten.

## 6. Investitionen
Vom Investitionsplan über 380.000 sind 371.200 abgerechnet. Offen sind die Restarbeiten an den Sozialräumen. Die Förderung für die Photovoltaikanlage von rund 19.000 ist zugesagt, aber noch nicht ausbezahlt. Für 2025 sind bisher angemeldet: Ersatz Pritschenwagen (rund 45.000), ein zweiter Schweißplatz mit Absaugarm (18.000), Software für die Zeiterfassung auf der Baustelle (12.000).

## 7. Ausblick auf das vierte Quartal
Wir erwarten Nettoerlöse von rund 1.650.000 und damit einen Jahresumsatz von etwa 7,0 Millionen. Das liegt unter dem Vorjahr, weil der Pavillon erst im Jänner schlussgerechnet wird und das Vordach samt Pylon für das Autohaus Pichlmaier ins neue Jahr gerutscht ist. Das Betriebsergebnis sollte bei 250.000 landen, wenn die Montage am Klinikum ohne weitere Verzögerung läuft.

## 8. Anträge an den Führungskreis
1. Beschichtungstage und neuer Verrechnungssatz für die Kostenstelle 430 ab 1. Jänner 2025.
2. Entscheidung über die Fassadensparte in der Sitzung im Jänner, bis dahin Angebote wie bisher.
3. Einstellung von zwei Monteuren, Ausschreibung im November.
4. Von der fälligen Termineinlage 100.000 auf dem Kommerzkonto belassen, 50.000 für drei Monate neu binden.
""", fusszeile="Achleitner Metallbau GmbH · Bericht III. Quartal 2024 · vertraulich")

dok(ORG + "Kontierungshilfe_2024.docx", "docx", """
# Kontierungshilfe 2024

Für alle, die Rechnungen sachlich prüfen und das Konto am Beleg vermerken. Stand 15.01.2024, Petra Kaltenegger. Wer zweifelt, schreibt nur Projekt oder Kostenstelle dazu, das Konto ergänzt die Buchhaltung.

## Material und Fremdleistungen (Klasse 5)
| Konto | Bezeichnung | Was kommt hinein |
| 5000 | Stahl und Halbzeug | Träger, Formrohre, Bleche, Flach- und Rundstahl, Edelstahl, Gitterroste, Zuschnitt und Fracht des Stahlhändlers |
| 5100 | Fremdleistung Verzinkung | Feuerverzinken, Duplex, Transport zur und von der Verzinkerei |
| 5200 | Glas und Fassadenelemente | Verglasungen, Paneele, Dichtprofile, Glashalter |
| 5300 | Pulver, Lacke, Vorbehandlung | Pulverlack, Nasslack, Verdünnung, Entfettung, Abdeckmaterial für die Beschichtung |
| 5400 | Verbindungsmittel, Kleinmaterial, Werkzeug | Schrauben, Dübel, Anker, Trenn- und Schleifscheiben, Bohrer, Handwerkzeug bis 1.000 EUR |
| 5410 | Persönliche Schutzausrüstung und Arbeitskleidung | alles, was Werkstatt und Montage am Körper tragen: vom Kopf bis zu den Füßen, auch Schweißerschirme, Gehörschutz, Auffanggurte und deren Prüfung |
| 5500 | Gase und Schweißzusätze | Argon, Mischgas, Sauerstoff, Acetylen, Draht, Elektroden, Flaschenmiete |
| 5800 | Fremdleistungen Montage und Kran | Leihmonteure, Subunternehmer, Mobilkran, Arbeitsbühnen, Gerüst |

## Betrieb und Verwaltung (Klasse 7)
| Konto | Bezeichnung | Was kommt hinein |
| 7200 | Instandhaltung, Reinigung | Reparaturen an Maschinen und Gebäuden, Wartungsverträge, Reinigungsmittel, Erste-Hilfe-Material |
| 7250 | Strom und Gas | Energie für Werk und Bahnhofstraße, nicht: Gase zum Schweißen (5500) |
| 7320 | Fuhrpark | Treibstoff, Service, Reifen, Maut, Vignetten, Autowäsche |
| 7340 | Reise- und Fahrtspesen | Parkgebühren, Bahn, Nächtigung; Diäten laufen über den Lohn |
| 7380 | Post und Telefon | Porto, Paketdienste, Mobilfunk, Internet |
| 7400 | Miete Lager Bahnhofstraße | nur die Miete laut Vertrag, Betriebskosten auf 7410 |
| 7600 | Büromaterial | Papier, Toner, Ordner, Schreibwaren |
| 7650 | Bewirtung von Geschäftsfreunden | immer mit Anlass und Namen am Beleg; zur Hälfte nicht abzugsfähig, das trennt die Buchhaltung |
| 7690 | Freiwilliger Sozialaufwand | Jause, Getränke, Feiern der Belegschaft, Geschenke und Blumen für Mitarbeitende |
| 7700 | Versicherungen | Prämien aller Sparten außer Kfz (7320) |
| 7750 | Rechts- und Beratungsaufwand | Steuerberatung, Rechtsanwalt, Notar, Gutachten |
| 7780 | Spenden und Mitgliedsbeiträge | Vereine, Feuerwehr, Kammerumlage |
| 7790 | Kassadifferenzen, Sonstiges | nur nach Rücksprache |

## Häufige Fehler
Werkzeug über 1.000 EUR ist kein Aufwand, sondern eine Anlage: vor dem Buchen in der Buchhaltung melden. Trinkgelder ohne Beleg brauchen einen Eigenbeleg. Baumarktbons bitte sofort abgeben, das Thermopapier verblasst. Bei Rechnungen aus dem Ausland immer dazuschreiben, wofür die Ware ist, damit die Umsatzsteuer richtig behandelt wird.
""", autor="Petra Kaltenegger")

dok(ORG + "Dokument5.docx", "docx", """
# Jour fixe Buchhaltung und kaufmännische Leitung

Datum: Donnerstag, 11.07.2024, 8:00 bis 9:10 Uhr, Büro SAR
Anwesend: Mag. Sabine Achleitner-Roth, Petra Kaltenegger, Monika Stradner, Dominik Pölzl (zu Punkt 2), Jürgen Feldhofer (zu Punkt 3)
Protokoll: Petra Kaltenegger

## 1. Monatsabschluss Juni
Juni ist seit 09.07. fertig gebucht. Die Bank ist abgestimmt, in der Kassa gab es eine Differenz von 2,40 EUR, ausgebucht. Offen ist die Abgrenzung des Urlaubszuschusses, die Zahlen kommen von Monika bis Freitag. Die Umsatzsteuervoranmeldung für Mai ist eingebracht.

## 2. Eingangsrechnungen nur noch elektronisch
Derzeit kommen etwa 60 % der Rechnungen auf Papier, werden gestempelt, gescannt und händisch herumgetragen. Im Juni sind dadurch bei drei Rechnungen die Skontofristen verstrichen (zusammen 412 EUR).
Beschluss: Ab 1. September 2024 nehmen wir Rechnungen von Kreditoren ausschließlich als PDF an das Postfach rechnung@achleitner-metallbau.example an. Papier wird ab diesem Tag mit einem Hinweisblatt zurückgesandt, ausgenommen Kassenbons und Behördenpost. Petra verständigt bis Ende Juli alle aktiven Kreditoren mit einem Rundschreiben, Jürgen nimmt den Satz in die Bestellvorlage auf. Dominik richtet das Postfach ein und sorgt dafür, dass die PDF automatisch im Ordner des laufenden Monats landen. Die sachliche Prüfung läuft dann über einen Umlauf am Bildschirm statt über die Mappe.
Monika merkt an, dass Honorarnoten der Fahrschule und des Arbeitsmediziners bisher immer per Post kommen. Sie ruft dort an.

## 3. Strittiger Posten Lackwerk
Auf die Antwort vom 11.06. hat das Lackwerk noch nicht reagiert, die zwölf Kartons stehen weiter in der Bahnhofstraße. Jürgen telefoniert nächste Woche mit dem Verkaufsleiter. Bis dahin bleibt der Posten gesperrt. Neue Bestellungen laufen normal weiter.

## 4. Überfällige Debitoren
Die Tischlerei Ranftl hat die erste Rate pünktlich bezahlt. Landesklinikum: zweite Abschlagsrechnung ist eingegangen. Hausverwaltung Kollmann: Reparatur des Tiefgaragentors wird Ende Juli verrechnet, bitte gleich mit Fotos, dort wird gern gestritten.

## 5. Sonstiges
Urlaub Petra von 05.08. bis 16.08., Vertretung Buchungen SAR, Kassa Roswitha. Die Zahlläufe in dieser Zeit zeichnen SAR und Gerhard. Nächster Jour fixe: 08.08. entfällt, daher 22.08.2024.
""", autor="Petra Kaltenegger", nn=True)

dok(ORG + "Inventuranweisung_2024.docx", "docx", """
# Inventuranweisung 2024

Gilt für die körperliche Bestandsaufnahme der Vorräte zum Stichtag 31.12.2024. Herausgegeben von der kaufmännischen Leitung am 25.11.2024.

## 1. Termine
Aufnahme am Freitag, 27.12., und Montag, 30.12.2024, jeweils 7:00 bis etwa 14:00 Uhr. An beiden Tagen wird nicht produziert und nichts ausgeliefert. Warenannahme nur am 30.12. vormittags durch den Einkauf, angelieferte Ware wird getrennt gelagert und mit einem roten Zettel als nicht gezählt markiert. Die letzte Lieferscheinnummer vor der Inventur und die erste danach werden festgehalten.

## 2. Inventurleitung und Zählteams
Inventurleiterin ist Mag. Sabine Achleitner-Roth, Stellvertreter Elvir Hodžić. Jedes Zählteam besteht aus zwei Personen: eine zählt, misst oder wiegt, die andere schreibt. Wer das Lager das Jahr über verwaltet, schreibt nicht für das eigene Lager.

| Bereich | Zählteam | Hinweis |
| Stahllager Halle 2, Langgut | Hodžić, Ferstl | nach Profil und Güte, Längen messen, Restlängen unter 1 m als Schrott |
| Stahllager Halle 2, Bleche | Gschier, Leihkraft | Tafeln zählen, Anschnitte mit Maßen |
| Edelstahl und Aluminium | Wurzinger, Zmugg | getrennt nach Werkstoff, Zeugnisnummer notieren |
| Kleinteilelager, Schrauben und Anker | Feldhofer, Temmel | volle Packungen zählen, Anbrüche schätzen |
| Gase und Schweißzusätze | Zmugg, Pölzl | Flaschen laut Bestandsliste des Lieferanten, Draht nach Spulen |
| Pulver und Chemie, Bahnhofstraße | Prettenthaler, Beschichter | Kartons wiegen, Ablaufdatum notieren |
| Unfertige Aufträge in Werkstatt und Hof | Lesjak, Prettenthaler | je Projekt: Fertigungsgrad in Prozent, Fotos |

## 3. Durchführung
Gezählt wird Regal für Regal von links oben nach rechts unten. Jeder gezählte Lagerplatz bekommt einen grünen Punkt. Die Zähllisten sind vornummeriert und werden mit Kugelschreiber ausgefüllt. Korrekturen werden durchgestrichen und abgezeichnet, nicht überschrieben. Leere Zeilen werden entwertet. Beide im Team unterschreiben jede Liste. Es gibt keine Listen mit Sollbeständen, gezählt wird blind.

## 4. Bewertung und Auswertung
Die Buchhaltung bewertet mit dem gleitenden Durchschnittspreis. Material ohne Bewegung seit mehr als zwei Jahren und Restlängen ohne absehbare Verwendung werden in einer eigenen Spalte gekennzeichnet und mit 40 % Abschlag bewertet. Abweichungen zum Buchbestand von mehr als 5 % je Artikelgruppe werden am 02.01. nachgezählt. Die Stichprobe der Inventurleitung umfasst mindestens 20 Positionen.

## 5. Abgabe
Alle Listen, auch verdorbene, gehen bis 30.12., 15:00 Uhr, an Petra Kaltenegger. Die Reinschrift ist bis 17.01.2025 fertig und geht mit den Originallisten an die Steuerberatung.
""", autor="Sabine Achleitner-Roth")

# --- Fragen -----------------------------------------------------------------------------
FRAGEN = [
    # wortgleich
    ("Haftrücklassgarantie Fußgängersteg Forstbach Gemeinde", "Bank/Garantien/Haftruecklassgarantie_G-2024-0117.pdf", "wortgleich"),
    ("Feuerverzinken Stahlkonstruktion Stützen und Binder Zinkpreiszuschlag", ER + "Verzinkerei_Obersteier_VO-2024-1188.pdf", "wortgleich"),
    ("Inventuranweisung Zählteams Stichtag", ORG + "Inventuranweisung_2024.docx", "wortgleich"),
    ("Anlagenverzeichnis Restbuchwert Pulverkabine", "Buchhaltung/Abschluss/Anlagenverzeichnis_2024_vorlaeufig.xlsx", "wortgleich"),
    ("Vorauszahlungsbescheid Körperschaftsteuer 2024", "Steuer/Bescheide/scan_0066.pdf", "wortgleich"),
    ("Honorarnote Steuerberatung Jahresabschluss 2023 Außenprüfung", "Steuer/Schriftverkehr/Url_Honorarnote_HN-2024-0412.pdf", "wortgleich"),
    # nummer
    ("AR-2024-0171", AR + "AR-2024-0171_Kernstock_Schlussrechnung.pdf", "nummer"),
    ("Gutschrift GS-24-0098", ER + "Stahlhandel/Stahlhandel_Murtal_Gutschrift_Verbandsrohre.pdf", "nummer"),
    ("Mandat EM-300418-01", "Bank/scan_0019.pdf", "nummer"),
    ("R2405518", ER + "doc04418.pdf", "nummer"),
    # tippfehler
    ("rechnug kranverleih hodl mobilkran 60t", ER + "IMG_2217.jpg", "tippfehler"),
    ("op liste kreditorn offene lieferantenrechn sept", "Buchhaltung/Offene_Posten/Tabelle1.xlsx", "tippfehler"),
    ("volksbnk schreiben neuer zinsatz ab juli", "Bank/Kredite/Volksbank_Schreiben_2024-06-28.pdf", "tippfehler"),
    ("rechng kainz hv schraubn m20", ER + "scan_0122.pdf", "tippfehler"),
    # umschrieben
    ("Was haben wir mit dem säumigen Holzbetrieb übers Abstottern ausgemacht?", MAHN + "scan_0149.pdf", "umschrieben"),
    ("Wo ist der Wirtshauszettel vom Mittagessen mit den Leuten von der Wohnbaugesellschaft?", "Buchhaltung/Ablage/IMG_2291.jpg", "umschrieben"),
    ("Unter welcher Nummer verbuche ich Handschuhe, Helme und Schuhe mit Kappe?", ORG + "Kontierungshilfe_2024.docx", "umschrieben"),
    ("Geht sich das im Herbst mit dem Geld am Bankkonto aus oder rutschen wir ins Minus?", "Bank/Mappe2.xlsx", "umschrieben"),
    ("Seit wann darf die Lohnverrechnerin im Telebanking mitunterschreiben?", "Bank/Electronic_Banking_Verfueger_2024-09.txt", "umschrieben"),
    ("Wie viel mussten wir dem Glaser für die Scheiben vom Weinbauern im Voraus überweisen?", ER + "Glas_Lackner_AZ-24-0212.pdf", "umschrieben"),
    ("Ab wann sollen Lieferanten ihre Belege nur noch per Mail schicken?", ORG + "Dokument5.docx", "umschrieben"),
    ("Wer schuldet uns aktuell am längsten Geld?", "Buchhaltung/Offene_Posten/OP_Debitoren_2024-09-30.xlsx", "umschrieben"),
    ("Wo sind die Folien für den Termin mit unserem Kundenbetreuer vom Geldinstitut?", "Bank/Unbenannt.pptx", "umschrieben"),
    ("Was bringt es, wenn wir das überschüssige Geld ein halbes Jahr parken?", "Bank/neu (2).docx", "umschrieben"),
    # lang
    ("Wie viel ist 2023 für Reklamationen und Nachbesserungen bei Kunden reserviert worden?",
     "Steuer/Jahresabschluss/Jahresabschluss_2023_Achleitner_Metallbau.pdf", "lang"),
    ("Wie viel von den Gasthausbelegen hat uns der Fiskus gestrichen?", "Steuer/Aussenpruefung_2019-2021/scan_0412.pdf", "lang"),
    ("Wie viel Cash ist in der Handkasse maximal erlaubt?", ORG + "Arbeitsrichtlinie_Rechnungswesen_Fassung3.pdf", "lang"),
    ("Welcher Strafaufschlag droht, wenn wir beim Girokonto tiefer ins Minus rutschen als das Limit?",
     "Bank/Kredite/Kreditzusage_Volksbank_2024-02-06.pdf", "lang"),
    ("Wieso ist die Farbkabine im Außenlager ein Verlustbringer?", "Buchhaltung/Controlling/Quartalsbericht_2024_Q3.pdf", "lang"),
    # serie
    ("Welche Sammelrechnung vom Stahlhandel Murtal enthält die HEB-240-Träger für die Kernstock-Halle?",
     ER + "Stahlhandel/Stahlhandel_Murtal_RE_2024-03.pdf", "serie"),
    ("Stahlhandel Murtal Rechnung mit den Gitterroststufen für die Fluchtstiege im Klinikum",
     ER + "Stahlhandel/Stahlhandel_Murtal_RE_2024-05.pdf", "serie"),
    ("Auf welchem Kontoauszug ist die Auslandsüberweisung in Pfund an Brightforge abgebucht?", KTO + "Kontoauszug_2024_04.pdf", "serie"),
    ("Kontoauszug mit der Rückbuchung der Strom-Lastschrift von Energie Murfeld", KTO + "Kontoauszug_2024_02.pdf", "serie"),
    ("In welchem Monat 2024 ergab die Umsatzsteuervoranmeldung einen Überschuss statt einer Zahllast?", UVA + "UVA_2024-03.pdf", "serie"),
    ("In welchem Kassabuch steht die Spende an die Feuerwehr für das Maibaumfest?", KASSA + "Mappe1.xlsx", "serie"),
    ("Stromrechnung, bei der das Guthaben aus der Jahresabrechnung 2023 abgezogen wurde", ER + "Energie/scan_0131.pdf", "serie"),
    ("Teilrechnung Sonnleiten für Haus 3 mit den Absturzsicherungen für die bodentiefen Fenster",
     AR + "Raiffbau/AR-2024-0118_Raiffbau_Teilrechnung_3.pdf", "serie"),
    # fremdsprache
    ("Originalrechnung des englischen Herstellers für die Bandsäge mit Seriennummer", ER + "Brightforge/Brightforge_Invoice_Bandsaw.pdf", "fremdsprache"),
    ("Gutschrift aus England für die beim Transport beschädigte Kühlmittelpumpe", ER + "Brightforge/document(3).pdf", "fremdsprache"),
    ("Zahlungserinnerung von Brightforge wegen der unbezahlten Ersatzteilrechnung", ER + "Brightforge/scan_0158.pdf", "fremdsprache"),
]
