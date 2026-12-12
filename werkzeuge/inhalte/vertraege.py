"""Verträge: zwei Mietverträge, zwei Leasingverträge, drei Wartungsverträge,
ein englischer Lizenzvertrag. Ähnliche Verträge teilen sich Standardklauseln,
unterscheiden sich aber in Gegenstand, Beträgen, Laufzeiten und Fristen.
"""
from .basis import SCHLUSS_VERTRAG, dok

V = "Verträge/"


def paragrafen(titel: str, vorspann: list[str], teile: list[tuple[str, list[str]]], schluss: list[str]) -> str:
    """Setzt einen Vertrag aus nummerierten Paragrafen zusammen."""
    z = [f"# {titel}", ""] + vorspann + [""]
    for nr, (ueberschrift, absaetze) in enumerate(teile, 1):
        z.append(f"## § {nr} {ueberschrift}")
        for i, a in enumerate(absaetze, 1):
            z.append(f"({i}) {a}" if len(absaetze) > 1 else a)
            z.append("")
    z += schluss
    return "\n".join(z)


def unterschriften(ort_datum: str, links: str, rechts: str) -> list[str]:
    return ["", ort_datum, "", "", "______________________________          ______________________________",
            f"{links}          {rechts}"]


# --- Mietvertrag Lager ------------------------------------------------------
MIETE_ALLGEMEIN = [
    ("Instandhaltung", [
        "Die Mieterin hat den Mietgegenstand und die mitvermieteten Einrichtungen pfleglich zu behandeln und auf eigene Kosten laufend zu warten. Ernste Schäden des Hauses hat sie der Vermieterseite unverzüglich anzuzeigen.",
        "Die Erhaltung von Dach, Fassade und tragenden Bauteilen obliegt der Vermieterseite.",
    ]),
    ("Bauliche Veränderungen und Weitergabe", [
        "Bauliche Veränderungen bedürfen der vorherigen schriftlichen Zustimmung der Vermieterseite. Bei Beendigung des Mietverhältnisses ist auf Verlangen der ursprüngliche Zustand wiederherzustellen.",
        "Eine gänzliche oder teilweise Untervermietung oder sonstige Weitergabe an Dritte ist nur mit schriftlicher Zustimmung der Vermieterseite zulässig.",
    ]),
    ("Rückstellung", [
        "Bei Beendigung des Mietverhältnisses ist der Mietgegenstand geräumt, besenrein und mit sämtlichen Schlüsseln zurückzustellen. Über die Rückstellung wird ein gemeinsames Protokoll aufgenommen.",
    ]),
]

