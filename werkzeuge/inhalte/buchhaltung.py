"""Buchhaltung: Eingangs- und Ausgangsrechnungen, Mahnwesen, Offene Posten.

Bewusst mehrere ähnliche Rechnungen derselben Lieferanten als Ablenker.
"""
from .basis import (BRANDNER, EMPF, FEICHTINGER, FUSS_LH, KRANEWITTER, LH, ORTNER, ROHRWERK, THERMOVENT,
                    absender, brief, dok, rechnung)

ER = "Buchhaltung/Eingangsrechnungen/2024/"
AR = "Buchhaltung/Ausgangsrechnungen/2024/"
POST = "Scans/Posteingang/"

# --- Eingangsrechnungen als Text-PDF ----------------------------------------
dok(ER + "RE-2024-03187_Elektro_Brandner.pdf", "pdf", rechnung(
    BRANDNER, "RE-2024-03187", "14.03.2024", [
        ("Mantelleitung NYM-J 3x1,5 mm², Ring 100 m", 6, "Ring", 68.40),
        ("Mantelleitung NYM-J 5x2,5 mm², Ring 50 m", 4, "Ring", 94.90),
        ("FI-Schutzschalter 40 A / 30 mA, 4-polig, Typ A", 8, "Stk", 42.50),
        ("Leitungsschutzschalter B16, 1-polig", 40, "Stk", 3.85),
        ("Aufputz-Feuchtraumverteiler 24 TE, IP65", 3, "Stk", 78.00),
    ], kundennr="10482", zeilen_kopf=["Lieferschein: LS-2024-02911 vom 12.03.2024", "Ihre Bestellung: Hr. Wimmer, telefonisch"],
    schluss=["Zahlbar innerhalb von 30 Tagen netto oder innerhalb von 10 Tagen mit 2 % Skonto.",
             "Wir danken für Ihren Auftrag."]), fusszeile=BRANDNER["fuss"])

dok(ER + "Rechnung_240611.pdf", "pdf", rechnung(
    BRANDNER, "RE-2024-06644", "11.06.2024", [
        ("Wallbox 11 kW mit Lastmanagement und RFID", 2, "Stk", 689.00),
        ("Ladekabel Typ 2, 7,5 m, 3-phasig", 2, "Stk", 139.00),
        ("Erdkabel NYY-J 5x6 mm²", 60, "m", 7.95),
        ("Montagesäule Edelstahl für Wallbox", 2, "Stk", 215.00),
    ], kundennr="10482", zeilen_kopf=["Lieferschein: LS-2024-06120 vom 07.06.2024", "Kommission: Parkplatz Kreuzmayr"],
    schluss=["Zahlbar innerhalb von 30 Tagen netto oder innerhalb von 10 Tagen mit 2 % Skonto.",
             "Wir danken für Ihren Auftrag."]), fusszeile=BRANDNER["fuss"])

dok(ER + "Ortner_Pichl_2024-02.pdf", "pdf", rechnung(
    ORTNER, "58211", "22.02.2024", [
        ("Wand-WC spülrandlos, weiß, inkl. Sitz mit Absenkautomatik", 2, "Stk", 289.00),
        ("Waschtisch 80 cm mit Unterschrank, Dekor Eiche hell", 1, "Stk", 742.00),
        ("Duschwanne Mineralguss 120 x 90 cm, superflach", 1, "Stk", 498.00),
        ("Thermostat-Brausearmatur Aufputz, verchromt", 1, "Stk", 316.00),
        ("Vorwandelement für Wand-WC, Bauhöhe 112 cm", 2, "Stk", 187.50),
    ], kundennr="K-20917", zeilen_kopf=["Kommission: Wiesinger", "Zustellung: 21.02.2024 mit eigenem Lkw"],
    schluss=["Zahlungsziel: 21 Tage netto. Bei Zahlung innerhalb von 8 Tagen gewähren wir 3 % Skonto.",
             "Reklamationen bitte innerhalb von 8 Tagen nach Erhalt der Ware."]), fusszeile=ORTNER["fuss"], schrift="serif")