dok(V + "Mietvertrag_Lager_Halle3.pdf", "pdf", paragrafen(
    "Mietvertrag über eine Lagerhalle",
    ["abgeschlossen zwischen", "Hallenpark Oberweidach Immobilien GmbH, Gewerbepark 1, 4633 Oberweidach, FN 221100 h, vertreten durch den Geschäftsführer Ing. Walter Praschl (im Folgenden: Vermieterin)",
     "und", "Lindmoser Haustechnik GmbH, Gewerbepark 14, 4633 Oberweidach, FN 998877 x, vertreten durch den Geschäftsführer Gerhard Lindmoser (im Folgenden: Mieterin)"],
    [("Mietgegenstand", [
        "Vermietet wird die Halle 3 im Hallenpark Oberweidach, Gewerbepark 9, bestehend aus 420 m² Lagerfläche mit Sektionaltor (Durchfahrtshöhe 4,20 m), 35 m² Büro- und Sozialraum sowie vier Kfz-Stellplätzen vor der Halle.",
        "Der Mietgegenstand wird ausschließlich zur Lagerung von Installationsmaterial, Werkzeug und Geräten sowie als Werkstätte für Vorfertigungen vermietet. Die Lagerung gefährlicher Stoffe ist nur im Rahmen der gewerbebehördlichen Genehmigung zulässig.",
     ]),
     ("Mietdauer und Kündigung", [
        "Das Mietverhältnis beginnt am 01.03.2021 und wird auf unbestimmte Zeit abgeschlossen.",
        "Beide Vertragsteile können das Mietverhältnis unter Einhaltung einer Kündigungsfrist von sechs Monaten jeweils zum 30.06. oder 31.12. eines Jahres schriftlich aufkündigen.",
        "Die Mieterin verzichtet darauf, das Mietverhältnis vor dem 28.02.2024 aufzukündigen.",
     ]),
     ("Mietzins und Betriebskosten", [
        "Der monatliche Hauptmietzins beträgt 2.940,00 EUR zuzüglich Umsatzsteuer in gesetzlicher Höhe.",
        "Auf die anteiligen Betriebskosten und öffentlichen Abgaben leistet die Mieterin ein monatliches Akonto von 610,00 EUR zuzüglich Umsatzsteuer. Die Abrechnung erfolgt jährlich bis 30.09. des Folgejahres.",
        "Mietzins und Akonto sind am Ersten jedes Monats im Voraus fällig.",
     ]),
     ("Wertsicherung", [
        "Der Hauptmietzins wird auf Basis des Verbraucherpreisindex 2020 wertgesichert. Ausgangsbasis ist die für Jänner 2021 verlautbarte Indexzahl. Schwankungen bis einschließlich 5 % bleiben unberücksichtigt.",
     ]),
     ("Kaution", [
        "Die Mieterin übergibt bei Vertragsunterfertigung eine Bankgarantie der Sparbank Traunfeld über 10.500,00 EUR als Kaution für alle Ansprüche der Vermieterin aus diesem Vertrag.",
     ]),
     ("Sicherheit und Versicherung", [
        "Die Mieterin hat das Sektionaltor und alle Zugänge außerhalb der Betriebszeiten versperrt zu halten und die vorhandene Alarmanlage scharf zu schalten.",
        "Die Mieterin versichert den Inhalt der Halle auf eigene Kosten gegen Feuer, Leitungswasser und Einbruchdiebstahl.",
     ]),
     *MIETE_ALLGEMEIN,
     ("Schlussbestimmungen", SCHLUSS_VERTRAG)],
    unterschriften("Oberweidach, am 11.02.2021", "Hallenpark Oberweidach Immobilien GmbH", "Lindmoser Haustechnik GmbH")),
    pt=10.5, titel="Mietvertrag Halle 3")

# --- Mietvertrag Büro -------------------------------------------------------
dok(V + "Mietvertrag_Buero_Gewerbepark14.pdf", "pdf", paragrafen(
    "Mietvertrag über Büroräumlichkeiten",
    ["abgeschlossen zwischen", "Dr. Helga Stadlbauer, Am Sonnenhang 3, 4633 Oberweidach (im Folgenden: Vermieterin)",
     "und", "Lindmoser Haustechnik GmbH, vormals Lindmoser Installationen KG, vertreten durch Gerhard Lindmoser (im Folgenden: Mieterin)"],
    [("Mietgegenstand", [
        "Vermietet werden im Erdgeschoß des Hauses Gewerbepark 14, 4633 Oberweidach, Büroräumlichkeiten im Ausmaß von 185 m², bestehend aus fünf Büros, einem Besprechungszimmer, einem Schauraum mit Auslagenfront, Teeküche und Sanitärräumen, sowie sechs Stellplätze im Hof.",
        "Der Mietgegenstand dient dem Betrieb eines Installationsunternehmens samt Kundenverkehr und Ausstellung.",
     ]),
     ("Mietdauer und Kündigung", [
        "Das Mietverhältnis hat am 01.07.2018 begonnen und ist auf unbestimmte Zeit abgeschlossen.",
        "Es kann von beiden Teilen unter Einhaltung einer Kündigungsfrist von drei Monaten zum Ende eines jeden Kalendervierteljahres schriftlich aufgekündigt werden.",
     ]),
     ("Mietzins und Betriebskosten", [
        "Der monatliche Hauptmietzins beträgt 1.850,00 EUR zuzüglich Umsatzsteuer.",
        "Für Betriebskosten, Heizung und Warmwasser wird ein monatlicher Pauschalbetrag von 420,00 EUR zuzüglich Umsatzsteuer verrechnet. Strom bezieht die Mieterin über einen eigenen Zähler direkt vom Energieversorger.",
        "Die Zahlungen sind jeweils bis zum Fünften eines Monats auf das Konto der Vermieterin zu leisten.",
     ]),
     ("Wertsicherung", [
        "Der Hauptmietzins ist nach dem Verbraucherpreisindex 2015 wertgesichert. Die Anpassung erfolgt einmal jährlich zum 1. Jänner anhand der Indexzahl des vorangegangenen Septembers.",
     ]),
     ("Kaution", [
        "Die Mieterin hat eine Kaution in Höhe von drei Bruttomonatsmieten, das sind 8.172,00 EUR, in Form eines vinkulierten Sparbuches erlegt. Das Sparbuch verbleibt bis zur ordnungsgemäßen Rückstellung bei der Vermieterin.",
     ]),
     ("Firmenschild und Außenwerbung", [
        "Die Mieterin ist berechtigt, an der Fassade ein beleuchtetes Firmenschild bis 4 m² sowie an der Einfahrt einen Wegweiser anzubringen. Die Kosten für Anbringung, Betrieb und Entfernung trägt die Mieterin.",
     ]),
     *MIETE_ALLGEMEIN,
     ("Schlussbestimmungen", SCHLUSS_VERTRAG)],
    unterschriften("Oberweidach, am 14.06.2018", "Dr. Helga Stadlbauer", "Lindmoser Haustechnik GmbH")),
    pt=10.5, schrift="serif", titel="Mietvertrag")

# --- Leasingverträge --------------------------------------------------------
LEASING_ALLGEMEIN = [
    ("Eigentum und Nutzung", [
        "Das Leasingobjekt bleibt während der gesamten Vertragsdauer Eigentum der Leasinggeberin. Die Leasingnehmerin darf es weder veräußern noch verpfänden oder Dritten entgeltlich überlassen.",
        "Die Leasingnehmerin hält das Leasingobjekt in betriebs- und verkehrssicherem Zustand und lässt alle vom Hersteller vorgeschriebenen Servicearbeiten termingerecht in einer Fachwerkstätte durchführen.",
    ]),
    ("Versicherung", [
        "Die Leasingnehmerin schließt für die Vertragsdauer eine Haftpflicht- und eine Vollkaskoversicherung mit einem Selbstbehalt von höchstens 500,00 EUR ab und vinkuliert die Kaskoversicherung zugunsten der Leasinggeberin.",
    ]),
    ("Vorzeitige Auflösung", [
        "Die Leasinggeberin kann den Vertrag mit sofortiger Wirkung auflösen, wenn die Leasingnehmerin mit zwei Leasingentgelten in Verzug ist oder über ihr Vermögen ein Insolvenzverfahren eröffnet wird.",
        "Eine ordentliche Kündigung vor Ablauf der vereinbarten Vertragsdauer ist ausgeschlossen.",
    ]),
    ("Rückgabe", [
        "Bei Vertragsende ist das Leasingobjekt gereinigt, mit allen Schlüsseln, Papieren und dem Serviceheft am Sitz der Leasinggeberin oder bei einem von ihr genannten Händler zurückzugeben. Über den Zustand wird ein Rückgabeprotokoll erstellt; übermäßige Abnützung wird nach Gutachten verrechnet.",
    ]),
]
LEASINGGEBERIN = "Alpenland Mobilien Leasing GmbH, Ringstraße 40, 4600 Wels, FN 110099 a (im Folgenden: Leasinggeberin)"
LEASINGNEHMERIN = "Lindmoser Haustechnik GmbH, Gewerbepark 14, 4633 Oberweidach (im Folgenden: Leasingnehmerin)"