dok(ER + "doc03394.pdf", "pdf", rechnung(
    THERMOVENT, "TV-R-24-10977", "08.05.2024", [
        ("Luft/Wasser-Wärmepumpe AeroTherm 12, Nennleistung 12 kW, Außenaufstellung", 1, "Stk", 9480.00),
        ("Hydraulikmodul HM-300 mit Pufferspeicher 300 l", 1, "Stk", 2150.00),
        ("Regelung ClimaControl Touch mit Fernzugriff", 1, "Stk", 640.00),
        ("Schwingungsdämpfer-Set für Betonsockel", 1, "Set", 118.00),
        ("Fracht per Spedition, frei Baustelle", 1, "pausch.", 185.00),
    ], kundennr="AT-30114", zeilen_kopf=["Auftragsbestätigung: TV-AB-24-08810", "Kommission: Kindergarten Oberweidach",
                                        "Seriennummer Außengerät: AT12-2404-00917"],
    schluss=["Zahlbar bis 07.06.2024 ohne Abzug.",
             "Die Garantiezeit beginnt mit der Registrierung der Inbetriebnahme im Partnerportal."]),
    fusszeile=THERMOVENT["fuss"], nn=True)

dok(ER + "doc03412.pdf", "pdf", rechnung(
    ROHRWERK, "RS-240318-07", "18.03.2024", [
        ("Kupferrohr 22 x 1,0 mm, Stange 5 m, hart", 40, "Stg", 38.20),
        ("Kupferrohr 28 x 1,5 mm, Stange 5 m, hart", 20, "Stg", 61.50),
        ("Pressfitting Kupfer, Bogen 90°, 22 mm", 120, "Stk", 3.10),
        ("Pressfitting Kupfer, T-Stück 28 mm", 60, "Stk", 7.40),
        ("Rohrschelle mit Gummieinlage 20-23 mm, Pkg. zu 100 Stk", 3, "Pkg", 46.00),
    ], kundennr="2207", zeilen_kopf=["Lieferschein: 87904", "Kommission: Birkenweg Haus A"],
    schluss=["Zahlbar innerhalb von 30 Tagen netto, bei Zahlung binnen 8 Tagen 3 % Skonto.",
             "Metallzuschläge sind in den Einzelpreisen enthalten."]), fusszeile=ROHRWERK["fuss"], nn=True)

# --- Eingangsrechnungen als Scan --------------------------------------------
dok(POST + "scan_20240312_0007.pdf", "scan", rechnung(
    ORTNER, "58467", "08.03.2024", [
        ("Flachheizkörper Typ 22, 600 x 1000 mm, weiß", 12, "Stk", 96.50),
        ("Flachheizkörper Typ 22, 600 x 1400 mm, weiß", 6, "Stk", 128.00),
        ("Thermostatventil-Set Eckform 1/2 Zoll mit Fühlerkopf", 18, "Set", 21.90),
        ("Heizkörper-Montageset mit Bohrkonsolen", 18, "Set", 6.40),
    ], kundennr="K-20917", zeilen_kopf=["Kommission: Birkenweg Haus B", "Zustellung: 07.03.2024 auf die Baustelle"],
    schluss=["Zahlungsziel: 21 Tage netto. Bei Zahlung innerhalb von 8 Tagen gewähren wir 3 % Skonto.",
             "Reklamationen bitte innerhalb von 8 Tagen nach Erhalt der Ware."]),
    fusszeile=ORTNER["fuss"], schrift="serif", stempel="EINGELANGT|12. März 2024|Lindmoser Haustechnik", nn=True)

dok(POST + "scan_20240419_0002.pdf", "scan", rechnung(
    KRANEWITTER, "2024-1182", "17.04.2024", [
        ("Kopierpapier A4, 80 g, weiß, Karton zu 5 x 500 Blatt", 6, "Kart.", 24.90),
        ("Toner schwarz für Laserdrucker LP-4200, ca. 6.000 Seiten", 2, "Stk", 89.00),
        ("Ordner A4, Rückenbreite 8 cm, grau, Packung zu 20 Stk", 2, "Pkg", 39.80),
        ("Whiteboard-Marker, 4 Farben sortiert", 3, "Set", 7.90),
    ], schluss=["Betrag dankend bar erhalten am 17.04.2024.", "Rosa Kranewitter"]),
    fusszeile=KRANEWITTER["fuss"], stempel="BEZAHLT|17. April 2024", stempel_pos=(0.12, 0.62), nn=True)