dok(V + "Leasingvertrag_Transporter.pdf", "pdf", paragrafen(
    "Leasingvertrag Nr. 23-70418 (Restwertleasing)",
    ["zwischen", LEASINGGEBERIN, "und", LEASINGNEHMERIN],
    [("Leasingobjekt", [
        "Transporter, Kastenwagen L2H2, zulässiges Gesamtgewicht 3,5 t, Dieselmotor 103 kW, Farbe Weiß, mit Regaleinbau und Dachträger. Fahrgestellnummer VX9KAS35T00417826, Erstzulassung 08/2023, Kennzeichen TF-482 KT.",
        "Lieferant: Autohaus Feichtinger GmbH, Oberweidach. Anschaffungswert 38.900,00 EUR netto.",
     ]),
     ("Vertragsdauer", [
        "Der Leasingvertrag wird auf die Dauer von 48 Monaten abgeschlossen. Er beginnt am 01.09.2023 und endet am 31.08.2027, ohne dass es einer Kündigung bedarf.",
     ]),
     ("Leasingentgelt", [
        "Die Leasingnehmerin leistet bei Übernahme eine Anzahlung von 5.000,00 EUR netto.",
        "Das monatliche Leasingentgelt beträgt 489,00 EUR netto und wird jeweils am Ersten eines Monats mittels Lastschrift eingezogen.",
        "Der kalkulierte Restwert bei Vertragsende beträgt 14.200,00 EUR netto.",
     ]),
     ("Laufleistung", [
        "Dem Leasingentgelt liegt eine Laufleistung von 25.000 km pro Jahr zugrunde, insgesamt somit 100.000 km. Mehrkilometer werden bei Vertragsende mit 0,09 EUR je km nachverrechnet, Minderkilometer mit 0,05 EUR je km vergütet.",
     ]),
     *LEASING_ALLGEMEIN,
     ("Schlussbestimmungen", SCHLUSS_VERTRAG)],
    unterschriften("Wels, am 22.08.2023", "Alpenland Mobilien Leasing GmbH", "Lindmoser Haustechnik GmbH")),
    pt=10.5, titel="Leasingvertrag 23-70418")

dok(V + "Leasing_2.pdf", "pdf", paragrafen(
    "Leasingvertrag Nr. 23-61177 (Restwertleasing)",
    ["zwischen", LEASINGGEBERIN, "und", LEASINGNEHMERIN],
    [("Leasingobjekt", [
        "Personenkraftwagen, Kombi mit Elektroantrieb 150 kW, Batterie 77 kWh, Farbe Graphitgrau, Anhängevorrichtung. Fahrgestellnummer WE7ZZZ3HZPB018442, Erstzulassung 03/2023, Kennzeichen TF-100 GL.",
        "Lieferant: Autohaus Feichtinger GmbH, Oberweidach. Anschaffungswert 46.300,00 EUR netto. Der Pkw wird dem Geschäftsführer Gerhard Lindmoser auch zur privaten Nutzung überlassen.",
     ]),
     ("Vertragsdauer", [
        "Der Leasingvertrag wird auf die Dauer von 36 Monaten abgeschlossen. Er beginnt am 01.04.2023 und endet am 31.03.2026, ohne dass es einer Kündigung bedarf.",
     ]),
     ("Leasingentgelt", [
        "Eine Anzahlung wird nicht geleistet.",
        "Das monatliche Leasingentgelt beträgt 612,00 EUR netto und wird jeweils am Ersten eines Monats mittels Lastschrift eingezogen.",
        "Der kalkulierte Restwert bei Vertragsende beträgt 23.150,00 EUR netto.",
     ]),
     ("Laufleistung", [
        "Dem Leasingentgelt liegt eine Laufleistung von 20.000 km pro Jahr zugrunde, insgesamt somit 60.000 km. Mehrleistung wird bei Vertragsende mit 0,11 EUR je km nachverrechnet, Minderleistung mit 0,06 EUR je km vergütet.",
     ]),
     *LEASING_ALLGEMEIN,
     ("Schlussbestimmungen", SCHLUSS_VERTRAG)],
    unterschriften("Wels, am 20.03.2023", "Alpenland Mobilien Leasing GmbH", "Lindmoser Haustechnik GmbH")),
    pt=10.5, titel="Leasingvertrag 23-61177")