dok(POST + "scan_20240503_0011.pdf", "scan", rechnung(
    ROHRWERK, "RS-240429-12", "29.04.2024", [
        ("Edelstahlrohr 1.4401, 35 x 1,5 mm, Stange 6 m", 24, "Stg", 84.60),
        ("Edelstahl-Pressfitting, Muffe 35 mm", 80, "Stk", 9.20),
        ("Absperrkugelhahn DN 32 mit Pressanschluss", 16, "Stk", 38.50),
    ], kundennr="2207", zeilen_kopf=["Lieferschein: 88102", "Kommission: Birkenweg Technikzentrale"],
    schluss=["Zahlbar innerhalb von 30 Tagen netto, bei Zahlung binnen 8 Tagen 3 % Skonto.",
             "Metallzuschläge sind in den Einzelpreisen enthalten."]),
    fusszeile=ROHRWERK["fuss"], stempel="EINGELANGT|3. Mai 2024|Lindmoser Haustechnik", nn=True)

dok(POST + "scan_20240822_0004.pdf", "scan", rechnung(
    FEICHTINGER, "W-24-3391", "20.08.2024", [
        ("Jahresservice laut Herstellervorgabe, Arbeitszeit", 2.4, "h", 118.00),
        ("Motoröl 5W-30 Longlife", 7.5, "l", 16.80),
        ("Filtersatz: Öl-, Luft- und Innenraumfilter", 1, "Satz", 86.40),
        ("Bremsscheiben und Bremsbeläge Vorderachse", 1, "Satz", 312.00),
        ("Bremsen erneuern, Arbeitszeit", 1.6, "h", 118.00),
        ("Begutachtung nach § 57a inkl. Plakette", 1, "pausch.", 62.50),
    ], zeilen_kopf=["Kennzeichen: TF-482 KT", "Kilometerstand: 61.240", "Annahme: 19.08.2024, Hr. Reisinger"],
    schluss=["Hinweis des Mechanikers: Reifen hinten bei 3 mm Profil, Tausch vor dem Winter empfohlen.",
             "Zahlbar innerhalb von 14 Tagen ohne Abzug."]),
    fusszeile=FEICHTINGER["fuss"], schrift="sans", stempel="EINGELANGT|22. Aug. 2024|Lindmoser Haustechnik", nn=True)

dok(POST + "scan_20241004_0001.pdf", "scan", rechnung(
    THERMOVENT, "TV-G-24-00412", "01.10.2024", [
        ("Rücknahme Pufferspeicher 300 l aus Hydraulikmodul HM-300, undichte Schweißnaht am Anschlussstutzen", 1, "Stk", 1120.00),
    ], art="Gutschrift", nummer_wort="Gutschriftsnummer", kundennr="AT-30114",
    zeilen_kopf=["Bezug: Rechnung TV-R-24-10977", "Reklamation: RMA-24-0613"],
    vortext="Für die von Ihnen am 19.09.2024 zurückgesandte Ware schreiben wir Ihnen folgenden Betrag gut:",
    schluss=["Der Betrag wird mit Ihrer nächsten Bestellung verrechnet oder auf Wunsch überwiesen.",
             "Der Ersatzspeicher wurde am 26.09.2024 kostenfrei nachgeliefert."]),
    fusszeile=THERMOVENT["fuss"], stempel="EINGELANGT|4. Okt. 2024|Lindmoser Haustechnik", nn=True)

ENERGIE = absender("Energie Hausruck AG", "Kundenservice Gewerbe", "Kraftwerkstraße 1, 4840 Vöcklabruck",
                   "Serviceline 0800 555 310",
                   fuss="Energie Hausruck AG · FN 332211 e · UID ATU22110099 · IBAN AT55 9999 7000 0600 9911")
dok(POST + "scan_20240115_0003.pdf", "scan", "\n".join(ENERGIE["kopf"] + [""] + EMPF + [
    "", ">> Kundennummer: 4400-718203", ">> Zählpunkt: AT0039990000000000000004718203", ">> Vöcklabruck, 11.01.2024", "",
    "# Jahresabrechnung Strom 2023", "",
    "Verbrauchsstelle: Gewerbepark 14, 4633 Oberweidach (Büro und Schauraum)",
    "Abrechnungszeitraum: 01.01.2023 bis 31.12.2023", "",
    "| Position | Menge | Preis | Betrag EUR |",
    "| Verbrauch Hochtarif | 27.310 kWh | 18,90 ct/kWh | 5.161,59 |",
    "| Verbrauch Niedertarif | 11.150 kWh | 15,40 ct/kWh | 1.717,10 |",
    "| Grundpauschale | 12 Monate | 4,50 EUR | 54,00 |",
    "| Netznutzung und Netzverlust | 38.460 kWh | | 1.038,42 |",
    "| Abgaben und Zuschläge | | | 230,70 |",
    "", ">> Summe netto: 8.201,81 EUR", ">> 20 % USt: 1.640,36 EUR", ">> Jahresbetrag brutto: 9.842,17 EUR",
    ">> bereits bezahlte Teilbeträge: - 9.000,00 EUR", ">> Nachzahlung: 842,17 EUR", "",
    "Die Nachzahlung buchen wir am 29.01.2024 von Ihrem Konto ab.",
    "Ihr neuer monatlicher Teilbetrag ab Februar 2024 beträgt 830,00 EUR.",
    "Ihr Gesamtverbrauch lag mit 38.460 kWh um 6,2 % über dem Vorjahr (36.215 kWh)."]),
    fusszeile=ENERGIE["fuss"], stempel="EINGELANGT|15. Jän. 2024|Lindmoser Haustechnik", nn=True)

dok(POST + "scan_20240628_0005.pdf", "scan", brief(
    ROHRWERK, EMPF, "Grünburg, 26.06.2024", "Mahnung: Rechnung RS-240429-12 vom 29.04.2024",
    ["Sehr geehrte Damen und Herren,",
     "trotz unserer Erinnerung vom 07.06.2024 ist der Betrag aus der oben genannten Rechnung bis heute nicht auf unserem Konto eingegangen. Die Rechnung war am 29.05.2024 zur Zahlung fällig.",
     "Offener Rechnungsbetrag: 4.058,88 EUR",
     "Mahngebühr: 15,00 EUR",
     "Gesamtforderung: 4.073,88 EUR",
     "Wir ersuchen Sie, die Gesamtforderung bis spätestens 05.07.2024 zu begleichen. Sollte bis dahin kein Zahlungseingang erfolgen, sehen wir uns gezwungen, eine Liefersperre zu verhängen und offene Bestellungen nur mehr gegen Vorauskasse auszuführen. Das betrifft auch die für Kalenderwoche 28 avisierte Sendung für Ihr Bauvorhaben Birkenweg.",
     "Sollte sich Ihre Zahlung mit diesem Schreiben überschnitten haben, betrachten Sie es bitte als gegenstandslos."],
    "Mit freundlichen Grüßen\nRohrwerk Steyrtal GmbH\nDebitorenbuchhaltung, Monika Zehetner", zeichen=["Kundennummer: 2207"]),
    fusszeile=ROHRWERK["fuss"], stempel="EINGELANGT|28. Juni 2024|Lindmoser Haustechnik", nn=True)

STB = absender("Mag. Katzlinger Steuerberatung", "Wirtschaftstreuhänder", "Stadtplatz 19, 4633 Oberweidach",
               "Tel. 07243 555 47 · kanzlei@katzlinger-stb.example")
dok(POST + "scan_20240318_0002.pdf", "scan", brief(
    STB, EMPF + ["z. Hd. Frau Sabine Achleitner"], "Oberweidach, 14.03.2024", "Unterlagen für den Jahresabschluss 2023",
    ["Sehr geehrte Frau Achleitner,",
     "für die Erstellung des Jahresabschlusses zum 31.12.2023 und der Steuererklärungen benötigen wir von Ihnen bis spätestens 30.04.2024 folgende Unterlagen:",
     "1. Inventurliste des Lagers zum Bilanzstichtag mit Bewertung",
     "2. Aufstellung der halbfertigen Arbeiten je Baustelle",
     "3. Offene-Posten-Listen der Kunden und Lieferanten zum 31.12.2023",
     "4. Kassabuch und Bankauszüge Dezember 2023 und Jänner 2024",
     "5. Kopien neuer Leasing-, Kredit- und Mietverträge",
     "6. Liste der Anlagenzugänge und -abgänge mit Belegen",
     "7. Aufstellung nicht verbrauchter Urlaube und Zeitguthaben je Dienstnehmer",
     "Als Termin für die Bilanzbesprechung mit Herrn Lindmoser haben wir Donnerstag, 16.05.2024, 10:00 Uhr in unserer Kanzlei vorgemerkt. Die Einreichfrist beim Finanzamt läuft über unsere Quote bis 31.03.2025, das Firmenbuch verlangt den Abschluss jedoch bis 30.09.2024.",
     "Für Rückfragen steht Ihnen Frau Edlmayr unter der Durchwahl 14 zur Verfügung."],
    "Mit freundlichen Grüßen\nMag. Robert Katzlinger"), schrift="serif",
    stempel="EINGELANGT|18. März 2024|Lindmoser Haustechnik", nn=True)