# --- Wartungsvertrag Heizzentralen (wir als Auftragnehmer) ------------------
dok(V + "Wartungsvertrag_Heimstatt_Traun.pdf", "pdf", paragrafen(
    "Wartungsvertrag für Heizungsanlagen",
    ["zwischen", "Wohnbaugenossenschaft Heimstatt Traun reg. Gen. m. b. H., Siedlerstraße 12, 4633 Oberweidach (im Folgenden: Auftraggeberin)",
     "und", "Lindmoser Haustechnik GmbH, Gewerbepark 14, 4633 Oberweidach (im Folgenden: Auftragnehmerin)"],
    [("Vertragsgegenstand", [
        "Die Auftragnehmerin übernimmt die regelmäßige Wartung und den Störungsdienst für folgende Heizzentralen der Auftraggeberin:",
        "a) Ahornstraße 2-8: zwei Gas-Brennwertkessel je 150 kW in Kaskade, Baujahr 2016, mit zentraler Warmwasserbereitung; b) Lindenplatz 3: Fernwärme-Übergabestation 180 kW, Baujahr 2011; c) Siedlerstraße 12-16: Pelletskessel 200 kW mit Austragung und Pufferspeicher 4.000 l, Baujahr 2019.",
     ]),
     ("Leistungsumfang", [
        "Die Hauptwartung jeder Anlage erfolgt einmal jährlich im September vor Beginn der Heizperiode. Sie umfasst Reinigung, Funktionsprüfung aller Sicherheitseinrichtungen, Abgasmessung, Kontrolle von Ausdehnungsgefäßen und Pumpen sowie die Einstellung der Regelung.",
        "Im Februar findet eine Zwischenkontrolle mit Sichtprüfung und Auslesen der Störspeicher statt.",
        "Über jede Wartung erhält die Auftraggeberin binnen 14 Tagen einen schriftlichen Wartungsbericht mit Messwerten und Empfehlungen.",
     ]),
     ("Störungsdienst", [
        "Die Auftragnehmerin unterhält einen Störungsdienst, der an allen Tagen rund um die Uhr unter der Bereitschaftsnummer 0664 555 01 24 erreichbar ist.",
        "Während der Heizperiode (1. Oktober bis 30. April) trifft ein Techniker spätestens vier Stunden nach Eingang der Störungsmeldung bei der Anlage ein. Außerhalb der Heizperiode beträgt die Reaktionszeit 24 Stunden.",
     ]),
     ("Entgelt", [
        "Für die Leistungen nach § 2 erhält die Auftragnehmerin eine jährliche Pauschale von 6.480,00 EUR netto, die in zwei Teilbeträgen jeweils nach Hauptwartung und Zwischenkontrolle verrechnet wird.",
        "Einsätze des Störungsdienstes werden nach Aufwand zum Regiesatz von 78,00 EUR netto je Stunde verrechnet, an Sonn- und Feiertagen sowie zwischen 20 und 6 Uhr mit einem Zuschlag von 100 %. Ersatzteile und Verbrauchsmaterial werden gesondert in Rechnung gestellt.",
        "Die Pauschale ist nach dem Verbraucherpreisindex 2020 wertgesichert; Anpassungen werden jeweils zum 1. Jänner wirksam und spätestens im November davor schriftlich angekündigt.",
     ]),
     ("Laufzeit", [
        "Der Vertrag beginnt am 01.01.2023 und wird auf drei Jahre abgeschlossen. Er verlängert sich jeweils um ein weiteres Jahr, wenn er nicht drei Monate vor Ablauf schriftlich gekündigt wird.",
     ]),
     ("Haftung", [
        "Die Auftragnehmerin haftet für Schäden, die sie oder ihre Leute bei der Vertragserfüllung grob fahrlässig oder vorsätzlich verursachen, im Rahmen ihrer Betriebshaftpflichtversicherung.",
     ]),
     ("Schlussbestimmungen", SCHLUSS_VERTRAG)],
    unterschriften("Oberweidach, am 12.12.2022", "Heimstatt Traun reg. Gen. m. b. H.", "Lindmoser Haustechnik GmbH")),
    pt=10.5, titel="Wartungsvertrag")