# --- Ausgangsrechnungen und Mahnwesen (eigener Briefkopf) -------------------
WIESINGER = ["Familie", "Karin und Johann Wiesinger", "Obstgartenweg 7", "4633 Oberweidach"]
KREUZMAYR = ["Gasthof Zur Linde", "Franz Kreuzmayr e.U.", "Kirchenplatz 2", "4634 Thalberg an der Traun"]
HOLZINGER = ["Bäckerei Holzinger GmbH", "z. Hd. Herrn Paul Holzinger", "Marktplatz 11", "4633 Oberweidach"]

dok(AR + "AR-2024-0112_Wiesinger.pdf", "pdf", rechnung(
    LH, "AR-2024-0112", "17.04.2024", [
        ("Demontage und Entsorgung des Altbades", 1, "pausch.", 1280.00),
        ("Rohinstallation Wasser und Abwasser, inkl. Stemm- und Verputzarbeiten", 1, "pausch.", 2450.00),
        ("Lieferung und Montage der Sanitärobjekte laut Angebot A-2024-031", 1, "pausch.", 4380.00),
        ("Elektroinstallation Bad inkl. elektrischer Fußbodentemperierung", 1, "pausch.", 1960.00),
        ("Regiestunden Monteur für zusätzlichen Handtuchheizkörper", 6.5, "h", 74.00),
    ], empf=WIESINGER, betreff="Schlussrechnung AR-2024-0112: Badsanierung", abzug=("abzüglich Anzahlung vom 04.03.2024", 3000.00),
    zeilen_kopf=["Leistungszeitraum: 18.03. bis 05.04.2024", "Bearbeiter: Markus Ebner"],
    schluss=["Bitte überweisen Sie den offenen Restbetrag innerhalb von 14 Tagen ohne Abzug.",
             "Wir danken für Ihr Vertrauen und wünschen viel Freude mit dem neuen Bad."]), fusszeile=FUSS_LH)

dok(AR + "AR-2024-0147.pdf", "pdf", rechnung(
    LH, "AR-2024-0147", "28.05.2024", [
        ("1. Teilrechnung laut Zahlungsplan: 60 % der Auftragssumme von 24.300,00 EUR netto nach Lieferung der Geräte (Angebot A-2024-058, Küchenlüftung)", 1, "pausch.", 14580.00),
    ], empf=KREUZMAYR, betreff="1. Teilrechnung AR-2024-0147: Küchenlüftung",
    zeilen_kopf=["Leistungszeitraum: Mai 2024", "Bearbeiter: Markus Ebner"],
    schluss=["Zahlbar innerhalb von 14 Tagen ohne Abzug.",
             "Die Schlussrechnung über die restlichen 40 % folgt nach Inbetriebnahme und Übergabe des Messprotokolls."]),
    fusszeile=FUSS_LH)

dok("Buchhaltung/Mahnwesen/Mahnung2_Kreuzmayr.pdf", "pdf", brief(
    LH, KREUZMAYR, "Oberweidach, 23.07.2024", "2. Mahnung zu Rechnung AR-2024-0147 vom 28.05.2024",
    ["Sehr geehrter Herr Kreuzmayr,",
     "leider konnten wir trotz unserer Zahlungserinnerung vom 21.06.2024 und der 1. Mahnung vom 05.07.2024 bis heute keinen Zahlungseingang feststellen.",
     "Rechnungsbetrag AR-2024-0147: 17.496,00 EUR",
     "Verzugszinsen 9,2 % p. a. seit 12.06.2024: 180,81 EUR",
     "Mahnspesen: 25,00 EUR",
     "Offener Gesamtbetrag: 17.701,81 EUR",
     "Wir fordern Sie auf, den offenen Gesamtbetrag bis längstens 02.08.2024 auf unser Konto zu überweisen. Nach fruchtlosem Ablauf dieser Frist werden wir die Forderung ohne weitere Ankündigung unserem Rechtsanwalt zur Betreibung übergeben. Die restlichen Arbeiten an Ihrer Anlage stellen wir bis zum Zahlungseingang ein.",
     "Sollten Sie Fragen zur Rechnung haben, erreichen Sie Frau Achleitner unter der Durchwahl 12."],
    "Mit freundlichen Grüßen\nLindmoser Haustechnik GmbH\nGerhard Lindmoser, Geschäftsführer"), fusszeile=FUSS_LH)