# --- Wartungsvertrag IT (wir als Kunde) -------------------------------------
dok(V + "Wartungsvertrag_IT.pdf", "pdf", paragrafen(
    "IT-Wartungsvertrag",
    ["zwischen", "Stögmüller IT e.U., Inhaber Clemens Stögmüller, Bahnhofstraße 8, 4633 Oberweidach (im Folgenden: Dienstleister)",
     "und", "Lindmoser Haustechnik GmbH, Gewerbepark 14, 4633 Oberweidach (im Folgenden: Kunde)"],
    [("Betreute Systeme", [
        "Der Dienstleister betreut die EDV-Anlage des Kunden am Standort Gewerbepark 14: einen Server mit Dateiablage und Branchensoftware, neun Arbeitsplatzrechner, vier Notebooks, sechs Tablets der Monteure, die Firewall, das WLAN sowie zwei Netzwerkdrucker.",
     ]),
     ("Leistungen", [
        "Monatliches Einspielen von Sicherheitsupdates auf Server, Arbeitsplätzen und Firewall außerhalb der Bürozeiten.",
        "Tägliche Überwachung der Datensicherung und des Virenschutzes mit Benachrichtigung des Kunden bei Fehlern.",
        "Fernwartung und telefonische Unterstützung der Benutzer von Montag bis Freitag, 7:30 bis 17:00 Uhr, ohne Begrenzung der Anzahl der Anfragen.",
        "Bei Störungen beginnt der Dienstleister innerhalb von acht Arbeitsstunden mit der Behebung, bei Ausfall des Servers innerhalb von zwei Arbeitsstunden.",
     ]),
     ("Entgelt", [
        "Für die Leistungen nach § 2 bezahlt der Kunde eine monatliche Pauschale von 390,00 EUR netto, fällig jeweils zum Monatsersten.",
        "Einsätze vor Ort, Neuinstallationen und Projekte sind in der Pauschale nicht enthalten und werden mit 96,00 EUR netto je Stunde zuzüglich einer Anfahrtspauschale von 25,00 EUR verrechnet.",
     ]),
     ("Laufzeit und Kündigung", [
        "Der Vertrag beginnt am 01.02.2022 und läuft zunächst zwölf Monate. Danach verlängert er sich auf unbestimmte Zeit und kann von beiden Seiten mit einer Frist von zwei Monaten zum Monatsende gekündigt werden.",
     ]),
     ("Geheimhaltung und Datenschutz", [
        "Der Dienstleister verpflichtet sich, über alle ihm bekannt gewordenen Daten des Kunden Stillschweigen zu bewahren. Die Vereinbarung zur Auftragsverarbeitung nach Art. 28 DSGVO liegt als Anhang bei.",
     ]),
     ("Schlussbestimmungen", SCHLUSS_VERTRAG)],
    unterschriften("Oberweidach, am 24.01.2022", "Stögmüller IT e.U.", "Lindmoser Haustechnik GmbH")),
    pt=10.5, schrift="sans", titel="IT-Wartungsvertrag")