dok("Buchhaltung/Mahnwesen/Zahlungserinnerung.pdf", "pdf", brief(
    LH, HOLZINGER, "Oberweidach, 09.09.2024", "Zahlungserinnerung: Rechnung AR-2024-0203 vom 02.08.2024",
    ["Sehr geehrter Herr Holzinger,",
     "sicher ist es Ihrer Aufmerksamkeit entgangen, dass unsere Rechnung AR-2024-0203 über 6.228,00 EUR für die Wärmerückgewinnung an Ihrem Backofen seit 16.08.2024 fällig ist.",
     "Wir bitten Sie, den Betrag bis 20.09.2024 zu überweisen. Sollten Sie die Zahlung inzwischen veranlasst haben, betrachten Sie dieses Schreiben bitte als gegenstandslos.",
     "Bei dieser Gelegenheit: Die erste Filterkontrolle der Anlage wäre im November fällig. Wir melden uns wegen eines Termins."],
    "Mit freundlichen Grüßen\nSabine Achleitner\nBuchhaltung"), fusszeile=FUSS_LH)

# --- Offene-Posten-Liste ----------------------------------------------------
dok("Buchhaltung/OP-Liste_2024-10.xlsx", "xlsx", blaetter=[
    ("Offene Posten Kunden", [
        ["Offene Posten Kunden zum 31.10.2024"],
        [],
        ["Kunde", "Rechnungsnr.", "Rechnungsdatum", "fällig am", "Rechnungsbetrag", "offen", "Tage überfällig", "Mahnstufe", "Anmerkung"],
        ["Gasthof Zur Linde, Kreuzmayr", "AR-2024-0147", "28.05.2024", "11.06.2024", 17496.00, 5832.00, 142, 2, "Ratenvereinbarung, letzte Rate offen"],
        ["Heimstatt Traun", "AR-2024-0231", "12.09.2024", "12.10.2024", 3456.00, 3456.00, 19, 1, "Zahlungslauf der Genossenschaft am 15."],
        ["Zahnarztpraxis Dr. Aigner", "AR-2024-0188", "19.07.2024", "02.08.2024", 11844.00, 1184.40, 90, 1, "10 % Einbehalt wegen Reklamation Kondensat"],
        ["Marktgemeinde Oberweidach", "AR-2024-0240", "30.09.2024", "30.10.2024", 68400.00, 68400.00, 1, 0, "Schlussrechnung Kindergarten, Haftrücklass 3 % beachten"],
        ["Hausverwaltung Pöchtrager", "AR-2024-0236", "20.09.2024", "04.10.2024", 742.80, 742.80, 27, 1, "Thermenwartungen Lindenplatz"],
        ["Fam. Stockinger", "AR-2024-0244", "07.10.2024", "21.10.2024", 389.00, 389.00, 10, 0, ""],
        ["Tischlerei Mittermayr", "AR-2024-0219", "28.08.2024", "11.09.2024", 2910.00, 2910.00, 50, 2, "Kunde nicht erreichbar"],
        [],
        ["Summe", "", "", "", 105237.80, 82914.20],
    ]),
    ("Offene Posten Lieferanten", [
        ["Offene Posten Lieferanten zum 31.10.2024"],
        [],
        ["Lieferant", "Belegnr.", "Belegdatum", "fällig am", "Betrag", "Skonto bis", "Anmerkung"],
        ["Ortner & Pichl", "61984", "14.10.2024", "04.11.2024", 5120.64, "22.10.2024", "Skonto versäumt"],
        ["Thermovent Heiztechnik", "TV-R-24-21480", "21.10.2024", "20.11.2024", 8316.00, "", "abzüglich Gutschrift TV-G-24-00412"],
        ["Elektro Brandner", "RE-2024-11902", "24.10.2024", "23.11.2024", 964.20, "03.11.2024", ""],
        ["Rohrwerk Steyrtal", "RS-241022-03", "22.10.2024", "21.11.2024", 2288.40, "30.10.2024", ""],
    ]),
], autor="S. Achleitner")