# --- Wartungsvertrag Gabelstapler (unterschriebene Kopie, Scan) -------------
dok(V + "Wartungsvertrag_Gabelstapler_unterschrieben.pdf", "scan", paragrafen(
    "Wartungsvertrag Nr. WV-2022-118",
    ["zwischen", "Hubtechnik Mayrhuber GmbH, Lagerstraße 27, 4600 Wels (im Folgenden: Hubtechnik)",
     "und", "Lindmoser Haustechnik GmbH, Gewerbepark 14, 4633 Oberweidach (im Folgenden: Kunde)"],
    [("Gerät", [
        "Elektro-Gabelstapler Typ EFG 316, Tragfähigkeit 1,6 t, Baujahr 2019, Seriennummer 91 044 357, Einsatzort Halle 3, Gewerbepark 9, samt Ladegerät und Antriebsbatterie 48 V.",
     ]),
     ("Leistungen", [
        "Hubtechnik führt zweimal jährlich, jeweils im April und im Oktober, eine Wartung nach Herstellerplan durch. Dabei werden Hubgerüst, Ketten, Bremsen, Lenkung und Hydraulik geprüft und abgeschmiert sowie Säuredichte und Zellenspannung der Batterie gemessen.",
        "Einmal jährlich erfolgt im Zuge der Frühjahrswartung die wiederkehrende Prüfung nach § 8 Arbeitsmittelverordnung. Das Ergebnis wird im Prüfbuch eingetragen und die Prüfplakette am Gerät angebracht.",
     ]),
     ("Ausfall des Geräts", [
        "Kann eine Störung nicht innerhalb von drei Werktagen ab Meldung behoben werden, stellt Hubtechnik dem Kunden für die Dauer der Reparatur kostenlos ein gleichwertiges Leihgerät zur Verfügung. Die Zustellung und Abholung des Leihgeräts wird mit pauschal 90,00 EUR netto verrechnet.",
     ]),
     ("Entgelt", [
        "Die Pauschale für Wartung und Prüfung beträgt 540,00 EUR netto pro Jahr und wird nach der Frühjahrswartung verrechnet. Verschleißteile, Batteriewasser und Reparaturen werden nach Aufwand berechnet; der Stundensatz des Technikers beträgt 89,00 EUR netto.",
     ]),
     ("Laufzeit", [
        "Der Vertrag beginnt am 01.04.2022 und gilt für ein Jahr. Er verlängert sich jeweils um ein Jahr, sofern er nicht spätestens sechs Wochen vor Ablauf schriftlich gekündigt wird.",
     ])],
    unterschriften("Wels, am 17.03.2022", "Hubtechnik Mayrhuber GmbH", "Lindmoser Haustechnik GmbH") + ["", "gez. A. Mayrhuber                                     gez. G. Lindmoser"]),
    schrift="serif", pt=11, stempel="KOPIE|Original im Tresor", stempel_pos=(0.62, 0.03))

# --- Englischer Lizenzvertrag ----------------------------------------------
dok(V + "Software_Licence_Agreement.pdf", "pdf", """
# Software Licence and Support Agreement

Agreement No. BQ-EU-2024-03381

between

Brightquill Software Ltd., 14 Harbour Row, Dublin 2, Ireland ("Licensor")

and

Lindmoser Haustechnik GmbH, Gewerbepark 14, 4633 Oberweidach, Austria ("Customer")

## 1. Subject matter
The Licensor grants the Customer a non-exclusive, non-transferable right to use the software PlanQuill MEP, edition Professional, including the pipe sizing and ventilation duct modules, for the Customer's internal business purposes.

## 2. Scope of licence
The licence covers five (5) named users. Each named user may install the software on up to two devices, provided that it is used on one device at a time. Sharing of login credentials between employees is not permitted.

The Customer may add further named users at any time at the then-current list price, charged pro rata until the end of the licence term.

## 3. Fees and payment
The annual licence fee is EUR 4,250.00 (five named users at EUR 850.00 each), exclusive of value added tax. The fee is invoiced in advance and payable within 30 days of the invoice date.

The Licensor may adjust the fee with effect from the start of a renewal term by giving at least 90 days' written notice.

## 4. Term and termination
This agreement commences on 1 February 2024 and runs for an initial term of twelve months. It renews automatically for successive periods of twelve months unless either party gives written notice of non-renewal at least 60 days before the end of the current term.

Either party may terminate the agreement with immediate effect if the other party commits a material breach and fails to remedy it within 30 days of being requested to do so.

## 5. Support and updates
Support is provided by e-mail and telephone on business days from 08:00 to 17:00 Central European Time. The Licensor aims to respond to support requests within one business day. All updates and new versions released during the term are included in the licence fee.

## 6. Customer data
Drawings and project files created with the software remain the property of the Customer. Where the cloud synchronisation feature is used, data is stored exclusively in data centres within the European Union.

## 7. Limitation of liability
The Licensor's total liability under this agreement is limited to the fees paid by the Customer in the twelve months preceding the event giving rise to the claim. The Licensor is not liable for loss of profit, loss of data or errors in calculations that the Customer has not independently verified.

## 8. Governing law
This agreement is governed by the laws of Ireland. The courts of Dublin have exclusive jurisdiction.

Dublin, 22 January 2024

______________________________          ______________________________
Brightquill Software Ltd.                    Lindmoser Haustechnik GmbH
Aoife Brennan, Sales Director EMEA          Gerhard Lindmoser, Managing Director
""", pt=10.5, schrift="serif", titel="Software Licence Agreement")
