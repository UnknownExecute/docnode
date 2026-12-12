"""Verträge, Versicherungen, Behörden, Recht der Achleitner Metallbau GmbH.

Serien (je vier oder mehr fast gleiche Dokumente): Wertsicherungsschreiben zur Miete
Bahnhofstraße (2022 bis 2025), vier Leasingverträge derselben Leasinggeberin, vier Fassungen
des Rahmenvertrags mit der Verzinkerei, fünf Haftrücklassgarantien der Volksbank, fünf
Schadensmeldungen auf demselben Formular. Lange Dokumente: Mietvertrag Bahnhofstraße,
Werkvertrag Landesklinikum, Master Supply Agreement (englisch), Polizze Betriebshaftpflicht,
Bescheid Betriebsanlage, Klage Zirbenhof.
"""
from .basis import AM, EMPF, absender, brief, dok, eur

V = "Verträge/"
VS = "Versicherungen/"
B = "Behörden/"
R = "Recht/"

SCHLUSS = [
    "Änderungen und Ergänzungen dieses Vertrages bedürfen zu ihrer Gültigkeit der Schriftform. Das gilt auch für ein Abgehen von diesem Formerfordernis. Mündliche Nebenabreden bestehen nicht.",
    "Sollte eine Bestimmung dieses Vertrages ganz oder teilweise unwirksam sein oder werden, so bleibt die Gültigkeit der übrigen Bestimmungen unberührt. An die Stelle der unwirksamen Bestimmung tritt jene wirksame Regelung, die dem wirtschaftlichen Zweck am nächsten kommt.",
    "Es gilt österreichisches Recht unter Ausschluss der Verweisungsnormen. Für alle Streitigkeiten aus diesem Vertrag wird die Zuständigkeit des sachlich zuständigen Gerichtes in Murfeld vereinbart.",
]


def paragrafen(titel: str, vorspann: list[str], teile: list[tuple[str, list[str]]], schluss: list[str],
               zeichen: str = "§") -> str:
    """Setzt einen Vertrag aus nummerierten Abschnitten zusammen. ``===`` als Überschrift ist ein Seitenumbruch."""
    z = [f"# {titel}", ""] + vorspann + [""]
    nr = 0
    for ueberschrift, absaetze in teile:
        nr += 1
        z.append(f"## {zeichen} {nr} {ueberschrift}")
        for i, a in enumerate(absaetze, 1):
            z.append(f"({i}) {a}" if len(absaetze) > 1 else a)
            z.append("")
    z += schluss
    return "\n".join(z)


def unterschriften(ort_datum: str, links: str, rechts: str) -> list[str]:
    return ["", ort_datum, "", "", "______________________________          ______________________________",
            f"{links}          {rechts}"]


AM_PARTEI = ("Achleitner Metallbau GmbH, Industriestraße 8, 8472 Sankt Veit am Forst, FN 912345 k, "
             "vertreten durch den Geschäftsführer Gerhard Achleitner")

# ===========================================================================
# Verträge/Miete
# ===========================================================================
M = V + "Miete/"
AREAL = "Bahnhofsareal Sankt Veit Liegenschafts GmbH"
PONGRATZ = absender("Hausverwaltung Pongratz & Söhne OG", "Immobilienverwaltung · Gewerbeobjekte",
                    "Kirchengasse 4, 8472 Sankt Veit am Forst", "Tel. 03453 555 218 · verwaltung@pongratz-hv.example")

dok(M + "Mietvertrag_Bahnhofstrasse31.pdf", "pdf", paragrafen(
    "Mietvertrag über ein Betriebsobjekt",
    ["abgeschlossen zwischen",
     f"{AREAL}, Bahnhofstraße 27, 8472 Sankt Veit am Forst, FN 904471 d, vertreten durch die Hausverwaltung Pongratz & Söhne OG (im Folgenden: Vermieterin)",
     "und", f"{AM_PARTEI} (im Folgenden: Mieterin)"],
    [("Mietgegenstand", [
        "Vermietet wird auf der Liegenschaft EZ 318, KG 66417 Sankt Veit, Grundstück Nr. 412/7, das Objekt Bahnhofstraße 31, ehemaliges Magazin der Bahnmeisterei, bestehend aus einer eingeschoßigen Stahlbetonhalle mit 1.180 m² Nutzfläche (lichte Höhe 6,40 m, zwei Sektionaltore 4,50 × 4,50 m, Laderampe an der Nordseite), einem Anbau mit Meisterraum, Garderobe und Sanitärräumen im Ausmaß von 64 m² sowie einer asphaltierten Rangier- und Ladefläche von 240 m² vor den Toren.",
        "Die genaue Lage ergibt sich aus dem diesem Vertrag als Anlage 1 angeschlossenen Lageplan, in dem der Mietgegenstand rot umrandet ist. Mitvermietet sind der Brückenkran 5 t (Baujahr 2004) samt Kranbahn, die Hallenheizung (Gas-Dunkelstrahler) und die Beleuchtung.",
        "Die Mieterin hat den Mietgegenstand eingehend besichtigt. Er wird in dem Zustand übernommen, der im Übergabeprotokoll (Anlage 2) festgehalten ist.",
    ]),
     ("Verwendungszweck", [
        "Der Mietgegenstand dient der Mieterin zur Lagerung von Stahl, Halbzeug und fertigen Bauteilen, zur Oberflächenbehandlung von Metallteilen durch Strahlen und Pulverbeschichten sowie zur Kommissionierung für Baustellen.",
        "Eine Änderung des Verwendungszwecks bedarf der vorherigen schriftlichen Zustimmung der Vermieterin. Wohnzwecke sind ausgeschlossen.",
    ]),
     ("Mietdauer und Kündigung", [
        "Das Mietverhältnis beginnt am 01.04.2019 und wird auf unbestimmte Zeit abgeschlossen.",
        "Es kann von beiden Vertragsteilen unter Einhaltung einer Kündigungsfrist von zwölf Monaten jeweils zum 31.03. oder 30.09. eines Jahres mit eingeschriebenem Brief aufgekündigt werden.",
        "Die Mieterin verzichtet im Hinblick auf die von ihr geplanten Investitionen darauf, das Mietverhältnis vor dem 31.03.2029 aufzukündigen. Die Vermieterin verzichtet für denselben Zeitraum auf die Kündigung, ausgenommen die Gründe des § 1118 ABGB.",
    ]),
     ("Mietzins", [
        "Der monatliche Hauptmietzins beträgt 5.310,00 EUR (das sind 4,50 EUR je m² Hallenfläche) zuzüglich Umsatzsteuer in gesetzlicher Höhe. Die Vermieterin hat zur Steuerpflicht optiert; die Mieterin erklärt, den Mietgegenstand nahezu ausschließlich für Umsätze zu verwenden, die den Vorsteuerabzug nicht ausschließen.",
        "Der Mietzins ist am Ersten jedes Monats im Voraus fällig und spesenfrei auf das Konto der Vermieterin bei der Volksbank Murfeld, IBAN AT51 9999 7000 0330 1907, zu überweisen. Für die Rechtzeitigkeit ist das Einlangen maßgeblich.",
        "Bei Zahlungsverzug werden Verzugszinsen in der Höhe des § 456 UGB sowie Mahnspesen von 40,00 EUR je Mahnung verrechnet.",
    ]),
     ("Wertsicherung", [
        "Der Hauptmietzins wird auf Grundlage des von der Bundesanstalt Statistik Österreich verlautbarten Verbraucherpreisindex 2015 wertgesichert. Ausgangsbasis ist die für Jänner 2019 verlautbarte Indexzahl von 105,4.",
        "Die Anpassung wird einmal jährlich anhand der Indexzahl für Jänner vorgenommen und gilt ab dem darauf folgenden 1. April. Veränderungen gegenüber der zuletzt herangezogenen Indexzahl bleiben unberücksichtigt, solange sie 5 % nicht übersteigen. Wird diese Schwelle überschritten, so wird die gesamte Veränderung wirksam, und die neue Indexzahl bildet die Grundlage für die nächste Berechnung.",
        "Die Vermieterin gibt die Anpassung schriftlich bekannt. Die Unterlassung der Vorschreibung gilt nicht als Verzicht; eine Nachforderung ist für höchstens drei Jahre zulässig.",
    ]),
     ("Betriebskosten und öffentliche Abgaben", [
        "Die Mieterin trägt die auf den Mietgegenstand entfallenden Betriebskosten und öffentlichen Abgaben im Sinn der §§ 21 bis 24 MRG, insbesondere Grundsteuer, Kanal- und Wassergebühren, Müllabfuhr, Rauchfangkehrer, Gebäudeversicherung (Feuer, Sturm, Haftpflicht), Verwaltungshonorar sowie die Kosten der Beleuchtung und Pflege der Allgemeinflächen des Areals. Der Anteil des Mietgegenstandes beträgt 18,6 %.",
        "Auf diese Kosten leistet die Mieterin gemeinsam mit dem Mietzins ein monatliches Akonto von 890,00 EUR zuzüglich Umsatzsteuer. Die Abrechnung wird jährlich bis 30.06. des Folgejahres gelegt; Nachzahlungen und Guthaben sind binnen 14 Tagen auszugleichen.",
        "Strom und Gas bezieht die Mieterin über eigene Zähler unmittelbar vom Versorger. Die Zählerstände bei Übergabe sind im Übergabeprotokoll vermerkt.",
    ]),
     ("Kaution", [
        "Die Mieterin übergibt bei Unterfertigung eine abstrakte Bankgarantie der Volksbank Murfeld über 22.320,00 EUR (drei Bruttomonatsmieten samt Akonto). Die Garantie muss bis mindestens sechs Monate nach Ende des Mietverhältnisses gültig sein.",
        "Nimmt die Vermieterin die Kaution berechtigt in Anspruch, so hat die Mieterin sie binnen 14 Tagen auf den ursprünglichen Betrag zu ergänzen.",
    ]),
     ("Instandhaltung", [
        "Die Erhaltung von Dach, Fassade, Fundamenten und tragenden Bauteilen sowie der Hauptleitungen bis zum Mietgegenstand obliegt der Vermieterin.",
        "Im Übrigen hält die Mieterin den Mietgegenstand samt Toren, Fenstern, Heizung, Elektroinstallation und Sanitäranlagen auf eigene Kosten in gutem und betriebssicherem Zustand. Sie lässt den Brückenkran jährlich durch einen befugten Prüfer überprüfen und führt das Prüfbuch.",
        "Ernste Schäden des Hauses hat die Mieterin der Verwaltung unverzüglich anzuzeigen. Die Mieterin haftet für alle Schäden, die sie, ihre Leute, Lieferanten oder Kunden schuldhaft verursachen.",
    ]),
     ("Bauliche Veränderungen und Betriebseinrichtungen", [
        "Die Vermieterin stimmt bereits jetzt zu, dass die Mieterin in der Halle eine Strahlkabine, eine Pulverbeschichtungskabine samt Einbrennofen (Gasanschluss bis 350 kW) und die dafür nötige Abluftführung über Dach errichtet. Die Durchdringungen der Dachhaut sind von einem Dachdecker fachgerecht herzustellen und der Verwaltung vorab planlich bekannt zu geben.",
        "Alle weiteren baulichen Veränderungen, das Anbringen von Werbeanlagen und das Aufstellen von Containern im Freien bedürfen der vorherigen schriftlichen Zustimmung der Vermieterin.",
        "Die Mieterin holt alle für ihren Betrieb nötigen behördlichen Bewilligungen, insbesondere die Betriebsanlagengenehmigung, auf eigene Kosten ein und erfüllt die erteilten Auflagen. Die Vermieterin unterfertigt die dafür erforderlichen Ansuchen als Grundeigentümerin.",
    ]),
     ("Versicherung und Haftung", [
        "Die Mieterin versichert ihre Einrichtung, Vorräte und Kundenware auf eigene Kosten gegen Feuer, Sturm, Leitungswasser und Einbruchdiebstahl und unterhält eine Betriebshaftpflichtversicherung mit einer Versicherungssumme von mindestens 3.000.000,00 EUR. Polizzen sind der Verwaltung auf Verlangen vorzulegen.",
        "Die Vermieterin haftet nicht für Schäden an eingebrachten Sachen, es sei denn, sie oder ihre Leute haben den Schaden vorsätzlich oder grob fahrlässig verursacht.",
    ]),
     ("Untervermietung und Unternehmensübergang", [
        "Die gänzliche oder teilweise Untervermietung sowie jede sonstige Überlassung an Dritte ist nur mit schriftlicher Zustimmung der Vermieterin zulässig. Die Zustimmung zur Überlassung an verbundene Unternehmen wird nicht ohne wichtigen Grund verweigert.",
        "Änderungen in den Beteiligungsverhältnissen der Mieterin, durch die sich die rechtlichen und wirtschaftlichen Einflussmöglichkeiten entscheidend ändern, sind der Vermieterin binnen vier Wochen anzuzeigen.",
    ]),
     ("Betreten des Mietgegenstandes", [
        "Die Vermieterin und die Verwaltung dürfen den Mietgegenstand nach Anmeldung zu den üblichen Betriebszeiten betreten, bei Gefahr im Verzug jederzeit. In den letzten sechs Monaten vor Vertragsende ist die Besichtigung mit Interessenten an zwei Werktagen je Woche zu ermöglichen.",
    ]),
     ("Schneeräumung und Streuung", [
        "Die Mieterin übernimmt für die Dauer des Mietverhältnisses die den Liegenschaftseigentümer nach § 93 StVO treffenden Pflichten. Sie hat den Gehsteig entlang der Bahnhofstraße auf der gesamten Länge des Mietgegenstandes (rund 46 Laufmeter) sowie die Zufahrt vom Tor Süd bis zur Ladefläche in der Zeit von 6 bis 22 Uhr von Schnee und Verunreinigungen zu säubern und bei Schnee und Glätte zu bestreuen.",
        "Splitt stellt die Vermieterin in zwei Streugutbehältern beim Tor Süd bereit. Die Verwendung von Streusalz ist wegen der Oberflächenentwässerung in den Forstbach nur auf der Laderampe gestattet.",
        "Die Mieterin hält die Vermieterin aus Ansprüchen Dritter wegen Verletzung dieser Pflichten schad- und klaglos. Die Überwachung des Daches auf Schneewächten und Eiszapfen sowie deren Beseitigung bleibt Sache der Vermieterin.",
    ]),
     ("Umwelt und Abfälle", [
        "Pulverreste, Strahlmittel, Filterstäube und sonstige Abfälle sind in geschlossenen Behältern zu sammeln und nachweislich einem befugten Entsorger zu übergeben. Das Lagern von Abfällen im Freien ist untersagt.",
        "Die Mieterin haftet für Verunreinigungen von Boden und Grundwasser, die aus ihrem Betrieb stammen. Bei Vertragsende kann die Vermieterin auf Kosten der Mieterin eine Bodenuntersuchung an bis zu drei Stellen verlangen, wenn ein begründeter Verdacht besteht.",
    ]),
     ("Rückstellung", [
        "Bei Beendigung des Mietverhältnisses ist der Mietgegenstand geräumt, besenrein und mit sämtlichen Schlüsseln (12 Stück laut Übergabeprotokoll) zurückzustellen.",
        "Strahlkabine, Pulverbeschichtungskabine, Einbrennofen und Abluftanlage sind auf Kosten der Mieterin zu entfernen, die Dachdurchdringungen fachgerecht zu verschließen und die Gasleitung beim Hallenanschluss abzuflanschen, sofern die Vermieterin nicht spätestens drei Monate vor Vertragsende erklärt, die Einrichtungen ohne Ablöse zu übernehmen.",
        "Für jeden Tag der verspäteten Rückstellung gebührt der Vermieterin ein Benützungsentgelt in Höhe von einem Zwanzigstel des zuletzt gültigen Bruttomonatsmietzinses.",
    ]),
     ("Kosten und Gebühren", [
        "Die Kosten der Vertragserrichtung trägt die Vermieterin. Die Rechtsgeschäftsgebühr nach § 33 TP 5 GebG, die von der Verwaltung selbst berechnet und abgeführt wird, trägt die Mieterin; sie beträgt auf Grundlage des dreifachen Jahreswertes 2.678,40 EUR.",
    ]),
     ("Schlussbestimmungen", SCHLUSS)],
    unterschriften("Sankt Veit am Forst, am 12.03.2019", f"{AREAL}", "Achleitner Metallbau GmbH") + [
        "", "===", "# Anlage 2: Übergabeprotokoll", "",
        "Objekt: Bahnhofstraße 31, 8472 Sankt Veit am Forst. Übergabe am 29.03.2019, 9:00 Uhr.",
        "Anwesend: Ing. Hubert Pongratz (Verwaltung), Gerhard Achleitner, Ing. Thomas Wurzinger (Mieterin).", "",
        "| Gegenstand | Zustand, Anmerkung |",
        "| Hallenboden | Industrieestrich, zwei Risse bei Achse 4 (je rund 2 m), Ölflecken bei Tor 1 |",
        "| Sektionaltor 1 | funktionsfähig, Dichtlippe unten beschädigt, wird von der Vermieterin bis 30.04.2019 getauscht |",
        "| Sektionaltor 2 | funktionsfähig, Handkette fehlt |",
        "| Brückenkran 5 t | letzte Prüfung 11/2018 ohne Mängel, Prüfbuch übergeben |",
        "| Gas-Dunkelstrahler (6 Stück) | in Betrieb genommen, Strahler 5 zündet verzögert |",
        "| Sanitärräume | gebrauchsfähig, Fliesen im Duschraum teilweise gesprungen |",
        "| Dach, Lichtbänder | keine Feuchtigkeitsspuren sichtbar, Lichtband Ost vergilbt |",
        "| Ladefläche außen | Asphalt mit Flickstellen, Einlaufgitter verbogen |", "",
        "Zählerstände: Strom Zähler Nr. 1 EMH 0007 4419: 48.212 kWh; Gas Zähler Nr. G25-771903: 106.455 m³; Wasser: 2.318 m³.",
        "Schlüssel: 4 Stück Hallentüre, 2 Stück Anbau, 2 Stück Tor Süd, 4 Stück Schlüsselschalter Sektionaltore, zusammen 12 Stück.",
        "Die Mieterin bestätigt die Übernahme. Die angeführten Vorschäden gehen nicht zu ihren Lasten.",
        "", "===", "# Anlage 3: Arealordnung Bahnhofsareal", "",
        "1. Die Zufahrt für Lastkraftwagen erfolgt ausschließlich über das Tor Süd (Bahnhofstraße). Das Tor Nord an der Gleisseite bleibt den Einsatzfahrzeugen vorbehalten.",
        "2. Auf dem gesamten Areal gilt Schrittgeschwindigkeit. Das Abstellen von Fahrzeugen und Anhängern ist nur auf den zugewiesenen Flächen gestattet; die Feuerwehrzufahrt entlang der Ostseite ist in einer Breite von 3,50 m freizuhalten.",
        "3. Lade- und Rangiertätigkeiten im Freien sind werktags von 6 bis 20 Uhr gestattet. An Sonn- und Feiertagen ruhen sie.",
        "4. Das Tor Süd wird um 22 Uhr geschlossen. Wer später ein- oder ausfährt, verschließt es mit dem eigenen Schlüssel.",
        "5. Müll- und Wertstoffbehälter stehen auf der Sammelinsel neben Objekt 29. Gewerbliche Abfälle der Mieter gehören nicht in diese Behälter.",
        "6. Die Verwaltung ist werktags von 8 bis 12 Uhr unter 03453 555 218 erreichbar, bei Gebrechen außerhalb dieser Zeit unter der Notrufnummer 0664 555 02 18.",
    ]), pt=11, titel="Mietvertrag Bahnhofstraße 31", fusszeile="Mietvertrag Bahnhofstraße 31 · Bahnhofsareal Sankt Veit Liegenschafts GmbH / Achleitner Metallbau GmbH")


def wertsicherung(jahr, datum, basis, neu_index, pct, alt, neu, bk_alt, bk_neu, abrechnung, zusatz=""):
    """Jährliches Schreiben der Hausverwaltung zur Wertsicherung (Serie 2022 bis 2025)."""
    erhoeht = neu != alt
    abs_ = [
        "Sehr geehrte Frau Mag. Achleitner-Roth,",
        f"gemäß § 5 des Mietvertrages vom 12.03.2019 ist der Hauptmietzins für das Objekt Bahnhofstraße 31 nach dem Verbraucherpreisindex 2015 wertgesichert. Die zuletzt herangezogene Indexzahl beträgt {basis}. Für Jänner {jahr} hat die Statistik Österreich die Indexzahl {neu_index} verlautbart. Das entspricht einer Veränderung von {pct} %.",
    ]
    if erhoeht:
        abs_.append(f"Die vertragliche Schwelle von 5 % ist damit überschritten. Der monatliche Hauptmietzins beträgt daher ab 01.04.{jahr} {eur(neu)} EUR netto (bisher {eur(alt)} EUR), zuzüglich 20 % Umsatzsteuer somit {eur(round(neu * 1.2, 2))} EUR. Neue Berechnungsgrundlage ist die Indexzahl {neu_index}.")
    else:
        abs_.append(f"Die vertragliche Schwelle von 5 % ist damit nicht überschritten. Der monatliche Hauptmietzins bleibt für das Mietjahr ab 01.04.{jahr} unverändert bei {eur(alt)} EUR netto, zuzüglich 20 % Umsatzsteuer somit {eur(round(alt * 1.2, 2))} EUR. Berechnungsgrundlage bleibt die Indexzahl {basis}; die Veränderung wird bei der nächsten Anpassung mitgerechnet.")
    if bk_neu != bk_alt:
        abs_.append(f"Das monatliche Akonto für Betriebskosten und öffentliche Abgaben wird auf Grund der Abrechnung des Vorjahres ab demselben Tag von {eur(bk_alt)} EUR auf {eur(bk_neu)} EUR netto angehoben.")
    else:
        abs_.append(f"Das monatliche Akonto für Betriebskosten und öffentliche Abgaben bleibt mit {eur(bk_alt)} EUR netto unverändert.")
    abs_.append(abrechnung)
    if zusatz:
        abs_.append(zusatz)
    abs_.append("Wir ersuchen Sie, Ihren Dauerauftrag rechtzeitig anzupassen. Für Rückfragen steht Ihnen Frau Dorner in unserer Buchhaltung gerne zur Verfügung.")
    return brief(PONGRATZ, EMPF + ["z. H. Frau Mag. Sabine Achleitner-Roth"], f"Sankt Veit am Forst, {datum}",
                 f"Bahnhofstraße 31 · Wertsicherung des Hauptmietzinses {jahr} · Objekt-Nr. 31/02",
                 abs_, "Mit freundlichen Grüßen\n\nIng. Hubert Pongratz\nHausverwaltung Pongratz & Söhne OG\nfür die Bahnhofsareal Sankt Veit Liegenschafts GmbH")


dok(M + "Wertsicherung_2022.pdf", "scan", wertsicherung(
    2022, "17.03.2022", "105,4", "111,7", "6,0", 5310.00, 5628.60, 890.00, 940.00,
    "Die Betriebskostenabrechnung 2021 liegt bei. Sie schließt mit einer Nachzahlung von 412,36 EUR brutto, die wir mit der Aprilvorschreibung einheben."),
    stempel="EINGELANGT|21. März 2022|Achleitner Metallbau")
dok(M + "Mietzinsanpassung_Pongratz_2023.pdf", "scan", wertsicherung(
    2023, "14.03.2023", "111,7", "121,6", "8,9", 5628.60, 6129.55, 940.00, 1020.00,
    "Die Betriebskostenabrechnung 2022 liegt bei. Sie schließt mit einem Guthaben von 188,20 EUR brutto, das wir auf die Aprilvorschreibung anrechnen.",
    "Der starke Anstieg des Akontos geht auf die Gebäudeversicherung (plus 11 %) und die neue Kanalbenützungsgebühr der Gemeinde zurück."),
    guete="schlecht", stempel="EINGELANGT|16. März 2023|Achleitner Metallbau")
dok(M + "Wertsicherung_Miete_2024.pdf", "scan", wertsicherung(
    2024, "12.03.2024", "121,6", "128,2", "5,4", 6129.55, 6460.55, 1020.00, 1020.00,
    "Die Betriebskostenabrechnung 2023 liegt bei. Sie schließt mit einer Nachzahlung von 1.036,90 EUR brutto, die wir mit der Aprilvorschreibung einheben.",
    "Das Entgelt für die Freifläche laut Nachtrag Nr. 1 (465,00 EUR netto) ist bis 30.06.2025 nicht wertgesichert und bleibt unverändert."),
    stempel="EINGELANGT|14. März 2024|Achleitner Metallbau")
dok(M + "scan_0164.pdf", "scan", wertsicherung(
    2025, "11.03.2025", "128,2", "132,2", "3,1", 6460.55, 6460.55, 1020.00, 1075.00,
    "Die Betriebskostenabrechnung 2024 liegt bei. Sie schließt mit einer Nachzahlung von 274,15 EUR brutto, die wir mit der Aprilvorschreibung einheben.",
    "Das Entgelt für die Freifläche laut Nachtrag Nr. 1 wird ab 01.07.2025 in die Wertsicherung einbezogen; dazu erhalten Sie im Juni ein eigenes Schreiben."),
    nn=True, stempel="EINGELANGT|13. März 2025|Achleitner Metallbau")

dok(M + "Nachtrag1_Mietvertrag.docx", "docx", "\n".join([
    "# Nachtrag Nr. 1 zum Mietvertrag vom 12.03.2019", "",
    f"zwischen der {AREAL} (Vermieterin), vertreten durch die Hausverwaltung Pongratz & Söhne OG, und der Achleitner Metallbau GmbH (Mieterin).", "",
    "## 1. Erweiterung des Mietgegenstandes",
    "Mit Wirkung vom 01.07.2023 wird der Mietgegenstand um die an die Ostseite des Objektes Bahnhofstraße 31 angrenzende, asphaltierte und eingezäunte Freifläche im Ausmaß von 310 m² (Teilfläche des Grundstücks Nr. 412/9, im angeschlossenen Plan blau schraffiert) erweitert.",
    "Die Freifläche dient der Zwischenlagerung von Stahlbauteilen vor und nach der Feuerverzinkung auf Gestellen und Kanthölzern. Stapelhöhe höchstens 2,50 m. Die Feuerwehrzufahrt laut Arealordnung bleibt frei.", "",
    "## 2. Entgelt",
    "Für die Freifläche wird ein monatliches Entgelt von 465,00 EUR (1,50 EUR je m²) zuzüglich Umsatzsteuer vereinbart, fällig gemeinsam mit dem Hauptmietzins. Ein Akonto auf Betriebskosten wird für die Freifläche nicht eingehoben.",
    "Das Entgelt ist bis 30.06.2025 ein Fixbetrag. Danach gilt § 5 des Mietvertrages sinngemäß, Ausgangsbasis ist die Indexzahl für Jänner 2025.", "",
    "## 3. Einfriedung und Tor",
    "Die Mieterin errichtet auf eigene Kosten ein zweiflügeliges Tor (Breite 6 m) in der bestehenden Einfriedung zur Ladefläche. Bei Vertragsende verbleibt das Tor ohne Ablöse im Eigentum der Vermieterin.", "",
    "## 4. Dauer",
    "Die Erweiterung teilt das rechtliche Schicksal des Mietvertrages. Die Mieterin kann die Freifläche allein unter Einhaltung einer Frist von drei Monaten zum Ende eines Kalendervierteljahres zurückgeben, erstmals zum 30.06.2025.", "",
    "## 5. Sonstiges",
    "Alle übrigen Bestimmungen des Mietvertrages bleiben unverändert aufrecht und gelten auch für die Freifläche. Die Kaution wird nicht erhöht.", "",
    "Sankt Veit am Forst, am 20.06.2023", "",
    "Ing. Hubert Pongratz (für die Vermieterin)          Gerhard Achleitner (für die Mieterin)",
]), autor="H. Pongratz", titel="Nachtrag 1")

dok(M + "Bestandvertrag_Stellplaetze_Gemeinde.pdf", "pdf", paragrafen(
    "Bestandvertrag über Abstellflächen",
    ["abgeschlossen zwischen", "Gemeinde Sankt Veit am Forst, Hauptplatz 1, 8472 Sankt Veit am Forst, vertreten durch den Bürgermeister Ing. Reinhold Kogler (im Folgenden: Gemeinde)",
     "und", f"{AM_PARTEI} (im Folgenden: Bestandnehmerin)"],
    [("Gegenstand", [
        "Die Gemeinde überlässt der Bestandnehmerin auf dem gemeindeeigenen Grundstück Nr. 388/2, KG Sankt Veit, gegenüber dem Betriebsgelände Industriestraße 8, eine geschotterte Teilfläche von rund 300 m² zur Nutzung als Parkplatz für 12 Personenkraftwagen ihrer Beschäftigten.",
        "Das Abstellen von Lastkraftwagen, Anhängern, Containern und Material ist nicht gestattet.",
    ]),
     ("Dauer", [
        "Das Bestandverhältnis beginnt am 01.05.2022 und wird auf unbestimmte Zeit abgeschlossen. Es kann von beiden Teilen zum Ende eines jeden Kalenderjahres mit dreimonatiger Frist aufgekündigt werden.",
        "Die Gemeinde kann den Vertrag mit einer Frist von sechs Wochen auflösen, wenn sie die Fläche für den geplanten Geh- und Radweg entlang des Forstbaches benötigt.",
    ]),
     ("Bestandzins", [
        "Der Bestandzins beträgt 30,00 EUR je Stellplatz und Monat, das sind 360,00 EUR monatlich, und wird vierteljährlich im Vorhinein vorgeschrieben. Der Betrag ist nach dem Verbraucherpreisindex 2020 wertgesichert.",
    ]),
     ("Erhaltung", [
        "Die Bestandnehmerin hält die Fläche sauber, ergänzt bei Bedarf die Schotterdecke und stellt an der Einfahrt eine Tafel mit der Aufschrift „Nur für Beschäftigte der Achleitner Metallbau GmbH“ auf. Die Beleuchtung stellt die Gemeinde über die bestehende Straßenlaterne bei. Ein Winterdienst durch die Gemeinde findet auf der Fläche nicht statt.",
    ]),
     ("Schlussbestimmungen", SCHLUSS[:2])],
    unterschriften("Sankt Veit am Forst, am 26.04.2022", "Gemeinde Sankt Veit am Forst", "Achleitner Metallbau GmbH")),
    titel="Bestandvertrag Stellplätze")

# ===========================================================================
# Verträge/Leasing (Serie: vier Verträge derselben Leasinggeberin)
# ===========================================================================
L = V + "Leasing/"
STYRIA = "Styria Mobilien Leasing GmbH, Joanneumring 55, 8010 Graz, FN 907712 s (im Folgenden: Leasinggeberin)"
LEASING_ALLGEMEIN = [
    ("Eigentum, Standort und Nutzung", [
        "Das Leasingobjekt bleibt während der gesamten Vertragsdauer Eigentum der Leasinggeberin. Die Leasingnehmerin darf es weder veräußern noch verpfänden oder Dritten überlassen und hält es von Zugriffen Dritter frei.",
        "Die Leasingnehmerin hält das Leasingobjekt in betriebssicherem Zustand, lässt alle vom Hersteller vorgeschriebenen Wartungen termingerecht durch eine Fachwerkstätte durchführen und trägt sämtliche Kosten des Betriebs.",
    ]),
    ("Gefahrtragung und Versicherung", [
        "Die Gefahr des zufälligen Untergangs, des Verlusts und der Beschädigung trägt ab Übernahme die Leasingnehmerin. Solche Ereignisse entbinden nicht von der Zahlung der Leasingentgelte.",
        "Die Leasingnehmerin versichert das Leasingobjekt für die Vertragsdauer auf eigene Kosten zum Neuwert und vinkuliert die Versicherung zugunsten der Leasinggeberin. Die Vinkulierungsbestätigung ist binnen vier Wochen ab Übernahme vorzulegen.",
    ]),
    ("Vorzeitige Auflösung", [
        "Eine ordentliche Kündigung vor Ablauf der vereinbarten Vertragsdauer ist ausgeschlossen.",
        "Die Leasinggeberin kann den Vertrag mit sofortiger Wirkung auflösen, wenn die Leasingnehmerin mit zwei Leasingentgelten in Verzug ist, das Leasingobjekt vertragswidrig verwendet oder über ihr Vermögen ein Insolvenzverfahren eröffnet wird. In diesem Fall werden die abgezinsten restlichen Entgelte samt Restwert fällig; der Verwertungserlös wird angerechnet.",
    ]),
    ("Vertragsende", [
        "Bei Vertragsende ist das Leasingobjekt gereinigt und mit allen Unterlagen zurückzugeben oder von der Leasingnehmerin zum kalkulierten Restwert zu erwerben. Die Leasinggeberin hat das Recht, der Leasingnehmerin das Objekt zum Restwert anzudienen. Übermäßige Abnützung wird nach Gutachten verrechnet.",
    ]),
]


def leasing(nr, objekt, lieferant, wert, dauer, beginn, ende, anzahlung, rate, restwert, besonderes, datum):
    return paragrafen(
        f"Leasingvertrag Nr. {nr} (Restwertleasing)",
        ["zwischen", STYRIA, "und", f"{AM_PARTEI} (im Folgenden: Leasingnehmerin)"],
        [("Leasingobjekt", [objekt, f"Lieferant: {lieferant}. Anschaffungswert {eur(wert)} EUR netto."]),
         ("Vertragsdauer", [
             f"Der Leasingvertrag wird auf die Dauer von {dauer} Monaten abgeschlossen. Er beginnt am {beginn} und endet am {ende}, ohne dass es einer Kündigung bedarf."]),
         ("Leasingentgelt", [
             f"Die Leasingnehmerin leistet bei Übernahme eine Anzahlung (Mietvorauszahlung) von {eur(anzahlung)} EUR netto.",
             f"Das monatliche Leasingentgelt beträgt {eur(rate)} EUR netto und wird jeweils am Ersten eines Monats mittels SEPA-Lastschrift vom Konto IBAN AT22 9999 7000 0815 4400 eingezogen.",
             f"Der kalkulierte Restwert bei Vertragsende beträgt {eur(restwert)} EUR netto.",
             "Das Leasingentgelt ist an den 3-Monats-EURIBOR gebunden. Es wird vierteljährlich angepasst, wenn sich der Referenzzinssatz gegenüber dem Stand bei Vertragsabschluss um mehr als 0,25 Prozentpunkte verändert.",
             f"Einmalige Bearbeitungsgebühr 240,00 EUR; Rechtsgeschäftsgebühr laut Gebührengesetz zu Lasten der Leasingnehmerin."]),
         ("Besondere Vereinbarungen", besonderes),
         *LEASING_ALLGEMEIN,
         ("Schlussbestimmungen", SCHLUSS[:2] + ["Es gilt österreichisches Recht. Gerichtsstand ist Graz."])],
        unterschriften(f"Graz / Sankt Veit am Forst, am {datum}", "Styria Mobilien Leasing GmbH", "Achleitner Metallbau GmbH"))


dok(L + "Leasingvertrag_Laserschneidanlage.pdf", "pdf", leasing(
    "L-2022-30417",
    "Faserlaser-Schneidanlage 6 kW, Arbeitsbereich 3.000 × 1.500 mm, mit Wechseltisch, Absaug- und Filteranlage, Kühlaggregat und Programmierplatz. Hersteller-Seriennummer FL6-22-0881, Baujahr 2022. Standort: Industriestraße 8, Halle 1.",
    "Brightforge Tooling Ltd., Sheffield", 498000.00, 72, "01.10.2022", "30.09.2028", 50000.00, 6840.00, 49800.00,
    ["Die Anlage wird mit Mitteln der Wirtschaftsförderung angeschafft. Die Leasinggeberin erklärt, die Anlage während der Behaltefrist nicht vom Standort abzuziehen, solange die Leasingnehmerin ihre Pflichten erfüllt.",
     "Die Leasingnehmerin schließt für die gesamte Vertragsdauer eine Maschinenbruchversicherung ab und einen Wartungsvertrag mit einem vom Hersteller autorisierten Servicebetrieb.",
     "Ein Standortwechsel bedarf der vorherigen schriftlichen Zustimmung der Leasinggeberin."],
    "19.08.2022"), pt=10.5, titel="Leasingvertrag L-2022-30417")
dok(L + "Leasingvertrag_Stapler.pdf", "pdf", leasing(
    "L-2023-31102",
    "Elektro-Gabelstapler, Tragfähigkeit 3,5 t, Triplex-Hubgerüst 4,70 m, Seitenschieber, Lithium-Ionen-Batterie 80 V mit Ladegerät, Vollkabine. Fahrgestellnummer E35-7719-K, Baujahr 2023. Standort: Bahnhofstraße 31.",
    "Fördertechnik Wallner GmbH, Graz", 36400.00, 60, "01.03.2023", "29.02.2028", 3000.00, 612.00, 5500.00,
    ["Die wiederkehrende Prüfung nach § 8 Arbeitsmittelverordnung lässt die Leasingnehmerin jährlich durchführen; die Prüfbefunde sind bei Rückgabe zu übergeben.",
     "Die Nutzung ist mit 1.200 Betriebsstunden je Jahr kalkuliert. Mehrstunden werden bei Vertragsende mit 2,10 EUR je Stunde verrechnet.",
     "Die Batterie ist vom Verschleiß nicht ausgenommen; bei Rückgabe muss sie mindestens 70 % der Nennkapazität aufweisen."],
    "08.02.2023"), pt=10.5, titel="Leasingvertrag L-2023-31102")
dok(L + "scan_0139.pdf", "scan", leasing(
    "L-2024-32290",
    "Pritschenwagen mit Doppelkabine und Ladekran, zulässiges Gesamtgewicht 3,5 t, Dieselmotor 120 kW, Allrad, Alupritsche 2.900 mm, Heckladekran 990 kg, Anhängevorrichtung. Fahrgestellnummer ZX7PRD35A00291744, Erstzulassung 05/2024, Kennzeichen MF-733 AM.",
    "Nutzfahrzeuge Sattler GmbH, Murfeld", 52300.00, 48, "01.06.2024", "31.05.2028", 6000.00, 728.00, 15700.00,
    ["Die vereinbarte Fahrleistung beträgt 25.000 km je Jahr, insgesamt 100.000 km. Mehrkilometer werden bei Vertragsende mit 0,09 EUR je Kilometer verrechnet, Minderkilometer mit 0,04 EUR vergütet; eine Abweichung bis 2.500 km bleibt außer Ansatz.",
     "Die Leasingnehmerin schließt eine Vollkaskoversicherung mit einem Selbstbehalt von höchstens 600,00 EUR ab. Die motorbezogene Versicherungssteuer trägt die Leasingnehmerin.",
     "Der Ladekran ist jährlich nach § 8 Arbeitsmittelverordnung zu prüfen. Aufbauten und Beklebungen sind bei Rückgabe rückstandsfrei zu entfernen."],
    "14.05.2024"), nn=True, stempel="KOPIE|Original bei SAR")
dok(L + "Leasingvertrag_Abkantpresse.pdf", "pdf", leasing(
    "L-2024-32655",
    "CNC-Abkantpresse, Presskraft 220 t, Abkantlänge 4.100 mm, 6-Achs-Hinteranschlag, hydraulische Werkzeugklemmung, Lasersicherheitssystem, Biegehilfen. Hersteller-Seriennummer PB220-24-0317, Baujahr 2024. Standort: Industriestraße 8, Halle 2.",
    "Brightforge Tooling Ltd., Sheffield", 128000.00, 60, "01.11.2024", "31.10.2029", 12800.00, 2190.00, 12800.00,
    ["Die Leasingnehmerin nimmt die bestehende Maschinenbruchversicherung um dieses Objekt auf und legt den Nachtrag zur Polizze vor.",
     "Die Abnahme beim Hersteller und die Inbetriebnahme am Standort werden von der Leasingnehmerin im Namen der Leasinggeberin durchgeführt. Mit Unterfertigung der Übernahmebestätigung beginnt die Zahlungspflicht.",
     "Ein Standortwechsel bedarf der vorherigen schriftlichen Zustimmung der Leasinggeberin."],
    "22.10.2024"), pt=10.5, titel="Leasingvertrag L-2024-32655")

dok(V + "Übersicht_laufende_Verträge.xlsx", "xlsx", blaetter=[("Register", [
    ["Vertragsregister Achleitner Metallbau GmbH", None, None, None, None, None, None, None],
    ["Stand 15.01.2025, geführt von R. Temmel. Originale im Tresor Büro SAR, Kopien im Ordner Verträge."],
    [],
    ["lfd. Nr.", "Vertragspartner", "Art", "Gegenstand", "Beginn", "Laufzeit bis", "Kündigungsfrist", "zuständig", "Wiedervorlage"],
    ["V-001", "Bahnhofsareal Sankt Veit Liegenschafts GmbH", "Miete", "Betriebsobjekt Bahnhofstraße 31", "01.04.2019", "unbefristet, Verzicht bis 31.03.2029", "12 Monate zum 31.03./30.09.", "SAR", "01.02.2028"],
    ["V-002", "Bahnhofsareal Sankt Veit Liegenschafts GmbH", "Miete, Nachtrag 1", "Freifläche Ost", "01.07.2023", "wie V-001", "3 Monate zum Quartal", "SAR", "01.03.2025"],
    ["V-003", "Gemeinde Sankt Veit am Forst", "Bestand", "Parkplatz Beschäftigte", "01.05.2022", "unbefristet", "3 Monate zum Jahresende", "RT", "01.09.2025"],
    ["V-004", "Styria Mobilien Leasing GmbH", "Leasing", "Laserschneidanlage", "01.10.2022", "30.09.2028", "keine ordentliche", "SAR", "01.04.2028"],
    ["V-005", "Styria Mobilien Leasing GmbH", "Leasing", "Gabelstapler elektrisch", "01.03.2023", "29.02.2028", "keine ordentliche", "SAR", "01.09.2027"],
    ["V-006", "Styria Mobilien Leasing GmbH", "Leasing", "Pritschenwagen mit Ladekran", "01.06.2024", "31.05.2028", "keine ordentliche", "SAR", "01.12.2027"],
    ["V-007", "Styria Mobilien Leasing GmbH", "Leasing", "Abkantpresse", "01.11.2024", "31.10.2029", "keine ordentliche", "SAR", "01.05.2029"],
    ["V-008", "Lasertec Alpin Service GmbH", "Wartung", "Laserschneidanlage", "01.01.2023", "31.12.2025, dann jährlich", "3 Monate zum Jahresende", "TW", "01.08.2025"],
    ["V-009", "Krantechnik Steirerland GmbH", "Wartung", "Hallenkrane und Hebezeuge", "01.01.2021", "jährlich", "3 Monate zum Jahresende", "TW", "01.08.2025"],
    ["V-010", "Druckluft Ranftl GmbH", "Wartung", "Kompressoren und Trockner", "01.07.2022", "jährlich", "2 Monate zum 30.06.", "EH", "01.03.2025"],
    ["V-011", "Verzinkerei Obersteier GmbH", "Rahmenvertrag", "Feuerverzinken", "01.03.2024", "28.02.2026", "6 Monate, erstmals zum 28.02.2026", "JF", "01.07.2025"],
    ["V-012", "Stahlhandel Murtal GmbH", "Jahreskonditionen", "Walzstahl, Bleche, Rohre", "01.01.2024", "31.12.2024", "läuft aus", "JF", "erledigt, Folgevertrag offen"],
    ["V-013", "Schweißtechnik Hirschmugl KG", "Liefervertrag", "Gase und Tank", "01.01.2023", "31.12.2027", "6 Monate zum Laufzeitende", "JF", "01.05.2027"],
    ["V-014", "Kranverleih Hödl GmbH", "Konditionen", "Mobilkrane, Bühnen", "01.01.2024", "31.12.2025", "keine", "KL", "01.10.2025"],
    ["V-015", "Brightforge Tooling Ltd.", "Master Supply Agreement", "Maschinen, Service, Ersatzteile", "01.06.2022", "31.05.2029 (Amendment 1)", "6 Monate", "TW", "01.10.2028"],
    ["V-016", "Energie Murfeld GmbH", "Energielieferung", "Strom Industriestraße und Bahnhofstraße", "01.01.2024", "31.12.2025", "läuft aus", "SAR", "01.06.2025"],
    ["V-017", "Büromaschinen Neuhold GmbH", "Miete", "Multifunktionsgerät Büro", "01.09.2020", "31.08.2025", "gekündigt", "RT", "erledigt"],
    ["V-018", "Altmetall Friesacher GmbH", "Entsorgung", "Schrott, Späne", "01.02.2023", "unbefristet", "3 Monate", "EH", "01.11.2025"],
    ["V-019", "Glanzwerk Gebäudeservice GmbH", "Dienstleistung", "Reinigung Verwaltung", "01.10.2023", "unbefristet", "1 Monat zum Monatsende", "RT", "keine"],
    ["V-020", "Stahlmontagen Krainer GmbH", "Subunternehmer", "Montage P-2024-015", "02.09.2024", "Projektende", "laut Vertrag", "KL", "erledigt"],
    ["V-021", "Murfelder Versicherung AG", "Versicherungen", "siehe eigene Übersicht", "", "", "3 Monate zur Hauptfälligkeit", "SAR", "01.09.2025"],
])], autor="R. Temmel")

# ===========================================================================
# Verträge/Wartung
# ===========================================================================
W = V + "Wartung/"
WARTUNG_ALLGEMEIN = [
    ("Pflichten der Auftraggeberin", [
        "Die Auftraggeberin gewährt dem Servicepersonal zum vereinbarten Termin freien Zugang, stellt Strom, Druckluft und eine eingewiesene Ansprechperson bei und hält die Anlagen für die Dauer der Arbeiten außer Betrieb.",
        "Störungen meldet die Auftraggeberin unverzüglich unter Angabe der Anlagennummer.",
    ]),
    ("Gewährleistung und Haftung", [
        "Die Auftragnehmerin leistet für ihre Arbeiten sechs Monate und für eingebaute Teile zwölf Monate Gewähr. Für leichte Fahrlässigkeit haftet sie nur bis zur Höhe der Jahrespauschale; die Haftung für Produktionsausfall und entgangenen Gewinn ist ausgeschlossen.",
    ]),
]

dok(W + "Wartungsvertrag_Laser_Lasertec.pdf", "pdf", paragrafen(
    "Wartungsvertrag Nr. WV-23-0118",
    ["zwischen", "Lasertec Alpin Service GmbH, Technologiepark 6, 8141 Premstätten, autorisierter Servicepartner von Brightforge Tooling Ltd. (im Folgenden: Auftragnehmerin)",
     "und", f"{AM_PARTEI} (im Folgenden: Auftraggeberin)"],
    [("Gegenstand", [
        "Gegenstand ist die vorbeugende Wartung der Faserlaser-Schneidanlage 6 kW, Seriennummer FL6-22-0881, samt Wechseltisch, Kühlaggregat und Filteranlage am Standort Industriestraße 8.",
        "Die Wartung findet zweimal jährlich statt, jeweils im März und im September, und umfasst die Arbeiten laut Herstellercheckliste: Reinigung und Prüfung des Strahlwegs, Tausch der Schutzgläser, Kontrolle von Schneidkopf und Düsenzentrierung, Kühlwasserwechsel, Filtertausch, Schmierung der Achsen, Prüfung der Sicherheitseinrichtungen und Softwarestand.",
    ]),
     ("Entgelt", [
        "Die Jahrespauschale beträgt 7.900,00 EUR netto und umfasst Arbeitszeit, Anfahrt und Kleinmaterial. Verschleiß- und Ersatzteile werden nach der jeweils gültigen Preisliste abzüglich 12 % Vertragsrabatt verrechnet.",
        "Die Pauschale wird im Jänner für das laufende Jahr in Rechnung gestellt und ist nach dem Verbraucherpreisindex 2020 wertgesichert.",
    ]),
     ("Störungsbehebung", [
        "Bei Störungen steht die Hotline werktags von 7 bis 18 Uhr zur Verfügung. Die Auftragnehmerin beginnt binnen acht Arbeitsstunden ab Meldung mit der Ferndiagnose und ist bei Stillstand der Anlage spätestens am nächsten Werktag vor Ort.",
        "Einsätze zur Störungsbehebung werden mit 138,00 EUR je Technikerstunde und einer Anfahrtspauschale von 95,00 EUR verrechnet.",
    ]),
     ("Laufzeit", [
        "Der Vertrag beginnt am 01.01.2023 und läuft bis 31.12.2025. Er verlängert sich jeweils um ein Jahr, wenn er nicht drei Monate vor Ablauf schriftlich gekündigt wird.",
    ]),
     *WARTUNG_ALLGEMEIN,
     ("Schlussbestimmungen", SCHLUSS[:2])],
    unterschriften("Premstätten, am 06.12.2022", "Lasertec Alpin Service GmbH", "Achleitner Metallbau GmbH")),
    titel="Wartungsvertrag Laser")

dok(W + "scan_0057.pdf", "scan", paragrafen(
    "Wartungs- und Prüfvertrag Nr. 2021/044",
    ["zwischen", "Krantechnik Steirerland GmbH, Gewerbezeile 19, 8600 Bruck an der Mur (im Folgenden: Auftragnehmerin)",
     "und", f"{AM_PARTEI} (im Folgenden: Auftraggeberin)"],
    [("Gegenstand", [
        "Gegenstand ist die jährliche wiederkehrende Prüfung nach § 8 Arbeitsmittelverordnung und die Wartung folgender Krane und Hebezeuge: Brückenkran 10 t Halle 1 (Anlage K1), Brückenkran 5 t Halle 1 (K2), Brückenkran 6,3 t Halle 2 (K3), Brückenkran 5 t Bahnhofstraße 31 (K4), zwei Säulenschwenkkrane 500 kg (S1, S2), 14 Kettenzüge und Lastaufnahmemittel laut Liste.",
        "Die Prüfung umfasst Tragwerk, Kranbahn, Fahr- und Hubwerke, Seile und Ketten, Bremsen, Endschalter, Überlastsicherung und Steuerung sowie die Eintragung in das Prüfbuch. Der Termin liegt jeweils in der Kalenderwoche 46.",
    ]),
     ("Entgelt", [
        "Die Jahrespauschale beträgt 1.960,00 EUR netto. Darin enthalten sind Prüfung, Schmierstoffe und Anfahrt. Mängelbehebungen und Ersatzteile werden nach Aufwand zum Stundensatz von 96,00 EUR angeboten und erst nach Freigabe durchgeführt.",
    ]),
     ("Laufzeit", [
        "Der Vertrag beginnt am 01.01.2021 und wird auf ein Jahr geschlossen. Er verlängert sich jeweils um ein weiteres Jahr, wenn er nicht drei Monate vor Jahresende schriftlich gekündigt wird.",
    ]),
     *WARTUNG_ALLGEMEIN],
    unterschriften("Bruck an der Mur, am 02.12.2020", "Krantechnik Steirerland GmbH", "Achleitner Metallbau GmbH")),
    nn=True)

dok(W + "Wartungsvertrag_Druckluft.docx", "docx", paragrafen(
    "Servicevertrag Druckluftstation",
    ["zwischen", "Druckluft Ranftl GmbH, Mühlweg 2, 8430 Kaindorf (im Folgenden: Auftragnehmerin)",
     "und", f"{AM_PARTEI} (im Folgenden: Auftraggeberin)"],
    [("Gegenstand", [
        "Gegenstand ist die Wartung der Druckluftstation Industriestraße 8: Schraubenkompressor 37 kW (drehzahlgeregelt), Schraubenkompressor 22 kW (Reserve), Kältetrockner, Druckbehälter 2.000 l, Filterstrecke und Kondensatableiter, sowie des Kolbenkompressors 7,5 kW am Standort Bahnhofstraße 31.",
        "Die Wartung findet nach Betriebsstunden statt, mindestens aber einmal jährlich im Juli während des Betriebsurlaubs: Öl- und Filterwechsel, Tausch der Abscheidepatrone, Riemen- und Kupplungskontrolle, Leckagemessung im Netz, Funktionsprüfung der Sicherheitsventile.",
        "Die wiederkehrende Prüfung der Druckbehälter durch die Kesselprüfstelle ist nicht Gegenstand dieses Vertrages; die Auftragnehmerin erinnert rechtzeitig an die Fälligkeit (nächste innere Prüfung 2027).",
    ]),
     ("Entgelt", [
        "Die Jahrespauschale beträgt 2.340,00 EUR netto einschließlich Öl, Filter und Anfahrt. Notdiensteinsätze außerhalb der Geschäftszeit werden mit 100 % Zuschlag verrechnet.",
    ]),
     ("Laufzeit", [
        "Der Vertrag beginnt am 01.07.2022 und verlängert sich jährlich, wenn er nicht zwei Monate vor dem 30.06. gekündigt wird.",
    ]),
     *WARTUNG_ALLGEMEIN],
    unterschriften("Kaindorf, am 20.06.2022", "Druckluft Ranftl GmbH", "Achleitner Metallbau GmbH")),
    autor="Druckluft Ranftl", titel="Servicevertrag")

# ===========================================================================
# Verträge/Sonstige
# ===========================================================================
S = V + "Sonstige/"
ENERGIE = absender("Energie Murfeld GmbH", "Strom · Erdgas · Fernwärme", "Kraftwerkstraße 1, 8470 Murfeld",
                   "Geschäftskunden: 03452 555 700 · gewerbe@energie-murfeld.example")
dok(S + "Energieliefervertrag_Strom_2024-2025.pdf", "pdf", "\n".join(ENERGIE["kopf"] + [
    "", "# Stromliefervertrag Gewerbe Fix 24", "", ">> Vertragsnummer: GK-0044817", ">> Kundennummer: 2007713", "",
    "Kunde: Achleitner Metallbau GmbH, Industriestraße 8, 8472 Sankt Veit am Forst", "",
    "## 1. Lieferstellen",
    "| Lieferstelle | Zählpunkt | Netzebene | Jahresverbrauch (Prognose) |",
    "| Industriestraße 8 | AT0089000000000000000001107744182 | 6 | 410.000 kWh |",
    "| Bahnhofstraße 31 | AT0089000000000000000001107749015 | 7 | 96.000 kWh |", "",
    "## 2. Preise",
    "Der Energiepreis beträgt für die gesamte Laufzeit 14,90 Cent je kWh netto (Fixpreis, ohne Unterscheidung nach Hoch- und Niedertarif). Die Grundpauschale beträgt 9,50 EUR je Lieferstelle und Monat.",
    "Netzentgelte, Elektrizitätsabgabe, Erneuerbaren-Förderbeitrag und sonstige Steuern und Abgaben werden in der jeweils gesetzlichen Höhe weiterverrechnet und sind im Energiepreis nicht enthalten.", "",
    "## 3. Mengenband",
    "Der Fixpreis gilt für eine Jahresmenge zwischen 80 % und 115 % der Prognose beider Lieferstellen zusammen (506.000 kWh). Mehr- oder Mindermengen außerhalb dieses Bandes werden zum Spotpreis der Strombörse zuzüglich 1,2 Cent je kWh abgerechnet.", "",
    "## 4. Laufzeit",
    "Lieferbeginn ist der 01.01.2024. Der Vertrag endet am 31.12.2025, ohne dass es einer Kündigung bedarf. Die Energie Murfeld GmbH legt bis 30.09.2025 ein Angebot für die Folgeperiode.", "",
    "## 5. Abrechnung",
    "Die Abrechnung erfolgt monatlich auf Grundlage der fernausgelesenen Lastgangdaten. Zahlungsziel 14 Tage, Einzug mittels SEPA-Lastschrift.", "",
    "## 6. Einspeisung",
    "Für Überschussstrom aus der Photovoltaikanlage der Kundin (199 kWp, Halle 2) gilt die gesonderte Abnahmevereinbarung vom 03.05.2023.", "",
    "Murfeld, am 24.10.2023", "", "Energie Murfeld GmbH          Achleitner Metallbau GmbH",
]), fusszeile="Energie Murfeld GmbH · FN 903318 e · UID ATU90331877", titel="Stromliefervertrag")

NEUHOLD = absender("Büromaschinen Neuhold GmbH", "Drucken · Kopieren · Scannen", "Grazer Straße 61, 8470 Murfeld", "Tel. 03452 555 361")
dok(S + "Mietvertrag_Kopierer_Neuhold.pdf", "scan", "\n".join(NEUHOLD["kopf"] + [
    "", "# Mietvertrag mit Seitenpreisvereinbarung Nr. MV-20-0931", "",
    "Mieterin: Achleitner Metallbau GmbH, Industriestraße 8, 8472 Sankt Veit am Forst", "",
    "## Gerät",
    "Multifunktionsgerät A3 Farbe (Kopieren, Drucken, Scannen, Fax), 35 Seiten je Minute, mit Dokumenteneinzug, vier Papierkassetten, Finisher mit Heftung. Seriennummer MX35-C-70041827. Aufstellort: Sekretariat, 1. Stock.", "",
    "## Laufzeit",
    "Mindestlaufzeit 60 Monate ab 01.09.2020. Der Vertrag verlängert sich um jeweils zwölf Monate, wenn er nicht spätestens drei Monate vor Ablauf schriftlich gekündigt wird.", "",
    "## Entgelt",
    "| Leistung | Preis netto |",
    "| Monatsmiete einschließlich Service, Toner und Ersatzteile | 149,00 EUR |",
    "| darin enthaltene Seiten Schwarzweiß je Monat | 3.000 Stk. |",
    "| Mehrseite Schwarzweiß | 0,009 EUR |",
    "| Seite Farbe (nicht inkludiert) | 0,069 EUR |",
    "| Lieferung, Aufstellung, Netzwerkeinbindung einmalig | 190,00 EUR |", "",
    "Die Zählerstände werden vierteljährlich automatisch übermittelt und abgerechnet. Papier ist nicht enthalten.", "",
    "## Service",
    "Reaktionszeit bei Störungen: nächster Arbeitstag. Bei Ausfall von mehr als drei Arbeitstagen wird ein Ersatzgerät gestellt.", "",
    "## Rückgabe",
    "Nach Vertragsende holt die Vermieterin das Gerät kostenlos ab. Die Festplatte wird nachweislich gelöscht; das Löschprotokoll erhält die Mieterin.", "",
    "Murfeld, am 18.08.2020", "", "Büromaschinen Neuhold GmbH          Achleitner Metallbau GmbH (R. Temmel i. A.)",
]), guete="fax")

dok(S + "AW Kündigung MFG.txt", "txt", """Von: Christoph Neuhold <c.neuhold@neuhold-bueromaschinen.example>
An: Roswitha Temmel <r.temmel@achleitner-metallbau.example>
Datum: Di, 20.05.2025 08:47
Betreff: AW: Kündigung MV-20-0931

Sehr geehrte Frau Temmel,

Ihre Kündigung vom 14.05.2025 ist rechtzeitig bei uns eingelangt. Ich bestätige das Vertragsende
mit 31.08.2025. Das Gerät holen wir am Montag, 01.09.2025, vormittags ab. Bitte vorher die
Adressbücher exportieren, falls Sie die Scan-Ziele noch brauchen. Das Löschprotokoll der Festplatte
schicke ich Ihnen danach als PDF.

Die Schlussabrechnung der Zählerstände kommt mit der Septemberrechnung.

Schade, dass es diesmal mit unserem Angebot nicht geklappt hat. Falls sich beim neuen Lieferanten
etwas ändert, melden Sie sich gern.

Freundliche Grüße
Christoph Neuhold

> Von: Roswitha Temmel
> Gesendet: Mittwoch, 14.05.2025 10:12
> Betreff: Kündigung MV-20-0931
>
> Sehr geehrter Herr Neuhold,
> im Auftrag der Geschäftsführung kündige ich den oben genannten Vertrag über das
> Multifunktionsgerät im Sekretariat fristgerecht zum Ablauf der Mindestlaufzeit.
> Der eingeschriebene Brief ist heute zur Post gegangen, dieses Mail vorab zur Info.
> Herr Pölzl hat sich für ein Gerät mit Anbindung an unsere Zeichnungsablage entschieden,
> das ist der einzige Grund.
> Bitte um kurze Bestätigung des Endtermins.
> Mit freundlichen Grüßen
> Roswitha Temmel, Sekretariat
""", nn=True)

dok(S + "Dokument2.docx", "docx", "\n".join([
    "# Vereinbarung über die Übernahme von Metallschrott", "",
    "zwischen Altmetall Friesacher GmbH, Murweg 40, 8470 Murfeld (Übernehmerin) und Achleitner Metallbau GmbH, Industriestraße 8, 8472 Sankt Veit am Forst (Übergeberin).", "",
    "## 1. Leistung",
    "Die Übernehmerin stellt an den Standorten Industriestraße 8 und Bahnhofstraße 31 folgende Behälter bei und tauscht sie auf Abruf binnen zwei Werktagen:",
    "| Behälter | Standort | Sorte |",
    "| Abrollmulde 20 m³ | Industriestraße, Hof West | Stahlschrott gemischt (Abschnitte, Verschnitt Laser) |",
    "| Abrollmulde 10 m³ | Industriestraße, Halle 2 | Stahlspäne, ölfrei |",
    "| Gitterbox | Industriestraße, Schlosserei | Edelstahl 1.4301 und 1.4404, sortenrein |",
    "| Gitterbox | Industriestraße, Schlosserei | Aluminium |",
    "| Absetzmulde 7 m³ | Bahnhofstraße | Stahlschrott gemischt |", "",
    "## 2. Vergütung",
    "Die Übernehmerin vergütet die übernommenen Mengen nach Verwiegung auf ihrer geeichten Brückenwaage. Die Preise richten sich nach der monatlichen Notierung für Stahlschrott der Sorte 2/8 und werden zu Monatsbeginn bekannt gegeben. Vereinbart sind folgende Abschläge und Zuschläge auf die Notierung:",
    "| Sorte | Vergütung |",
    "| Stahlschrott gemischt | Notierung minus 35,00 EUR je Tonne |",
    "| Stahlspäne | Notierung minus 70,00 EUR je Tonne |",
    "| Edelstahl sortenrein | Tagespreis laut Händlerliste minus 8 % |",
    "| Aluminium | Tagespreis laut Händlerliste minus 10 % |", "",
    "Sinkt die Notierung unter 120,00 EUR je Tonne, so wird gemischter Stahlschrott kostenlos übernommen; ein Entgelt zu Lasten der Übergeberin fällt nicht an. Die Gutschrift wird monatlich gelegt und binnen 14 Tagen überwiesen.", "",
    "## 3. Stellung und Transport",
    "Behältermiete und Transport sind in den Abschlägen enthalten, sofern je Abholung mindestens 4 Tonnen (Abrollmulde) übergeben werden. Darunter wird eine Anfahrtspauschale von 65,00 EUR verrechnet.", "",
    "## 4. Qualität",
    "Die Mulden dürfen keine Fremdstoffe enthalten (Holz, Kunststoff, Pulverreste, Druckgasbehälter, verschlossene Hohlkörper). Fehlwürfe werden nach Aufwand aussortiert und verrechnet.", "",
    "## 5. Dauer",
    "Die Vereinbarung gilt ab 01.02.2023 auf unbestimmte Zeit und kann mit einer Frist von drei Monaten aufgelöst werden.", "",
    "Murfeld, am 25.01.2023", "", "Altmetall Friesacher GmbH          Achleitner Metallbau GmbH (E. Hodžić, J. Feldhofer)",
]), nn=True)

dok(S + "neu (2).docx", "docx", "\n".join([
    "# Dienstleistungsvertrag Unterhaltsreinigung", "",
    "Auftragnehmerin: Glanzwerk Gebäudeservice GmbH, Lindenallee 12, 8470 Murfeld",
    "Auftraggeberin: Achleitner Metallbau GmbH, Industriestraße 8, 8472 Sankt Veit am Forst", "",
    "## Leistungsumfang",
    "Die Auftragnehmerin reinigt den Verwaltungstrakt (Erdgeschoß und 1. Stock, zusammen 410 m²) dreimal wöchentlich, jeweils am Montag, Mittwoch und Freitag zwischen 17:30 und 20:00 Uhr.",
    "| Bereich | Leistung | Häufigkeit |",
    "| Arbeitszimmer, Besprechungsraum, Empfang | Böden saugen und feucht wischen, Papierkörbe leeren, Tische abwischen | jedes Mal |",
    "| Sanitärräume Verwaltung | Komplettreinigung, Auffüllen von Seife und Papier | jedes Mal |",
    "| Teeküche | Arbeitsflächen, Spüle, Geschirrspüler ein- und ausräumen | jedes Mal |",
    "| Stiegenhaus, Gänge | saugen und wischen | einmal wöchentlich |",
    "| Sozialräume und Garderoben Fertigung | Komplettreinigung | zweimal wöchentlich (Mittwoch, Freitag) |",
    "| Fenster Verwaltung innen und außen | Glasreinigung samt Rahmen | zweimal jährlich (April, Oktober) |", "",
    "## Entgelt",
    "Monatspauschale 1.240,00 EUR netto. Die Glasreinigung wird mit 380,00 EUR netto je Durchgang gesondert verrechnet. Reinigungsmittel und Geräte stellt die Auftragnehmerin, Hygienepapier und Seife die Auftraggeberin.",
    "Die Pauschale ändert sich im Ausmaß der kollektivvertraglichen Lohnerhöhung für Denkmal-, Fassaden- und Gebäudereiniger, jeweils zum 1. Jänner.", "",
    "## Schlüssel und Alarmanlage",
    "Die Auftragnehmerin erhält zwei Schlüssel und einen eigenen Code für die Alarmanlage (Übergabe gegen Unterschrift bei Frau Temmel). Der Verlust ist sofort zu melden; die Kosten eines Zylindertauschs trägt bei Verschulden die Auftragnehmerin.", "",
    "## Dauer",
    "Beginn 01.10.2023, unbefristet. Kündigung von beiden Seiten mit einer Frist von einem Monat zum Monatsende.", "",
    "Murfeld, 22.09.2023", "", "Glanzwerk Gebäudeservice GmbH          Achleitner Metallbau GmbH",
]), nn=True)

# ===========================================================================
# Verträge/Rahmen: Rahmenvertrag Verzinkerei in vier Fassungen (Serie)
# ===========================================================================
RV = V + "Rahmen/"
VZO = "Verzinkerei Obersteier GmbH, Werksstraße 14, 8700 Leoben-Hinterberg, FN 905566 v"


def rahmen_verzinkung(kopfzeile, preis, mindest, zahlung, durchlauf, verzug, zink, laufzeit, schluss, vermerk=None):
    z = paragrafen(
        "Rahmenvertrag Feuerverzinken",
        ([vermerk, ""] if vermerk else []) + [
            "zwischen", f"{VZO}, vertreten durch den Geschäftsführer Dipl.-Ing. Bernd Schöggl (im Folgenden: Verzinkerei)",
            "und", f"{AM_PARTEI} (im Folgenden: Auftraggeberin)"],
        [("Gegenstand", [
            "Die Verzinkerei übernimmt für die Auftraggeberin das Feuerverzinken von Stahlbauteilen nach ÖNORM EN ISO 1461 einschließlich Entfetten, Beizen, Fluxen und Nachputzen. Duplex-taugliche Ausführung (ohne Abkühlen im Wasserbad, Feinverputzen) wird auf dem Lieferschein eigens bestellt.",
            "Kesselmaße: Länge 15,50 m, Breite 1,80 m, Tiefe 3,20 m. Einzelstückgewicht bis 8 t. Die Auftraggeberin konstruiert verzinkungsgerecht nach EN ISO 14713-2 (Zu- und Ablauföffnungen, Entlüftungen) und kennzeichnet jedes Teil mit Positionsnummer.",
        ]),
         ("Mengen", [
            f"Die Auftraggeberin stellt eine Jahresmenge von mindestens {mindest} t Verzinkungsgut in Aussicht. Unterschreitet die tatsächliche Menge eines Vertragsjahres diesen Wert um mehr als 15 %, so kann die Verzinkerei den Preis für das Folgejahr neu festsetzen; eine Nachverrechnung für das abgelaufene Jahr findet nicht statt.",
            "Die Auftraggeberin meldet bis zum 20. jedes Monats die voraussichtliche Menge des Folgemonats, bei Einzelteilen über 4 t oder über 12 m Länge mindestens zwei Wochen vor Anlieferung.",
        ]),
         ("Preise", [
            f"Der Preis beträgt {preis} EUR je Kilogramm verzinkter Ware (Auswaage), netto, für Stahlbau mittel bis schwer. Für Geländer, Gitter und Kleinteile unter 5 kg je Stück gilt ein Zuschlag von 0,14 EUR je Kilogramm, für Duplex-taugliche Ausführung ein Zuschlag von 0,08 EUR je Kilogramm.",
            f"Zinkpreisklausel: Der Preis beruht auf einer Zinknotierung (LME Cash, Monatsmittel) von 2.550 EUR je Tonne. Verändert sich das Quartalsmittel um mehr als {zink} %, so wird der Preis zum folgenden Quartal um 0,006 EUR je Kilogramm für jeweils volle 100 EUR Veränderung der Notierung angepasst.",
            "Energiezuschläge werden nicht gesondert verrechnet.",
        ]),
         ("Durchlaufzeit und Logistik", [
            f"Die Durchlaufzeit beträgt {durchlauf} Arbeitstage ab Anlieferung im Werk bis zur Bereitstellung zur Abholung. Eilaufträge binnen 48 Stunden sind nach Absprache gegen einen Zuschlag von 20 % möglich.",
            verzug,
            "An- und Abtransport besorgt die Auftraggeberin, sofern nichts anderes vereinbart ist. Gestelle und Kanthölzer der Auftraggeberin werden mit der Ware zurückgegeben.",
        ]),
         ("Qualität und Gewährleistung", [
            "Die Verzinkerei prüft die Schichtdicke stichprobenweise und legt jeder Lieferung ein Prüfprotokoll bei; für Bauteile der Ausführungsklasse EXC2 nach EN 1090-2 zusätzlich eine Konformitätsbestätigung.",
            "Mängel sind binnen zehn Werktagen ab Übernahme schriftlich mit Fotos zu rügen. Weißrost, der auf ungeeignete Lagerung nach der Übernahme zurückgeht, ist kein Mangel. Bei berechtigter Rüge bessert die Verzinkerei nach ihrer Wahl aus oder verzinkt neu und trägt die Transportkosten.",
            "Für Verzug und Rissbildung, die auf Eigenspannungen, Werkstoff oder Konstruktion zurückgehen, haftet die Verzinkerei nur bei unterlassener Warnung trotz Erkennbarkeit.",
        ]),
         ("Zahlung", [zahlung]),
         ("Laufzeit", [laufzeit]),
         ("Schlussbestimmungen", SCHLUSS[:2] + ["Es gilt österreichisches Recht. Gerichtsstand ist Leoben."])],
        schluss)
    return z, kopfzeile


_v1, _k1 = rahmen_verzinkung(
    "ENTWURF 1 der Verzinkerei, 11.12.2023, nicht abgestimmt", "0,74", "220",
    "Rechnungslegung je Lieferschein. Zahlbar binnen 14 Tagen netto ohne Abzug.", "7",
    "Die Durchlaufzeit ist ein Richtwert. Ansprüche aus ihrer Überschreitung sind ausgeschlossen.", "10",
    "Der Vertrag gilt vom 01.01.2024 bis 31.12.2026 und verlängert sich jeweils um ein Jahr, wenn er nicht sechs Monate vor Ablauf gekündigt wird.",
    ["", "Leoben, am ..................", "", "Verzinkerei Obersteier GmbH          Achleitner Metallbau GmbH"])
dok(RV + "Rahmenvertrag_Verzinkung_Entwurf_v1.docx", "docx", _v1, kopfzeile=_k1, autor="B. Schöggl", titel="Rahmenvertrag Feuerverzinken")

_v2, _k2 = rahmen_verzinkung(
    "ENTWURF 2, Gegenvorschlag Achleitner (JF), 09.01.2024", "0,71", "200",
    "Sammelrechnung je Kalenderwoche. Zahlbar binnen 30 Tagen netto ohne Abzug.", "6",
    "Wird die Durchlaufzeit überschritten, so gebührt der Auftraggeberin ein Nachlass von 0,5 % des Auftragswertes der betroffenen Lieferung je angefangener Woche, höchstens 5 %.", "8",
    "Der Vertrag gilt vom 01.02.2024 bis 31.01.2026 und verlängert sich jeweils um ein Jahr, wenn er nicht sechs Monate vor Ablauf gekündigt wird.",
    ["", "Offen aus Sicht Einkauf: Abholung durch die Verzinkerei, Preis für Kleinteile, Skonto.", "",
     "Leoben, am ..................", "", "Verzinkerei Obersteier GmbH          Achleitner Metallbau GmbH"])
dok(RV + "Rahmenvertrag_Verzinkung_Entwurf_v2.docx", "docx", _v2, kopfzeile=_k2, autor="J. Feldhofer", titel="Rahmenvertrag Feuerverzinken")

_v3, _k3 = rahmen_verzinkung(
    "ENTWURF 3, abgestimmt in der Besprechung vom 06.02.2024, mit Anmerkungen SAR", "0,69", "180",
    "Sammelrechnung je Kalenderwoche. Zahlbar binnen 10 Tagen mit 2 % Skonto oder binnen 30 Tagen netto.", "5",
    "Wird die Durchlaufzeit um mehr als zwei Arbeitstage überschritten, so zahlt die Verzinkerei ab dem dritten Arbeitstag eine Vertragsstrafe von 150,00 EUR je Arbeitstag und Lieferung, höchstens 10 % des Auftragswertes der betroffenen Lieferung. Höhere Gewalt und Kesselstillstand nach Ankündigung von mindestens vier Wochen sind ausgenommen.", "5",
    "Der Vertrag gilt vom 01.03.2024 bis 28.02.2026 und verlängert sich jeweils um ein Jahr, wenn er nicht sechs Monate vor Ablauf gekündigt wird.",
    ["", "[Anm. SAR: Gerichtsstand Leoben akzeptiert, wenn dafür das Skonto bleibt. Abholung im Werk Sankt Veit noch in den Vertrag aufnehmen, Hr. Schöggl hat das mündlich zugesagt. Kleinteilezuschlag bleibt bei 0,14, darüber reden wir in einem Jahr.]", "",
     "Leoben, am ..................", "", "Verzinkerei Obersteier GmbH          Achleitner Metallbau GmbH"])
dok(RV + "Rahmenvertrag_Verzinkung_v3_Anm_SAR.docx", "docx", _v3, kopfzeile=_k3, autor="S. Achleitner-Roth", titel="Rahmenvertrag Feuerverzinken")

_v4, _ = rahmen_verzinkung(
    "", "0,69", "180",
    "Sammelrechnung je Kalenderwoche. Zahlbar binnen 10 Tagen mit 2 % Skonto oder binnen 30 Tagen netto.", "5",
    "Wird die Durchlaufzeit um mehr als zwei Arbeitstage überschritten, so zahlt die Verzinkerei ab dem dritten Arbeitstag eine Vertragsstrafe von 150,00 EUR je Arbeitstag und Lieferung, höchstens 10 % des Auftragswertes der betroffenen Lieferung. Höhere Gewalt und Kesselstillstand nach Ankündigung von mindestens vier Wochen sind ausgenommen.", "5",
    "Der Vertrag gilt vom 01.03.2024 bis 28.02.2026 und verlängert sich jeweils um ein Jahr, wenn er nicht sechs Monate vor Ablauf gekündigt wird.",
    ["", "Zusatz (handschriftlich ergänzt und von beiden Seiten paraphiert): Die Verzinkerei holt das Verzinkungsgut jeden Dienstag und Freitag im Werk Sankt Veit, Bahnhofstraße 31, ab und stellt die fertige Ware bei der nächsten Tour zu. Ab 2 t je Tour frei Haus, darunter 85,00 EUR je Anfahrt.", "",
     "Leoben, am 22.02.2024", "", "Verzinkerei Obersteier GmbH          Achleitner Metallbau GmbH",
     "Dipl.-Ing. Bernd Schöggl e. h.          Gerhard Achleitner e. h., Mag. Sabine Achleitner-Roth e. h."])
dok(RV + "Rahmenvertrag_Verzinkerei_2024.pdf", "scan", _v4, stempel="ORIGINAL|unterfertigt 22.02.2024", stempel_pos=(0.55, 0.05))

dok(RV + "Verzinkung_Mengen_2024.xlsx", "xlsx", blaetter=[("Mengen", [
    ["Verzinkungsgut 2024/25 gegen Mindestmenge laut Rahmenvertrag (180 t je Vertragsjahr)", None, None, None, None],
    ["Vertragsjahr 01.03.2024 bis 28.02.2025. Quelle: Sammelrechnungen der Verzinkerei, Auswaage. Geführt von J. Feldhofer."],
    [],
    ["Monat", "Stahlbau t", "Geländer und Kleinteile t", "Summe t", "kumuliert t", "Anmerkung"],
    ["März 2024", 11.8, 2.1, 13.9, 13.9, "Anlauf, noch Altaufträge zum alten Preis"],
    ["April 2024", 14.2, 3.4, 17.6, 31.5, ""],
    ["Mai 2024", 12.6, 5.8, 18.4, 49.9, "Sonnleiten Haus 1 und 2"],
    ["Juni 2024", 9.7, 6.3, 16.0, 65.9, ""],
    ["Juli 2024", 6.1, 4.9, 11.0, 76.9, "Betriebsurlaub KW 31/32"],
    ["August 2024", 8.4, 3.2, 11.6, 88.5, "Kesselrevision Verzinkerei KW 34, angekündigt"],
    ["September 2024", 21.3, 2.7, 24.0, 112.5, "Kernstock Tragwerk Teil 1"],
    ["Oktober 2024", 26.9, 2.2, 29.1, 141.6, "Kernstock Tragwerk Teil 2"],
    ["November 2024", 13.5, 3.9, 17.4, 159.0, "Fluchtstiege Klinikum"],
    ["Dezember 2024", 7.2, 1.6, 8.8, 167.8, ""],
    ["Jänner 2025", 6.4, 2.0, 8.4, 176.2, ""],
    ["Februar 2025", 9.1, 2.6, 11.7, 187.9, "Mindestmenge erreicht am 12.02."],
    [],
    ["Ergebnis", None, None, 187.9, None, "104,4 % der Mindestmenge, keine Preisanpassung nach Punkt Mengen"],
    ["Vertragsstrafen wegen Durchlaufzeit", None, None, None, None, "2 Fälle (Oktober): 3 und 2 Arbeitstage, zusammen 750,00 EUR, mit Sammelrechnung KW 45 gegengerechnet"],
])], autor="J. Feldhofer")

# --- weitere Rahmen- und Lieferverträge -------------------------------------
STAHLHANDEL = absender("Stahlhandel Murtal GmbH", "Träger · Bleche · Rohre · Anarbeitung", "Murtalstraße 120, 8750 Judenburg-Ost",
                       "Tel. 03572 555 810 · verkauf@stahlhandel-murtal.example")
dok(RV + "Jahresvereinbarung_Stahlhandel_Murtal_2024.pdf", "pdf", "\n".join(STAHLHANDEL["kopf"] + [
    "", "# Jahresvereinbarung 2024", "", "mit Achleitner Metallbau GmbH, Kundennummer 10482", "",
    "## 1. Geltung",
    "Diese Vereinbarung gilt für alle Lieferungen von Walzstahl, Blechen, Hohlprofilen und Anarbeitungsleistungen im Kalenderjahr 2024. Tagespreise laut Angebot bleiben maßgeblich; die folgenden Konditionen gelten zusätzlich.", "",
    "## 2. Bonusstaffel",
    "Auf den Nettowarenumsatz des Jahres 2024 (ohne Fracht, Zertifikate und Legierungszuschläge) gewährt der Stahlhandel folgenden Jahresbonus, zahlbar als Gutschrift bis 28.02.2025:",
    "| Nettowarenumsatz 2024 | Bonus |",
    "| ab 400.000 EUR | 1,5 % |",
    "| ab 600.000 EUR | 2,5 % |",
    "| ab 800.000 EUR | 3,0 % |", "",
    "Maßgeblich ist jeweils der gesamte Umsatz, nicht nur der die Stufe übersteigende Teil. Umsatz 2023 zum Vergleich: 587.340 EUR.", "",
    "## 3. Zahlung",
    "14 Tage 3 % Skonto, 30 Tage netto. Skontoabzug nur, wenn keine älteren Rechnungen offen sind.", "",
    "## 4. Lieferung",
    "Lagerware frei Haus ab 1.500 kg je Lieferung mit der Dienstag- und Donnerstagtour. Kranentladung durch den Kunden. Zuschnitte auf der Bandsäge bis 600 mm Trägerhöhe binnen drei Arbeitstagen.", "",
    "## 5. Werkszeugnisse",
    "Abnahmeprüfzeugnisse 3.1 nach EN 10204 werden für Baustahl S235 und S355 ohne Berechnung als PDF mit dem Lieferschein übermittelt, für Bestellungen mit dem Vermerk EXC2 mit Schmelzenkennzeichnung am Material.", "",
    "## 6. Preisbindung für Abrufe",
    "Für das Projekt P-2024-015 wird die Menge von 86 t Träger HEA/HEB und IPE zum Preis laut Angebot A-24-1107 bis 30.09.2024 reserviert. Nicht abgerufene Mengen verfallen ohne Kosten.", "",
    "Judenburg-Ost, am 18.01.2024", "", "Stahlhandel Murtal GmbH (Prok. Werner Glettler)          Achleitner Metallbau GmbH (J. Feldhofer, S. Achleitner-Roth)",
]), titel="Jahresvereinbarung 2024")

HIRSCHMUGL = absender("Schweißtechnik Hirschmugl KG", "Technische Gase · Schweißzusätze · Geräteservice", "Gewerbering 9, 8435 Wagna-Süd",
                      "Tel. 03452 555 129 · gase@hirschmugl-schweisstechnik.example")
dok(RV + "Gasliefervertrag_Hirschmugl.pdf", "scan", "\n".join(HIRSCHMUGL["kopf"] + [
    "", "# Liefervertrag technische Gase mit Tankmiete", "", "Kunde: Achleitner Metallbau GmbH, Industriestraße 8, 8472 Sankt Veit am Forst. Vertrag Nr. TG-2023-014.", "",
    "## 1. Tankanlage",
    "Hirschmugl stellt am Standort Industriestraße 8 einen vakuumisolierten Standtank für Flüssigargon mit 3.000 Liter Inhalt samt Verdampfer und Fernüberwachung des Füllstands bei. Die Tankmiete beträgt 185,00 EUR netto je Monat. Fundament und Einfriedung stellt der Kunde nach Plan her.",
    "Der Schneidstickstoff für die Laseranlage wird weiterhin in Bündeln zu 12 Flaschen geliefert (Bündelmiete 38,00 EUR je Monat und Bündel).", "",
    "## 2. Preise",
    "| Produkt | Einheit | Preis netto |",
    "| Argon flüssig 4.8, Tankbefüllung | je Liter | 0,92 EUR |",
    "| Mischgas 82/18 aus Mischer am Tank | im Argonpreis enthalten, CO2 je kg | 0,61 EUR |",
    "| Stickstoff 5.0 im Bündel 300 bar | je Bündel | 268,00 EUR |",
    "| Sauerstoff 3.5, Flasche 50 l | je Füllung | 31,50 EUR |",
    "| Acetylen, Flasche 10 kg | je Füllung | 118,00 EUR |",
    "| Flaschenmiete | je Flasche und Tag | 0,24 EUR |",
    "| Gefahrgut- und Mautpauschale | je Lieferung | 19,80 EUR |", "",
    "Preisanpassung einmal jährlich zum 1. Jänner, höchstens im Ausmaß der Veränderung des Erzeugerpreisindex für Industriegase.", "",
    "## 3. Belieferung",
    "Die Tankbefüllung löst Hirschmugl selbständig aus, sobald der Füllstand unter 25 % sinkt. Flaschen und Bündel kommen mit der Mittwochtour; Bestellschluss ist Dienstag 12 Uhr.", "",
    "## 4. Laufzeit",
    "Der Vertrag läuft fünf Jahre, vom 01.01.2023 bis 31.12.2027. Der Kunde deckt in dieser Zeit seinen Bedarf an Argon und Mischgas ausschließlich bei Hirschmugl. Kündigung sechs Monate vor Laufzeitende, sonst Verlängerung um zwei Jahre. Bei vorzeitiger Auflösung aus Gründen beim Kunden sind die Kosten für den Abbau des Tanks (pauschal 2.400,00 EUR) zu ersetzen.", "",
    "## 5. Sicherheit",
    "Die jährliche Sichtprüfung der Tankanlage und die Unterweisung von zwei Beschäftigten des Kunden sind in der Tankmiete enthalten.", "",
    "Wagna-Süd, am 30.11.2022", "", "Schweißtechnik Hirschmugl KG          Achleitner Metallbau GmbH",
]), stempel="EINGELANGT|05. Dez. 2022|Achleitner Metallbau")

dok(RV + "Konditionen_Kranverleih_Hoedl_2024-25.xlsx", "xlsx", blaetter=[("Konditionen", [
    ["Kranverleih Hödl GmbH · Konditionen für Achleitner Metallbau GmbH, gültig 01.01.2024 bis 31.12.2025", None, None, None, None],
    ["Anlage zur Rahmenvereinbarung vom 12.12.2023. Alle Preise netto in EUR. Ansprechpartner Disposition: Hr. Hödl jun., 03452 555 477."],
    [],
    ["Gerät", "Stundensatz mit Fahrer", "Mindesteinsatz h", "An- und Abfahrt pauschal", "Anmerkung"],
    ["Mobilkran 40 t", 128.00, 4, 180.00, "Zone Bezirk Murfeld, darüber 2,90 je km"],
    ["Mobilkran 60 t", 156.00, 4, 240.00, ""],
    ["Mobilkran 100 t", 228.00, 5, 420.00, "Begleitfahrzeug und Ballasttransport eigens: 310,00"],
    ["Mobilkran 160 t", 345.00, 8, 980.00, "nur nach Besichtigung, Ballast 2 Sattelzüge"],
    ["Mobilbaukran 36 m Ausladung", 142.00, 8, 390.00, "Tagessatz 990,00 ab dem 3. Tag"],
    ["Ladekran-Lkw 4-Achs, 32 mt", 98.00, 3, 120.00, ""],
    ["Teleskopstapler 17 m, ohne Fahrer", 34.00, 8, 160.00, "Wochenpreis 980,00"],
    ["Gelenkteleskopbühne 20 m Diesel", None, None, 140.00, "Tag 165,00 · Woche 620,00"],
    ["Scherenbühne 12 m Elektro", None, None, 110.00, "Tag 78,00 · Woche 290,00"],
    [],
    ["Zuschläge", None, None, None, None],
    ["Überstunden Mo–Fr nach 17 Uhr", "25 %"],
    ["Samstag", "50 %"],
    ["Sonn- und Feiertag, Nacht", "100 %"],
    ["Anschläger (zweiter Mann)", 54.00],
    ["Storno am Einsatztag", "Mindesteinsatz wird verrechnet"],
    [],
    ["Jahresrückvergütung: 4 % ab 30.000 EUR Jahresumsatz, 6 % ab 50.000 EUR."],
])], autor="K. Lesjak")

# --- Brightforge (englisch) -------------------------------------------------
BF = "Brightforge Tooling Ltd., 14 Carbrook Works, Attercliffe Road, Sheffield S9 2XX, United Kingdom, company no. 09955512"
dok(RV + "Brightforge_Master_Supply_Agreement_2022.pdf", "pdf", paragrafen(
    "Master Supply and Service Agreement",
    ["dated 1 June 2022, between",
     f"{BF} (the Supplier)", "and",
     "Achleitner Metallbau GmbH, Industriestraße 8, 8472 Sankt Veit am Forst, Austria, registered under FN 912345 k (the Customer)."],
    [("Scope and structure", [
        "This Agreement sets out the terms on which the Supplier will sell machine tools, tooling and accessories (Equipment) to the Customer and provide installation, commissioning, training, maintenance and repair services (Services). It applies to every purchase order placed by the Customer during the Term, whether or not the order refers to it.",
        "Each order becomes binding when the Supplier confirms it in writing. If an order confirmation conflicts with this Agreement, this Agreement prevails unless the confirmation expressly amends a named clause and is countersigned by the Customer. General terms printed on either party's forms do not apply.",
        "Where the Customer finances Equipment through a leasing company, the Supplier will accept the leasing company as buyer on the terms of this Agreement and the Customer remains entitled to all warranty and service rights.",
    ]),
     ("Prices and payment", [
        "Prices are in euro, exclusive of VAT, and are fixed for each order once confirmed. Catalogue prices for tooling and spare parts may be revised once per calendar year with 60 days' notice; the increase shall not exceed the change in the UK Producer Price Index for machinery over the preceding twelve months.",
        "Equipment is paid in three instalments: 40 % with the order, 50 % on notification of readiness for dispatch following the factory acceptance test, and 10 % within 30 days after site acceptance. Services and spare parts are payable within 30 days of invoice.",
        "Advance payments above EUR 50,000 are secured by a bank guarantee issued by a first-class European bank at the Supplier's cost. Late payments bear interest at 8 percentage points above the ECB base rate.",
    ]),
     ("Delivery", [
        "Equipment is delivered DAP Sankt Veit am Forst (Incoterms 2020), unloaded by the Customer. The Supplier arranges export clearance; the Customer acts as importer of record and bears import VAT. Risk passes on arrival at the Customer's premises, title on payment in full.",
        "If delivery is delayed beyond the confirmed date for reasons attributable to the Supplier, the Customer may claim liquidated damages of 0.5 % of the price of the delayed Equipment for each full week of delay, up to a maximum of 5 %. If the delay exceeds twelve weeks the Customer may cancel the order and recover all advance payments with interest.",
        "The Customer prepares foundations, power supply, compressed air and extraction in accordance with the installation drawing supplied no later than eight weeks before dispatch.",
    ]),
     ("Installation, acceptance and training", [
        "The Supplier installs and commissions the Equipment with its own engineers or with those of its authorised service partner for Austria, Lasertec Alpin Service GmbH. Travel and accommodation are included in the Equipment price.",
        "Site acceptance takes place on completion of the test programme agreed in the order (cutting or bending samples, positioning accuracy, safety functions). Acceptance is deemed to have occurred if the Customer uses the Equipment in production for more than ten working days without giving written notice of defects.",
        "The Equipment price includes three days of operator training on site for up to four persons and one day of maintenance training. Manuals, electrical diagrams and the EC declaration of conformity are supplied in German.",
    ]),
     ("Warranty", [
        "The Supplier warrants that the Equipment is free from defects in design, material and workmanship for 24 months from site acceptance or 4,000 operating hours, whichever occurs first. For laser sources the warranty is 24 months without limitation of hours. Wear parts listed in the manual (nozzles, protective windows, filters, tooling inserts) are excluded.",
        "During the warranty period the Supplier repairs or replaces defective parts free of charge, including labour and travel. If a defect stops production for more than five consecutive working days, the warranty period for the whole machine is extended by the length of the stoppage.",
        "The warranty lapses for damage caused by operation contrary to the manual, by consumables not meeting the specification, or by repairs carried out by persons not authorised by the Supplier.",
    ]),
     ("Service levels", [
        "The Supplier operates a service desk on UK and Austrian working days from 7:00 to 17:00 CET. Remote diagnosis begins within four business hours of the Customer's call. If the fault cannot be resolved remotely, an engineer is on site within three business days, or by the next business day where the Customer holds a maintenance contract with the authorised service partner.",
        "After expiry of the warranty, call-outs are charged at the rates in Schedule 1. The rates are fixed until 31 December 2024.",
    ]),
     ("Spare parts and software", [
        "The Supplier undertakes to keep spare parts available for each machine for at least ten years after its delivery. If a part is discontinued earlier, the Supplier offers a functionally equivalent replacement or, at the Customer's request, the manufacturing drawings needed to source it elsewhere.",
        "Parts in stock at Sheffield are dispatched on the day of order if ordered before 14:00 CET and normally arrive within two working days. A consignment kit of critical parts for the fibre laser (value approx. EUR 9,400) is held at the Customer's site and invoiced only when used.",
        "The Customer receives a non-exclusive, perpetual licence to use the control and nesting software on the Equipment and on two office workstations. Updates within the same major version are free of charge. The licence may be transferred together with the machine.",
    ]),
     ("Liability", [
        "Each party's total liability under an order, whether in contract or tort, is limited to 100 % of the price of that order. The limit does not apply to death or personal injury, to damage caused wilfully or by gross negligence, or to claims under mandatory product liability law.",
        "Neither party is liable for loss of profit or loss of production, except as covered by the liquidated damages for delay.",
        "The Supplier indemnifies the Customer against claims that the Equipment or software infringes third-party intellectual property rights in the European Union or the United Kingdom.",
    ]),
     ("Confidentiality and data", [
        "Drawings, part programs, prices and production data exchanged under this Agreement are confidential for five years after disclosure. Machine data transmitted through the remote service link are used solely for diagnosis and are not passed to third parties.",
    ]),
     ("Term and termination", [
        "This Agreement runs for five years from its date and continues thereafter until terminated by either party with six months' written notice. Warranty, spare-parts and licence obligations survive termination.",
        "Either party may terminate with immediate effect if the other becomes insolvent or commits a material breach that is not remedied within 30 days of written notice.",
    ]),
     ("Law and disputes", [
        "This Agreement is governed by Austrian law, excluding its conflict-of-law rules and the UN Convention on Contracts for the International Sale of Goods.",
        "Disputes are finally settled under the Rules of Arbitration of the Vienna International Arbitral Centre (VIAC) by a sole arbitrator. The seat of arbitration is Vienna; the language is English. Either party may nonetheless seek interim relief from the competent courts.",
        "This Agreement is made in English. A German convenience translation has no legal effect.",
    ])],
    ["", "Signed for Brightforge Tooling Ltd.: Margaret Holroyd, Sales Director; Ian Whitcombe, Head of Service",
     "Signed for Achleitner Metallbau GmbH: Gerhard Achleitner, Managing Director; Ing. Thomas Wurzinger, Technical Manager",
     "", "===", "# Schedule 1: Service rates (post-warranty)", "",
     "| Item | Rate (EUR, net) |",
     "| Service engineer, per hour on site | 118.00 |",
     "| Travel time, per hour | 74.00 |",
     "| Travel flat rate per visit from Sheffield (flights, car, first night) | 1,450.00 |",
     "| Travel flat rate per visit by the Austrian service partner | 95.00 |",
     "| Remote support session, per started half hour | 45.00 |",
     "| Surcharge Saturdays / Sundays and public holidays | 50 % / 100 % |", "",
     "Hotel nights after the first are charged at cost. Parts are invoiced at list price less the contract discount of 5 %.",
     "", "===", "# Schedule 2: Contacts and escalation", "",
     "| Level | Supplier | Customer |",
     "| Day-to-day service | Service desk, +44 114 555 0142, service@brightforge-tooling.example | Dominik Pölzl (work preparation), Elvir Hodžić (shop manager) |",
     "| Orders and spare parts | Parts office, parts@brightforge-tooling.example | Jürgen Feldhofer (purchasing) |",
     "| Technical escalation | Ian Whitcombe, Head of Service | Ing. Thomas Wurzinger |",
     "| Commercial escalation | Margaret Holroyd, Sales Director | Mag. Sabine Achleitner-Roth |", "",
     "A service case that remains open for more than five working days is escalated automatically to the technical level, after ten working days to the commercial level.",
     ], zeichen="Clause"), pt=11, titel="Master Supply and Service Agreement",
    fusszeile="Brightforge Tooling Ltd. / Achleitner Metallbau GmbH · Master Supply and Service Agreement · 1 June 2022")

dok(RV + "NDA_Brightforge.docx", "docx", "\n".join([
    "# Mutual Non-Disclosure Agreement", "",
    f"between {BF} and Achleitner Metallbau GmbH, Industriestraße 8, 8472 Sankt Veit am Forst, Austria.", "",
    "## 1. Purpose",
    "The parties intend to evaluate a joint development of a bending cell with automatic tool change for stair stringers and balustrade posts (the Project). For this purpose each party may disclose technical drawings, part programs, cost calculations and customer information to the other.", "",
    "## 2. Obligations",
    "The receiving party shall keep Confidential Information secret, use it only for the Project, and disclose it only to employees and advisers who need to know it and are bound by equivalent duties. Copies are made only as far as necessary.", "",
    "## 3. Exceptions",
    "The obligations do not apply to information that is or becomes public without breach, was lawfully known to the receiving party beforehand, is independently developed, or must be disclosed by law or court order.", "",
    "## 4. Term",
    "This agreement takes effect on 3 February 2025. The duty of confidentiality continues for five years from each disclosure. On request, and in any case if the Project is abandoned, all documents are returned or destroyed within 30 days.", "",
    "## 5. No licence",
    "Nothing in this agreement grants rights in patents, designs or know-how. Results of the Project will be dealt with in a separate development agreement.", "",
    "## 6. Remedies",
    "For each breach the party in breach pays a contractual penalty of EUR 25,000, without prejudice to further damages and injunctive relief.", "",
    "## 7. Law",
    "Austrian law applies. The courts of Graz have exclusive jurisdiction.", "",
    "Sheffield / Sankt Veit am Forst, 3 February 2025", "", "Margaret Holroyd (Brightforge Tooling Ltd.)          Gerhard Achleitner (Achleitner Metallbau GmbH)",
]), autor="M. Holroyd", titel="Mutual NDA")

dok(RV + "scan_0147.pdf", "scan", "\n".join([
    ">> Brightforge Tooling Ltd.", ">> 14 Carbrook Works, Attercliffe Road", ">> Sheffield S9 2XX, United Kingdom", "",
    "Achleitner Metallbau GmbH", "Attn. Mag. Sabine Achleitner-Roth", "Industriestraße 8", "8472 Sankt Veit am Forst, Austria", "",
    ">> 9 September 2024", ">> Our ref: MH/aw/MSA-AT-017", "",
    "!! Amendment No. 1 to the Master Supply and Service Agreement dated 1 June 2022", "",
    "Dear Ms Achleitner-Roth,",
    "",
    "Further to our meeting in Sankt Veit on 28 August and your order for the PB220 press brake, we are pleased to confirm the following changes, which both parties have agreed:",
    "",
    "1. Payment. For all Equipment orders placed on or after 1 October 2024 the instalments are 30 % with the order, 60 % on notification of readiness for dispatch and 10 % within 30 days after site acceptance. The bank guarantee for advance payments is now required only above EUR 100,000.",
    "",
    "2. Extended warranty. For the hydraulic unit and the back gauge drives of the PB220 press brake, serial no. PB220-24-0317, the warranty period is extended to 36 months from site acceptance, without limitation of operating hours. All other warranty terms remain unchanged.",
    "",
    "3. Spare parts discount. The contract discount on list prices in Schedule 1 is raised from 5 % to 7.5 % with effect from 1 January 2025.",
    "",
    "4. Service rates. The hourly rate for a service engineer on site will be EUR 124.00 from 1 January 2025 and is fixed until 31 December 2026. All other rates in Schedule 1 stay as they are.",
    "",
    "5. Term. The initial term of the Agreement is extended by two years and now ends on 31 May 2029.",
    "",
    "All other provisions of the Agreement continue to apply. Please countersign both copies and return one to us.",
    "",
    "Yours sincerely,", "Margaret Holroyd, Sales Director", "",
    "Agreed and accepted, Sankt Veit am Forst, 16 September 2024: G. Achleitner, S. Achleitner-Roth",
]), nn=True, stempel="EINGELANGT|13. Sep. 2024|Achleitner Metallbau")

# ===========================================================================
# Verträge/Werkverträge
# ===========================================================================
WV = V + "Werkverträge/"
dok(WV + "Werkvertrag_Landesklinikum_Fluchtstiege.pdf", "pdf", paragrafen(
    "Werkvertrag Nr. LKM-BAU-2024/0318",
    ["Auftraggeber: Landesklinikum Murfeld, Krankenanstaltengesellschaft des Landes, Spitalgasse 2, 8470 Murfeld, vertreten durch die Abteilung Bau und Technik, Dipl.-Ing. Wolfgang Harrer (im Folgenden: AG)",
     f"Auftragnehmerin: {AM_PARTEI} (im Folgenden: AN)",
     "Vorhaben: Trakt C, Errichtung einer außenliegenden Fluchtstiege in Stahl, internes Projektkürzel der AN: P-2024-022"],
    [("Vertragsgrundlagen", [
        "Vertragsgrundlagen sind in der nachstehenden Reihenfolge: dieser Werkvertrag; das Verhandlungsprotokoll vom 19.06.2024; das Leistungsverzeichnis der Ausschreibung vom 22.04.2024 samt Plänen des Büros Architektur Lobnig ZT GmbH (Planstand C); das Angebot der AN vom 21.05.2024; die Allgemeinen Vertragsbestimmungen des AG für Bauleistungen, Fassung 2022; die ÖNORM B 2110 in der bei Angebotslegung gültigen Fassung; die einschlägigen technischen Normen.",
        "Allgemeine Geschäftsbedingungen der AN werden nicht Vertragsinhalt.",
    ]),
     ("Leistungsumfang", [
        "Die AN schuldet die Werkstattplanung, Fertigung, Lieferung und Montage einer viergeschoßigen, außenliegenden Fluchtstiege (Podeste auf +3,60 m, +7,20 m, +10,80 m und +14,40 m) aus feuerverzinktem und beschichtetem Stahl samt Gitterroststufen, Geländern mit Füllstabgittern, Anschlüssen an vier neue Fluchttüren, Fundamentankern und Blitzschutzanschluss.",
        "Im Leistungsumfang enthalten sind die prüffähige Statik samt Nachweis der Verankerung im Bestand, die Vermessung der Bestandsdecken, alle Gerüste und Hebezeuge, der Schutz angrenzender Bauteile sowie die Dokumentation nach EN 1090-2 für die Ausführungsklasse EXC2.",
        "Nicht enthalten sind die Fundamente (Baumeister), die Fluchttüren samt Durchbrüchen und die Sicherheitsbeleuchtung.",
    ]),
     ("Vergütung", [
        "Die Auftragssumme beträgt als Pauschalpreis 186.400,00 EUR netto, zuzüglich 20 % Umsatzsteuer 37.280,00 EUR, somit 223.680,00 EUR brutto. Es handelt sich um einen Festpreis bis zur Fertigstellung; Material- und Lohnpreisänderungen berechtigen nicht zu Mehrforderungen.",
        "Zusatzleistungen werden nur vergütet, wenn sie vor Ausführung vom AG schriftlich beauftragt wurden. Die AN legt dafür ein Zusatzangebot auf den Preisgrundlagen des Hauptangebotes. Regiearbeiten werden zum Satz von 72,00 EUR je Facharbeiterstunde abgegolten und sind täglich bestätigen zu lassen.",
    ]),
     ("Termine", [
        "Vorlage der Werkstattpläne und der Statik zur Freigabe: 02.09.2024. Die Freigabe durch den Prüfingenieur des AG erfolgt binnen 15 Arbeitstagen.",
        "Montagebeginn: 13.01.2025. Fertigstellung und Übergabe: 14.02.2025. Der Termin für die Fertigstellung ist ein pönalisierter Fixtermin.",
        "Behinderungen sind dem AG unverzüglich schriftlich anzuzeigen. Schlechtwetter berechtigt nur dann zu einer Verlängerung, wenn die Montage an mehr als drei aufeinanderfolgenden Arbeitstagen nachweislich unmöglich war.",
    ]),
     ("Vertragsstrafe", [
        "Bei Überschreitung des Fertigstellungstermins zahlt die AN eine Vertragsstrafe von 0,2 % der Nettoauftragssumme je Kalendertag, höchstens 5 % der Nettoauftragssumme, das sind 9.320,00 EUR. Der Nachweis eines Schadens ist nicht erforderlich; ein darüber hinausgehender Schaden ist bei grobem Verschulden zu ersetzen.",
    ]),
     ("Rechnungslegung und Zahlung", [
        "Abschlagsrechnungen werden nach dem Zahlungsplan (Anlage A) gelegt. Rechnungen sind als strukturierte elektronische Rechnung über das Unternehmensserviceportal einzubringen und haben die Bestellnummer 4500118827 zu enthalten.",
        "Die Prüffrist beträgt 30 Tage für Abschlagsrechnungen und 60 Tage für die Schlussrechnung, die Zahlungsfrist 30 Tage ab Ende der Prüffrist. Bei Zahlung binnen 14 Tagen ab Rechnungseingang ist der AG zum Abzug von 3 % Skonto berechtigt, für jede Rechnung gesondert.",
        "Die Schlussrechnung ist spätestens zwei Monate nach Übernahme zu legen. Die vorbehaltlose Annahme der Schlusszahlung schließt Nachforderungen aus, sofern nicht binnen drei Monaten ein begründeter Vorbehalt erhoben wird.",
    ]),
     ("Sicherstellungen", [
        "Von jeder Abschlagsrechnung wird ein Deckungsrücklass von 5 % einbehalten. Er wird mit der Schlussrechnung frei.",
        "Von der Schlussrechnungssumme wird ein Haftrücklass von 3 % der Nettoauftragssumme, das sind 5.592,00 EUR, für die Dauer der Gewährleistungsfrist einbehalten. Er kann durch eine abstrakte Bankgarantie eines inländischen Kreditinstitutes abgelöst werden, die bis 14 Tage nach Ablauf der Gewährleistungsfrist gültig ist.",
    ]),
     ("Ausführung und Qualität", [
        "Schweißarbeiten führen nur geprüfte Schweißer mit gültiger Prüfbescheinigung nach EN ISO 9606-1 unter Verantwortung der Schweißaufsicht der AN aus. Baustellenschweißungen an tragenden Bauteilen sind auf die in der Statik ausgewiesenen Stöße beschränkt.",
        "Korrosionsschutz: Feuerverzinkung nach EN ISO 1461 und Pulverbeschichtung (Duplex) im Farbton RAL 7016, Korrosivitätskategorie C3, Schutzdauer hoch. Transport- und Montageschäden sind nach Herstellerangabe auszubessern; großflächige Ausbesserungen über 10 cm² je Stelle sind nicht zulässig.",
        "Gitterroste: Maschenweite 30 × 10 mm, rutschhemmend R11, an jeder Stufe vierfach geklemmt.",
    ]),
     ("Arbeiten im laufenden Krankenhausbetrieb", [
        "Die Arbeiten finden bei laufendem Betrieb der Stationen im Trakt C statt (Interne 2, Neurologie, Tagesklinik). Lärmintensive Arbeiten wie Kernbohren, Stemmen und Schlagschrauben sind nur werktags von 8 bis 12 Uhr und von 14 bis 17 Uhr zulässig. Die Stationsleitung kann die Arbeiten bei medizinischer Notwendigkeit für bis zu zwei Stunden täglich unterbrechen, ohne dass daraus Ansprüche entstehen.",
        "Alle auf dem Gelände tätigen Personen der AN und ihrer Subunternehmer benötigen einen Zutrittsausweis, der beim Portier Spitalgasse gegen Lichtbildausweis ausgegeben wird. Die Namensliste ist fünf Arbeitstage vor Montagebeginn zu übermitteln. Auf dem gesamten Gelände gilt Rauchverbot.",
        "Schweiß-, Schneid- und Trennschleifarbeiten bedürfen eines täglich neu auszustellenden Freigabescheins des Brandschutzbeauftragten (Hr. Tieber, Durchwahl 4120). Die Brandmelder im Arbeitsbereich werden nur durch die Haustechnik abgeschaltet. Nach Arbeitsende ist eine Brandwache von 60 Minuten zu stellen.",
        "Der Einsatz von Mobilkranen und Hubarbeitsbühnen mit einer Auslegerhöhe über 18 m ist wegen der An- und Abflugschneise des Hubschrauberlandeplatzes auf dem Dach von Trakt A mindestens 48 Stunden vorher beim Flugbetriebsleiter des Klinikums (Durchwahl 4400) anzumelden. Der Ausleger ist mit einer rot-weißen Tagesmarkierung zu versehen und bei angekündigtem Anflug nach Funkzuruf binnen fünf Minuten einzuziehen. Stillstandszeiten aus diesem Grund sind mit dem Pauschalpreis abgegolten.",
        "Die Zufahrt für Einsatzfahrzeuge an der Nordseite von Trakt C ist jederzeit in voller Breite freizuhalten. Anlieferungen erfolgen über die Wirtschaftszufahrt Lindengasse, Fahrzeuge über 7,5 t nur zwischen 6 und 7 Uhr oder nach 18 Uhr.",
    ]),
     ("Baustelleneinrichtung und Koordination", [
        "Der AG stellt eine Lagerfläche von rund 60 m² im Wirtschaftshof sowie Baustrom (32 A) und Wasser unentgeltlich bei. Sanitäranlagen im Untergeschoß von Trakt C dürfen mitbenutzt werden.",
        "Baubesprechungen finden jeden Dienstag um 13 Uhr im Baubüro statt. Die Teilnahme eines entscheidungsbefugten Vertreters der AN ist Pflicht; die Protokolle der örtlichen Bauaufsicht gelten als anerkannt, wenn nicht binnen fünf Arbeitstagen widersprochen wird.",
        "Die AN erstellt vor Montagebeginn eine Montageanweisung samt Hebekonzept und benennt eine Aufsichtsperson, die während der gesamten Montage vor Ort ist. Der Sicherheits- und Gesundheitsschutzplan des Baustellenkoordinators ist einzuhalten.",
    ]),
     ("Übernahme und Gewährleistung", [
        "Es findet eine förmliche Übernahme statt. Voraussetzung ist die Übergabe der vollständigen Dokumentation (Leistungserklärung und CE-Kennzeichnung nach EN 1090-1, Werkstoffzeugnisse, Schweißnahtprüfprotokolle, Schichtdickenmessung, Bestandspläne, Wartungsanleitung) in zweifacher Ausfertigung und digital.",
        "Die Gewährleistungsfrist beträgt drei Jahre ab Übernahme, für den Korrosionsschutz fünf Jahre. Mängel, die innerhalb der Frist gerügt werden, sind binnen angemessener, vom AG gesetzter Frist zu beheben; andernfalls ist der AG zur Ersatzvornahme auf Kosten der AN berechtigt.",
    ]),
     ("Haftung, Versicherung, Subunternehmer", [
        "Die AN weist eine Betriebshaftpflichtversicherung mit einer Versicherungssumme von mindestens 5.000.000,00 EUR für Personen- und Sachschäden nach und hält sie bis zum Ablauf der Gewährleistungsfrist aufrecht.",
        "Die Weitergabe von Leistungen an Subunternehmer bedarf der vorherigen Zustimmung des AG. Genehmigt sind die Verzinkerei Obersteier GmbH (Feuerverzinken) und die Kranverleih Hödl GmbH (Hebeleistungen).",
        "Die AN haftet für die Einhaltung der arbeits- und sozialrechtlichen Vorschriften durch alle von ihr eingesetzten Unternehmen und hält den AG schad- und klaglos.",
    ]),
     ("Schlussbestimmungen", SCHLUSS)],
    unterschriften("Murfeld, am 27.06.2024", "Landesklinikum Murfeld, Abteilung Bau und Technik", "Achleitner Metallbau GmbH") + [
        "", "===", "# Anlage A: Zahlungsplan und Terminplan", "",
        "| Nr. | Abschlag | fällig nach | Anteil | Betrag netto EUR |",
        "| 1 | Freigabe Werkstattpläne und Statik | Freigabevermerk Prüfingenieur | 15 % | 27.960,00 |",
        "| 2 | Fertigung abgeschlossen, Teile verzinkt und beschichtet | Werksabnahme durch örtliche Bauaufsicht | 40 % | 74.560,00 |",
        "| 3 | Montage Tragwerk bis Podest +14,40 m | Bautagesbericht | 25 % | 46.600,00 |",
        "| 4 | Schlussrechnung nach Übernahme | Übernahmeprotokoll | 20 % | 37.280,00 |", "",
        "Summe 186.400,00 EUR netto. Von den Abschlägen 1 bis 3 wird der Deckungsrücklass von 5 % einbehalten.", "",
        "| Meilenstein | Termin |",
        "| Vermessung Bestand | bis 26.07.2024 |",
        "| Werkstattpläne, Statik | 02.09.2024 |",
        "| Fertigungsbeginn | 07.10.2024 |",
        "| Werksabnahme | 13.12.2024 |",
        "| Montagebeginn | 13.01.2025 |",
        "| Fertigstellung, Übernahme | 14.02.2025 |",
    ]), pt=11, titel="Werkvertrag Fluchtstiege Trakt C", fusszeile="Werkvertrag LKM-BAU-2024/0318 · Fluchtstiege Trakt C")


def werkvertrag_zirbenhof(entwurf: bool):
    summe = 67500.00 if entwurf else 64800.00
    z = paragrafen(
        "Werkvertrag Terrassenüberdachung" + (" (ENTWURF vom 05.06.2023)" if entwurf else ""),
        ["zwischen", "Zirbenhof Betriebs GmbH, Almweg 3, 8463 Hochrain, vertreten durch den Geschäftsführer Leopold Sudi (im Folgenden: Bestellerin)",
         "und", f"{AM_PARTEI} (im Folgenden: Unternehmerin)"],
        [("Werk", [
            "Die Unternehmerin plant, fertigt und montiert für das Hotel Zirbenhof eine Terrassenüberdachung in Stahl-Glas-Bauweise über der Südterrasse des Restaurants: Grundfläche 14,40 × 5,20 m, Pultdach mit 7° Neigung, sechs Stützen aus Rundrohr, Sparren aus Flachstahl-Hohlprofil, Eindeckung mit Verbund-Sicherheitsglas 2 × 10 mm auf Auflagerprofilen mit EPDM-Dichtungen, Rinne und zwei Fallrohre, Wandanschluss an die Bestandsfassade mit Anschlussblech.",
            "Oberfläche: feuerverzinkt und pulverbeschichtet im Farbton DB 703. Statik und Werkstattplanung sind enthalten. Fundamente und Elektroinstallation (Heizstrahler, Beleuchtung) besorgt die Bestellerin.",
        ]),
         ("Werklohn", [
            f"Der Werklohn beträgt pauschal {eur(summe)} EUR netto, zuzüglich 20 % Umsatzsteuer somit {eur(round(summe * 1.2, 2))} EUR brutto." + (" Bei Zahlung der Schlussrechnung binnen 10 Tagen 3 % Skonto." if entwurf else " Ein Skonto ist nicht vereinbart; der gegenüber dem Angebot gewährte Nachlass von 2.700,00 EUR ist im Pauschalpreis berücksichtigt."),
            ("Zahlung: 30 % bei Auftragserteilung, 30 % bei Montagebeginn, 40 % nach Abnahme." if entwurf else
             "Zahlung: 30 % bei Auftragserteilung, 40 % bei Montagebeginn, 30 % nach Abnahme, jeweils binnen 14 Tagen ab Rechnungserhalt."),
        ]),
         ("Termine", [
            ("Montage in der Kalenderwoche 37, Fertigstellung bis 15.09.2023." if entwurf else
             "Montage ab 18.09.2023, Fertigstellung bis 29.09.2023, damit die Terrasse zum Saisonbeginn im Oktober benützbar ist."),
            ("Eine Vertragsstrafe wird nicht vereinbart." if entwurf else
             "Wird der Fertigstellungstermin aus Gründen überschritten, die die Unternehmerin zu vertreten hat, so zahlt sie 250,00 EUR je Werktag, höchstens 5 % des Nettowerklohns."),
        ]),
         ("Abnahme und Gewährleistung", [
            "Nach Fertigstellung findet eine gemeinsame Abnahme statt, über die ein Protokoll aufgenommen wird. Unwesentliche Mängel hindern die Abnahme nicht.",
            ("Die Gewährleistungsfrist beträgt zwei Jahre ab Abnahme." if entwurf else
             "Die Gewährleistungsfrist beträgt drei Jahre ab Abnahme, für die Dichtheit der Verglasung und des Wandanschlusses fünf Jahre. Ein Haftrücklass wird nicht einbehalten."),
        ]),
         ("Mitwirkung der Bestellerin", [
            "Die Bestellerin sorgt dafür, dass die Fundamente bis zwei Wochen vor Montagebeginn nach dem Fundamentplan der Unternehmerin hergestellt und ausgehärtet sind, und hält die Terrasse während der Montage frei von Möbeln und Gästen.",
        ]),
         ("Schlussbestimmungen", SCHLUSS)],
        unterschriften("Hochrain, am .................." if entwurf else "Hochrain, am 22.06.2023", "Zirbenhof Betriebs GmbH", "Achleitner Metallbau GmbH"))
    return z


dok(WV + "Werkvertrag_Zirbenhof_Entwurf.docx", "docx", werkvertrag_zirbenhof(True), autor="M. Prettenthaler", kopfzeile="ENTWURF – noch nicht mit Hrn. Sudi abgestimmt")
dok(WV + "Werkvertrag_Zirbenhof_unterschrieben.pdf", "scan", werkvertrag_zirbenhof(False), stempel="KOPIE", stempel_pos=(0.7, 0.03))

dok(WV + "Subunternehmervertrag_Krainer_Montage.pdf", "pdf", paragrafen(
    "Subunternehmervertrag Stahlbaumontage",
    ["zwischen", f"{AM_PARTEI} (im Folgenden: Hauptunternehmerin)",
     "und", "Stahlmontagen Krainer GmbH, Dorfstraße 77, 8552 Eibiswald-Aichberg, FN 908123 g, vertreten durch den Geschäftsführer Robert Krainer (im Folgenden: Subunternehmerin)"],
    [("Gegenstand", [
        "Die Hauptunternehmerin überträgt der Subunternehmerin die Montage des Stahltragwerks für den Zubau der Lagerhalle der Kernstock Logistik GmbH in Murfeld, Projekt P-2024-015: 14 Rahmen in drei Schiffen, Pfetten, Wandriegel, Verbände und Giebelwandstützen, zusammen rund 86 t, nach den Montageplänen der Hauptunternehmerin, Planstand vom 19.08.2024.",
        "Die Hauptunternehmerin liefert alle Bauteile samt Verbindungsmitteln frei Verwendungsstelle und stellt den Mobilkran. Die Subunternehmerin stellt die Montagepartie (fünf Monteure und ein Vorarbeiter), zwei Hubarbeitsbühnen, Werkzeug, Drehmomentschlüssel und persönliche Schutzausrüstung.",
    ]),
     ("Vergütung", [
        "Die Vergütung beträgt pauschal 38.500,00 EUR netto. Es gilt der Übergang der Steuerschuld nach § 19 Abs. 1a UStG (Bauleistung). Stehzeiten, die die Hauptunternehmerin zu vertreten hat, werden ab der dritten Stunde je Tag mit 52,00 EUR je Mann und Stunde abgegolten.",
        "Zahlung: 40 % nach Montage der Rahmen, 40 % nach Fertigstellung, 20 % nach mängelfreier Abnahme durch die Bauherrin, jeweils 21 Tage netto. Vom Werklohn werden 25 % als Haftungsbetrag nach § 67a ASVG und § 82a EStG an das Dienstleistungszentrum abgeführt, solange die Subunternehmerin nicht in der HFU-Gesamtliste geführt wird.",
    ]),
     ("Termine", [
        "Montagebeginn 02.09.2024, Fertigstellung des Tragwerks 11.10.2024. Für jeden Werktag der Überschreitung zahlt die Subunternehmerin 0,3 % der Pauschale, höchstens 5 %.",
    ]),
     ("Ausführung", [
        "Die Montage erfolgt nach EN 1090-2, Ausführungsklasse EXC2. Vorgespannte Verbindungen werden nach dem kombinierten Verfahren angezogen und gekennzeichnet; die Anziehprotokolle sind wöchentlich zu übergeben. Schweißarbeiten auf der Baustelle sind der Subunternehmerin nicht gestattet.",
        "Der Vorarbeiter spricht Deutsch, ist während der gesamten Arbeitszeit anwesend und nimmt an den Baubesprechungen teil. Weisungen erteilt ausschließlich die Projektleitung der Hauptunternehmerin, Dipl.-Ing. Katrin Lesjak, oder der Obermonteur Anton Gschier.",
    ]),
     ("Beschäftigung von Arbeitskräften", [
        "Die Subunternehmerin setzt nur eigene Dienstnehmer ein, die vor Arbeitsantritt zur Sozialversicherung angemeldet sind. Für Arbeitskräfte aus Drittstaaten legt sie die Beschäftigungsbewilligung, für entsandte Arbeitskräfte die ZKO-Meldung und die A1-Bescheinigung vor Arbeitsbeginn vor. Die Liste der eingesetzten Personen samt Ausweiskopien ist drei Tage vor Montagebeginn zu übergeben und laufend zu aktualisieren.",
        "Wird auf der Baustelle eine Person angetroffen, für die diese Nachweise fehlen, so wird sie sofort vom Baufeld verwiesen. Die Subunternehmerin zahlt in diesem Fall eine Vertragsstrafe von 2.000,00 EUR je Person und Tag und ersetzt der Hauptunternehmerin alle Verwaltungsstrafen und Nachteile. Im Wiederholungsfall ist die Hauptunternehmerin zum sofortigen Rücktritt berechtigt.",
        "Die Weitergabe der Leistung an weitere Unternehmen ist untersagt. Die Bestimmungen des Lohn- und Sozialdumping-Bekämpfungsgesetzes sind einzuhalten; die Lohnunterlagen sind in deutscher Sprache am Einsatzort bereitzuhalten.",
    ]),
     ("Sicherheit", [
        "Die Subunternehmerin hält den SiGe-Plan und die Baustellenordnung ein. Arbeiten in der Höhe nur mit Anseilschutz oder von der Bühne aus; Bühnenführer weisen die Fachkenntnisse nach. Unfälle und Beinaheunfälle sind am selben Tag zu melden.",
    ]),
     ("Gewährleistung und Haftung", [
        "Die Gewährleistungsfrist beträgt drei Jahre und zwei Monate ab Abnahme durch die Bauherrin. Die Subunternehmerin weist eine Betriebshaftpflichtversicherung über mindestens 2.000.000,00 EUR nach.",
    ]),
     ("Schlussbestimmungen", SCHLUSS)],
    unterschriften("Sankt Veit am Forst, am 23.08.2024", "Achleitner Metallbau GmbH", "Stahlmontagen Krainer GmbH")),
    pt=10.5, titel="Subunternehmervertrag")


def agb(jahr, zahlung, bindung, verzug, gewaehr, zusatz):
    return paragrafen(
        f"Allgemeine Geschäftsbedingungen der Achleitner Metallbau GmbH (Fassung {jahr})", [],
        [("Geltung", [
            "Diese Bedingungen gelten für alle Angebote, Lieferungen und Leistungen der Achleitner Metallbau GmbH gegenüber Unternehmern. Abweichende Bedingungen des Kunden gelten nur, wenn wir sie schriftlich anerkennen. Gegenüber Verbrauchern gelten sie, soweit das Konsumentenschutzgesetz nicht zwingend anderes bestimmt.",
        ]),
         ("Angebote und Unterlagen", [
            f"Unsere Angebote sind {bindung} verbindlich. Pläne, Skizzen, Statiken und Muster bleiben unser geistiges Eigentum und dürfen ohne unsere Zustimmung weder vervielfältigt noch Dritten zugänglich gemacht werden. Wird der Auftrag nicht erteilt, so sind sie zurückzugeben; die Planungsleistung wird in diesem Fall nach Aufwand verrechnet, wenn darauf im Angebot hingewiesen wurde.",
        ]),
         ("Preise", [
            "Die Preise verstehen sich in Euro ohne Umsatzsteuer ab Werk Sankt Veit am Forst, sofern nicht Lieferung und Montage ausdrücklich angeboten sind. Naturmaße werden nach tatsächlichem Aufmaß abgerechnet.",
            zusatz,
        ]),
         ("Zahlung", [
            zahlung,
            f"Bei Zahlungsverzug verrechnen wir {verzug}. Die Aufrechnung mit Gegenforderungen ist nur zulässig, wenn diese gerichtlich festgestellt oder von uns anerkannt sind.",
        ]),
         ("Lieferfristen", [
            "Lieferfristen beginnen mit der Klärung aller technischen Einzelheiten, der Freigabe der Werkstattpläne und dem Eingang einer vereinbarten Anzahlung. Sie verlängern sich angemessen bei höherer Gewalt, Lieferverzug unserer Vorlieferanten und bei Änderungswünschen des Kunden.",
        ]),
         ("Montage", [
            "Der Kunde sorgt für freie Zufahrt mit Lkw bis 26 t, tragfähigen Untergrund für Hebezeuge, Baustrom und einen versperrbaren Lagerplatz. Wartezeiten und zusätzliche Anfahrten, die wir nicht zu vertreten haben, werden nach den Regiesätzen laut Angebot verrechnet. Stemm-, Verputz- und Malerarbeiten sind nicht enthalten.",
        ]),
         ("Eigentumsvorbehalt", [
            "Die gelieferte Ware bleibt bis zur vollständigen Bezahlung unser Eigentum. Wird sie mit einem Bauwerk verbunden, so tritt der Kunde seine Forderungen gegen den Bauherrn in Höhe unseres Rechnungsbetrages an uns ab.",
        ]),
         ("Gewährleistung und Schadenersatz", [
            gewaehr,
            "Mängel sind unverzüglich, spätestens binnen acht Tagen ab Übergabe, schriftlich zu rügen. Geringfügige Abweichungen in Farbe und Oberfläche, wie sie bei Feuerverzinkung und Pulverbeschichtung verfahrensbedingt auftreten (Zinkblume, Schlieren, leichte Farbunterschiede zwischen Chargen), sind kein Mangel.",
            "Wir haften für Schäden nur bei Vorsatz und grober Fahrlässigkeit; das gilt nicht für Personenschäden. Der Ersatz von Folgeschäden und entgangenem Gewinn ist ausgeschlossen.",
        ]),
         ("Schlussbestimmungen", [
            "Erfüllungsort ist Sankt Veit am Forst. Es gilt österreichisches Recht unter Ausschluss des UN-Kaufrechts. Gerichtsstand ist das sachlich zuständige Gericht in Murfeld.",
        ])], [], zeichen="Punkt")


dok(V + "AGB/AGB_Achleitner_2019.pdf", "pdf", agb(
    "Jänner 2019", "Rechnungen sind binnen 14 Tagen ab Rechnungsdatum ohne Abzug zahlbar. Bei Aufträgen über 10.000,00 EUR netto ist ein Drittel bei Auftragserteilung, ein Drittel bei Lieferung und ein Drittel nach Fertigstellung fällig.",
    "30 Tage", "Verzugszinsen von 8 % pro Jahr und Mahnspesen von 10,00 EUR je Mahnung",
    "Die Gewährleistungsfrist beträgt zwei Jahre ab Übergabe, für bewegliche Teile (Torantriebe, Schlösser, Beschläge) sechs Monate.",
    "An die Preise halten wir uns vier Wochen gebunden."), titel="AGB 2019", fusszeile=AM["fuss"])
dok(V + "AGB/AGB_Achleitner_Metallbau_2024.docx", "docx", agb(
    "März 2024", "Rechnungen sind binnen 30 Tagen ab Rechnungsdatum ohne Abzug zahlbar. Bei Aufträgen über 15.000,00 EUR netto sind 40 % bei Auftragserteilung, 40 % bei Montagebeginn und 20 % nach Fertigstellung fällig.",
    "60 Tage", "die gesetzlichen Verzugszinsen für Unternehmergeschäfte (9,2 Prozentpunkte über dem Basiszinssatz) und eine Betreibungspauschale von 40,00 EUR",
    "Die Gewährleistungsfrist beträgt drei Jahre ab Übergabe, für bewegliche Teile (Torantriebe, Schlösser, Beschläge) ein Jahr.",
    "Liegen zwischen Angebot und Lieferung mehr als drei Monate, so sind wir berechtigt, nachgewiesene Erhöhungen der Vormaterialpreise für Stahl, Zink und Glas über 5 % weiterzugeben; der Kunde kann in diesem Fall binnen 14 Tagen vom noch nicht gefertigten Teil zurücktreten."),
    autor="S. Achleitner-Roth", titel="AGB 2024", fusszeile=AM["fuss"])

dok(V + "Schulung_Vertraege_am_Bau.pptx", "pptx", folien=[
    ("Verträge am Bau: Was die Projektleitung wissen muss", ["Interne Schulung, 21.11.2024", "Mag. Sabine Achleitner-Roth, mit Beispielen aus unseren Projekten", "Grundlage: ÖNORM B 2110 und unsere Musterverträge"]),
    ("Warum diese Schulung", [
        "2023 und 2024 drei Fälle, in denen wir Geld verloren haben, weil etwas nicht schriftlich war",
        "Zirbenhof: Streit um Mängel, Abnahmeprotokoll war lückenhaft",
        "Sonnleiten: Zusatzleistungen auf Zuruf, erst bei der Schlussrechnung strittig",
        "Ziel: fünf Regeln, die jede Projektleitung auswendig kann"]),
    ("Regel 1: Prüf- und Warnpflicht", [
        "Wir müssen Pläne, Vorleistungen und beigestelltes Material prüfen und schriftlich warnen, wenn etwas nicht passt",
        "Beispiele: Fundamente außer Toleranz, Statik des Bestands unklar, Glasaufbau zu schwach",
        "Warnung immer per Mail an AG und Bauaufsicht, nie nur im Gespräch",
        "Wer nicht warnt, haftet mit, auch wenn der Fehler vom Planer kommt"]),
    ("Regel 2: Zusatzleistungen", [
        "Keine Ausführung ohne schriftliche Beauftragung",
        "Mehrkostenforderung dem Grunde nach anmelden, bevor wir anfangen",
        "Zusatzangebot auf Preisbasis des Hauptangebots, binnen einer Woche",
        "Regiestunden täglich abzeichnen lassen, Regiezettel am Freitag ins Sekretariat"]),
    ("Regel 3: Termine und Pönale", [
        "Pönalisierte Termine stehen im Vertrag, nicht im Bauzeitplan des Poliers",
        "Übliche Sätze bei uns: 0,2 bis 0,3 % je Tag, Deckel 5 %",
        "Behinderung sofort schriftlich anzeigen: Datum, Ursache, Auswirkung",
        "Ohne Behinderungsanzeige keine Fristverlängerung, auch wenn alle Bescheid wissen"]),
    ("Regel 4: Übernahme", [
        "Förmliche Übernahme verlangen, Protokoll mit allen Unterschriften",
        "Mängel einzeln mit Frist eintragen, Fotos anhängen",
        "Benutzt der AG das Werk, gilt es nach 30 Tagen als übernommen: trotzdem schriftlich festhalten",
        "Mit der Übernahme beginnen Gewährleistung und Frist für die Schlussrechnung"]),
    ("Regel 5: Schlussrechnung", [
        "Frist laut ÖNORM: zwei Monate nach Übernahme",
        "Vorbehalt gegen Abstriche binnen drei Monaten ab Zahlung, sonst sind sie weg",
        "Haftrücklass durch Bankgarantie ablösen: Frau Kaltenegger bestellt sie bei der Volksbank",
        "Ablaufdatum der Garantie in die Liste eintragen, Urkunde zurückfordern"]),
    ("Was wir ändern", [
        "Neues Formular Behinderungsanzeige ab 01.12.2024 in der Vorlagenablage",
        "Checkliste Vertragsprüfung vor Unterschrift: Pönale, Sicherstellung, Zahlungsfrist, Gewährleistung",
        "Verträge über 50.000 EUR liest SAR gegen, über 150.000 EUR auch die Kanzlei",
        "Fragen jederzeit an SAR, Durchwahl 12"]),
], autor="S. Achleitner-Roth")

# ===========================================================================
# Verträge/Garantien: Haftrücklassgarantien der Volksbank (Serie)
# ===========================================================================
G = V + "Garantien/"
VOLKSBANK = [">> Volksbank Murfeld eG", ">> Firmenkunden · Hauptplatz 12, 8470 Murfeld", ">> Tel. 03452 555 100"]


def garantie(nr, datum, beguenstigt, vorhaben, vertrag, betrag, worte, ablauf):
    return "\n".join(VOLKSBANK + ["", *beguenstigt, "", f">> Murfeld, {datum}", "",
        f"# Haftrücklassgarantie Nr. {nr}", "",
        f"Wir haben davon Kenntnis, dass Sie mit der Achleitner Metallbau GmbH, Industriestraße 8, 8472 Sankt Veit am Forst, {vertrag} über das Vorhaben {vorhaben} geschlossen haben und dass danach ein Haftrücklass in Höhe von {eur(betrag)} EUR durch eine Bankgarantie abgelöst werden kann.",
        "",
        f"Dies vorausgeschickt, übernehmen wir im Auftrag der Achleitner Metallbau GmbH Ihnen gegenüber unwiderruflich die Garantie bis zum Höchstbetrag von {eur(betrag)} EUR (in Worten: {worte} Euro), indem wir uns verpflichten, über Ihre erste schriftliche Aufforderung, ohne Prüfung des zugrunde liegenden Rechtsverhältnisses und unter Verzicht auf jede Einwendung, binnen acht Bankarbeitstagen Zahlung zu leisten.",
        "",
        f"Diese Garantie erlischt durch Rückstellung dieser Urkunde an uns, spätestens jedoch am {ablauf}, wenn Ihre Inanspruchnahme nicht bis zu diesem Tag mittels eingeschriebenen Briefes bei uns eingelangt ist. Eine Inanspruchnahme per Fax oder E-Mail ist nicht wirksam.",
        "",
        "Die Abtretung der Rechte aus dieser Garantie bedarf unserer Zustimmung. Es gilt österreichisches Recht; Gerichtsstand ist Murfeld.",
        "", "Volksbank Murfeld eG", "Prok. Mag. Elisabeth Hartner          Johann Scheucher"])


dok(G + "Haftruecklassgarantie_Gemeinde_Steg.pdf", "scan", garantie(
    "HG-23-0412", "02.10.2023", ["Gemeinde Sankt Veit am Forst", "Hauptplatz 1", "8472 Sankt Veit am Forst"],
    "Fußgängersteg über den Forstbach", "den Werkvertrag vom 14.03.2023", 4275.00, "viertausendzweihundertfünfundsiebzig", "30.09.2026"))
dok(G + "Haftruecklassgarantie_Raiffbau_Sonnleiten.pdf", "scan", garantie(
    "HG-24-0977", "18.12.2024", ["Raiffbau Wohnen GmbH", "Wohnbaustraße 5", "8010 Graz"],
    "Wohnanlage Sonnleiten, Balkone und Stiegengeländer Haus 1 bis 4", "den Bauvertrag vom 08.02.2024", 9840.00, "neuntausendachthundertvierzig", "31.01.2028"))
dok(G + "scan_0201.pdf", "scan", garantie(
    "HG-24-1203", "09.12.2024", ["Kernstock Logistik GmbH", "Logistikpark 2", "8470 Murfeld"],
    "Lagerhalle Zubau, Stahltragwerk", "den Werkvertrag vom 17.04.2024", 12630.00, "zwölftausendsechshundertdreißig", "15.12.2027"), nn=True)
dok(G + "Haftruecklassgarantie_Landesklinikum.pdf", "scan", garantie(
    "HG-25-0061", "24.02.2025", ["Landesklinikum Murfeld", "Abteilung Bau und Technik", "Spitalgasse 2", "8470 Murfeld"],
    "Trakt C, Fluchtstiege", "den Werkvertrag Nr. LKM-BAU-2024/0318 vom 27.06.2024", 5592.00, "fünftausendfünfhundertzweiundneunzig", "28.02.2028"))
dok(G + "IMG_3318.jpg", "foto", garantie(
    "HG-24-0655", "01.07.2024", ["Weingut Tschermonegg", "Kellerweg 9", "8461 Sulzhof"],
    "Verkostungspavillon, Stahl-Glas-Fassade", "den Werkvertrag vom 11.01.2024", 3318.00, "dreitausenddreihundertachtzehn", "30.06.2027"), nn=True)

# ===========================================================================
# Versicherungen
# ===========================================================================
MV = absender("Murfelder Versicherung AG", "Landesdirektion Steiermark · Gewerbe und Industrie", "Versicherungsplatz 1, 8470 Murfeld",
              "Tel. 03452 555 900 · gewerbe@murfelder-versicherung.example",
              fuss="Murfelder Versicherung AG · FN 900100 m · Sitz Murfeld · UID ATU90010011")
VN = "Versicherungsnehmerin: Achleitner Metallbau GmbH, Industriestraße 8, 8472 Sankt Veit am Forst"
MAKLER = "VMS Versicherungsmakler Südsteiermark GmbH, Betreuer Mag. Florian Ortner"

dok(VS + "Polizze_Betriebshaftpflicht_BH-4471902.pdf", "pdf", "\n".join(MV["kopf"] + [
    "", "# Polizze Betriebshaftpflichtversicherung", "", ">> Polizzennummer: BH-4471902", ">> Ausfertigung vom 05.12.2022 (Neuordnung ab 01.01.2023)", "",
    VN, f"Betreuung: {MAKLER}", "",
    "| Vertragsdaten | |",
    "| Versicherungsbeginn | 01.01.2023, 0 Uhr |",
    "| Versicherungsablauf | 01.01.2028, 0 Uhr, mit jährlicher Verlängerung |",
    "| Hauptfälligkeit | 01.01. jedes Jahres |",
    "| Zahlungsweise | jährlich im Voraus |",
    "| Pauschalversicherungssumme für Personen- und Sachschäden | 5.000.000,00 EUR |",
    "| Jahreshöchstleistung | das Zweifache der Versicherungssumme |",
    "| Genereller Selbstbehalt je Schadenfall | 1.000,00 EUR |",
    "| Vorläufige Jahresprämie einschließlich 11 % Versicherungssteuer | 14.860,00 EUR |",
    "| Bemessungsgrundlage | Jahresumsatz 7.400.000,00 EUR, Prämiensatz 1,809 Promille netto |", "",
    "Vertragsgrundlagen: Allgemeine und Ergänzende Allgemeine Bedingungen für die Haftpflichtversicherung (AHVB/EHVB 2021 der Murfelder Versicherung AG) sowie die nachstehenden Besonderen Bedingungen, die den allgemeinen Bedingungen vorgehen.", "",
    "## Besondere Bedingung 1: Versichertes Risiko",
    "Versichert ist die gesetzliche Haftpflicht der Versicherungsnehmerin aus dem Betrieb eines Unternehmens für Stahl- und Metallbau, Schlosserei, Geländer- und Stiegenbau, Fassadenbau, Hallenbau samt Montage an wechselnden Arbeitsstätten, einschließlich Feuerverzinkung im Lohn durch Dritte, Strahlen und Pulverbeschichten im eigenen Betrieb, Planung und statische Berechnung für eigene Werke sowie Handel mit Bauelementen.",
    "Betriebsstätten: Industriestraße 8 und Bahnhofstraße 31, jeweils 8472 Sankt Veit am Forst. Mitversichert sind die Haftpflicht als Mieterin, Pächterin und Leasingnehmerin von Grundstücken, Gebäuden und Räumen, die Haftpflicht aus Besitz und Verwendung nicht zulassungspflichtiger Stapler und Arbeitsmaschinen auf dem Betriebsgelände sowie aus der Teilnahme an Messen und der Durchführung von Betriebsveranstaltungen.", "",
    "## Besondere Bedingung 2: Versicherungssummen und Sublimits",
    "Die folgenden Sublimits gelten im Rahmen der Pauschalversicherungssumme, nicht zusätzlich zu ihr:",
    "| Deckungserweiterung | Sublimit je Versicherungsfall | Selbstbehalt |",
    "| Erweiterte Produkthaftpflicht einschließlich Aus- und Einbaukosten | 500.000,00 EUR | 10 %, mindestens 2.500,00 EUR |",
    "| Tätigkeitsschäden an bearbeiteten und benachbarten Sachen | 300.000,00 EUR | 10 %, mindestens 500,00, höchstens 5.000,00 EUR |",
    "| Mietsachschäden an Gebäuden und Räumen | 500.000,00 EUR | 1.000,00 EUR |",
    "| Umweltstörung | 1.000.000,00 EUR | 2.500,00 EUR |",
    "| Reine Vermögensschäden | 100.000,00 EUR | 1.000,00 EUR |",
    "| Abhandenkommen von Schlüsseln und Zutrittskarten | 30.000,00 EUR | 250,00 EUR |",
    "| Be- und Entladeschäden an fremden Fahrzeugen | 100.000,00 EUR | 500,00 EUR |", "",
    "## Besondere Bedingung 3: Prämienregulierung",
    "Die Prämie ist eine vorläufige. Die Versicherungsnehmerin meldet bis 31.03. jedes Jahres den Nettoumsatz des abgelaufenen Geschäftsjahres. Weicht er um mehr als 10 % von der Bemessungsgrundlage ab, so wird die Prämie nachverrechnet oder gutgeschrieben und die Bemessungsgrundlage für das laufende Jahr angepasst. Die Mindestprämie beträgt 80 % der vorläufigen Prämie.", "",
    "## Besondere Bedingung 4: Erweiterte Produkthaftpflicht",
    "Mitversichert sind Schadenersatzansprüche Dritter wegen Vermögensschäden, die durch mangelhafte von der Versicherungsnehmerin hergestellte oder gelieferte Erzeugnisse entstehen, insbesondere die Kosten für den Ausbau mangelhafter und den Einbau mangelfreier Erzeugnisse einschließlich der dafür nötigen Gerüste und Hebezeuge. Nicht versichert bleiben die Kosten der Nachlieferung des mangelfreien Erzeugnisses selbst und Vertragsstrafen.", "",
    "## Besondere Bedingung 5: Tätigkeitsschäden",
    "Abweichend von den allgemeinen Bedingungen sind Schäden an jenen Sachen mitversichert, die unmittelbar bearbeitet werden, sowie an Sachen, die sich im Gefahrenbereich der Arbeiten befinden, etwa Verglasungen, Fassaden, Bodenbeläge und Einrichtung. Voraussetzung ist, dass die Versicherungsnehmerin die nach den Umständen gebotenen Schutzmaßnahmen getroffen hat, insbesondere das Abdecken oder Entfernen gefährdeter Sachen.", "",
    "===",
    "## Besondere Bedingung 6: Feuergefährliche Arbeiten",
    "Bei Schweiß-, Schneid-, Löt- und Trennschleifarbeiten außerhalb der eigenen Betriebsstätten gelten folgende Obliegenheiten: Brennbare Gegenstände sind im Umkreis von zehn Metern zu entfernen oder mit nicht brennbaren Schweißschutzdecken abzudecken. Öffnungen, Fugen und Durchbrüche sind abzudichten. Es sind mindestens zwei geeignete Feuerlöscher bereitzuhalten. Nach Abschluss der Arbeiten ist die Arbeitsstelle zwei Stunden lang zu überwachen. Wo der Auftraggeber einen Freigabeschein verlangt, ist dieser einzuholen.",
    "Werden diese Obliegenheiten grob fahrlässig verletzt, so ist der Versicherer im Verhältnis der Schwere des Verschuldens von der Leistung frei, soweit die Verletzung auf den Eintritt oder den Umfang des Schadens Einfluss hatte.", "",
    "## Besondere Bedingung 7: Umweltstörung",
    "Versichert sind Schäden durch plötzliche, vom ordnungsgemäßen Betriebsgeschehen abweichende Vorfälle, etwa den Austritt von Hydrauliköl, Beizmitteln oder Pulverlack. Die Abluft- und Filteranlagen sind nach den Bescheidauflagen zu betreiben und zu warten. Allmählich entstehende Schäden und Sanierungskosten auf eigenen oder gemieteten Grundstücken sind nicht versichert.", "",
    "## Besondere Bedingung 8: Subunternehmer und Arbeitsgemeinschaften",
    "Mitversichert ist die Haftpflicht der Versicherungsnehmerin aus der Beauftragung von Subunternehmern. Die persönliche Haftpflicht der Subunternehmer ist nicht Gegenstand dieses Vertrages; die Versicherungsnehmerin lässt sich von ihnen eine eigene Haftpflichtversicherung mit mindestens 2.000.000,00 EUR nachweisen. Bei Arbeitsgemeinschaften ist der Anteil der Versicherungsnehmerin entsprechend ihrer Beteiligung versichert.", "",
    "## Besondere Bedingung 9: Auslandsdeckung",
    "Versicherungsschutz besteht für Lieferungen und Montagearbeiten in den Mitgliedstaaten der Europäischen Union, in der Schweiz, in Liechtenstein, Norwegen und im Vereinigten Königreich. Für Schadenfälle, die in den USA, Kanada oder Australien eintreten oder dort geltend gemacht werden, besteht kein Versicherungsschutz. Montagearbeiten im Ausland, die länger als drei Monate dauern, sind vorab anzuzeigen.", "",
    "## Besondere Bedingung 10: Planungs- und Berechnungsleistungen",
    "Mitversichert sind Schäden aus Planung, Konstruktion und statischer Berechnung, soweit diese Leistungen für Werke erbracht werden, die die Versicherungsnehmerin selbst herstellt oder montiert. Reine Planungsaufträge für Dritte bedürfen einer eigenen Berufshaftpflichtversicherung.", "",
    "## Besondere Bedingung 11: Gemietete und geliehene Arbeitsmaschinen",
    "Abweichend von den allgemeinen Bedingungen ist die Beschädigung von kurzfristig, das heißt für höchstens drei Monate, gemieteten oder unentgeltlich überlassenen Hubarbeitsbühnen, Teleskopstaplern, Mobilkranen ohne Bedienpersonal, Baggern und sonstigen selbstfahrenden Arbeitsmaschinen mitversichert, soweit dafür keine Maschinenbruch- oder Kaskoversicherung des Vermieters leistet. Das Sublimit beträgt 50.000,00 EUR je Versicherungsfall und 100.000,00 EUR je Versicherungsjahr, der Selbstbehalt 10 % des Schadens, mindestens 1.000,00 EUR.",
    "Nicht versichert sind Reifen- und Kettenschäden, Betriebsschäden durch Bedienungsfehler ohne äußere Einwirkung, Verschleiß sowie Diebstahl und sonstiges Abhandenkommen der Maschine. Das Bedienpersonal muss die für das Gerät vorgeschriebene Unterweisung oder den Fachkenntnisnachweis besitzen.", "",
    "## Besondere Bedingung 12: Be- und Entladeschäden",
    "Mitversichert sind Schäden an fremden Land- und Wasserfahrzeugen sowie Containern beim Be- und Entladen mit Kran oder Stapler. Für Schäden am Ladegut selbst besteht Versicherungsschutz nur, wenn es nicht für die Versicherungsnehmerin bestimmt ist.", "",
    "===",
    "## Besondere Bedingung 13: Obliegenheiten im Versicherungsfall",
    "Jeder Versicherungsfall ist dem Versicherer oder dem betreuenden Makler unverzüglich, spätestens binnen einer Woche ab Kenntnis, in Schriftform anzuzeigen. Die Versicherungsnehmerin gibt kein Anerkenntnis ab und leistet ohne Zustimmung des Versicherers keine Zahlung. Gerichtliche Schriftstücke sind sofort weiterzuleiten. Bei Personenschäden und bei Sachschäden über 20.000,00 EUR ist vorab telefonisch die Schadenhotline 03452 555 911 zu verständigen.", "",
    "## Besondere Bedingung 14: Laufzeit und Dauerrabatt",
    "Im Hinblick auf die vereinbarte Laufzeit von fünf Jahren ist in der Prämie ein Dauerrabatt von 20 % berücksichtigt. Wird der Vertrag vor Ablauf aufgelöst, so ist der Rabatt für die abgelaufene Zeit nachzuzahlen, vermindert um ein Fünftel je vollendetem Versicherungsjahr. Die Kündigungsfrist beträgt drei Monate zum Ablauf, danach drei Monate zur jeweiligen Hauptfälligkeit.",
    "Beide Teile können den Vertrag nach Eintritt eines Versicherungsfalles binnen eines Monats nach Abschluss der Verhandlungen über die Entschädigung kündigen.", "",
    "## Besondere Bedingung 15: Maklerklausel",
    "Der betreuende Makler ist berechtigt, Anzeigen und Willenserklärungen der Versicherungsnehmerin entgegenzunehmen, und verpflichtet, sie unverzüglich an den Versicherer weiterzuleiten.", "",
    "Murfeld, am 05.12.2022", "", "Murfelder Versicherung AG", "Dr. Reinhard Kölbl, Landesdirektor          i. V. Andrea Paierl, Vertragsabteilung Gewerbe",
    "", "===", "# Anhang zur Polizze BH-4471902: Prämienberechnung 2023", "",
    "| Bestandteil | Grundlage | Betrag EUR |",
    "| Grundprämie Betriebshaftpflicht | Umsatz 7.400.000,00 × 1,809 Promille | 13.386,60 |",
    "| Zuschlag erweiterte Produkthaftpflicht | pauschal | 1.240,00 |",
    "| Zuschlag Arbeitsmaschinen (Bedingung 11) | pauschal | 680,00 |",
    "| Zuschlag Planungsleistungen | pauschal | 1.427,64 |",
    "| Zwischensumme vor Rabatt | | 16.734,24 |",
    "| Dauerrabatt 20 % | | - 3.346,85 |",
    "| Nettoprämie | | 13.387,39 |",
    "| Versicherungssteuer 11 % | | 1.472,61 |",
    "| Jahresprämie | | 14.860,00 |", "",
    "Die Prämie ist am 01.01.2023 fällig. Folgeprämien werden jeweils im Dezember vorgeschrieben.",
]), pt=11, fusszeile=MV["fuss"] + " · Polizze BH-4471902", titel="Polizze Betriebshaftpflicht")

dok(VS + "Polizze_Betriebsbuendel_Sach.pdf", "scan", "\n".join(MV["kopf"] + [
    "", "# Polizze Betriebs-Bündelversicherung (Sach und Betriebsunterbrechung)", "", ">> Polizzennummer: SB-7723310", ">> Nachtrag 3 vom 14.11.2024", "",
    VN, "",
    "| Versicherungsort | Sparte | Versicherungssumme EUR | Selbstbehalt EUR |",
    "| Industriestraße 8 | Gebäude (Hallen 1 und 2, Verwaltung), Neuwert | 4.200.000,00 | 500,00 |",
    "| Industriestraße 8 | Betriebseinrichtung und Maschinen, Neuwert | 2.900.000,00 | 500,00 |",
    "| Industriestraße 8 | Vorräte und Kundenware | 450.000,00 | 500,00 |",
    "| Bahnhofstraße 31 | Betriebseinrichtung (Strahl- und Beschichtungsanlage) | 620.000,00 | 500,00 |",
    "| Bahnhofstraße 31 | Vorräte und Kundenware | 180.000,00 | 500,00 |",
    "| beide | Betriebsunterbrechung nach Feuer, Sturm, Leitungswasser; Haftzeit 12 Monate | 2.600.000,00 | 2 Arbeitstage |",
    "| wechselnde Baustellen | Werkzeug und Geräte in Baucontainern, Einbruchdiebstahl | 25.000,00 | 1.000,00 |", "",
    "Versicherte Gefahren: Feuer, Blitzschlag, Explosion, Flugzeugabsturz; Sturm ab 60 km/h, Hagel, Schneedruck; Leitungswasser einschließlich Frostschäden; Einbruchdiebstahl und Vandalismus; Glasbruch (Lichtbänder, Verwaltung).",
    "Sicherheitsvorschriften: Die Einbruchmeldeanlage in der Verwaltung ist außerhalb der Betriebszeit scharf zu schalten. Baucontainer müssen aus Stahl sein und mit Sicherheitsschloss samt Schlossschutz versperrt werden; Werkzeug in Fahrzeugen ist über Nacht nicht versichert. Wasserführende Leitungen in nicht beheizten Räumen sind in der kalten Jahreszeit zu entleeren.",
    "Jahresprämie einschließlich Feuerschutzsteuer und Versicherungssteuer: 11.940,00 EUR. Hauptfälligkeit 01.04. Laufzeit bis 01.04.2029. Unterversicherungsverzicht bis zu einer Abweichung von 10 %.", "",
    "Murfeld, am 14.11.2024", "Murfelder Versicherung AG, Vertragsabteilung Gewerbe",
]), stempel="ABLAGE|Versicherungen|SAR")

dok(VS + "Polizze_Maschinenbruch_MB-2290417.pdf", "pdf", "\n".join(MV["kopf"] + [
    "", "# Polizze Maschinenbruchversicherung", "", ">> Polizzennummer: MB-2290417", ">> Nachtrag 2 vom 28.10.2024 (Einschluss Abkantpresse)", "",
    VN, "Vinkulierung: zugunsten Styria Mobilien Leasing GmbH, Graz, für die Positionen 1 und 4.", "",
    "| Pos. | Maschine | Standort | Neuwert EUR | Selbstbehalt EUR |",
    "| 1 | Faserlaser-Schneidanlage 6 kW, FL6-22-0881 | Industriestraße, Halle 1 | 498.000,00 | 2.500,00 |",
    "| 2 | Bandsäge-Bohranlage CNC, Baujahr 2017 | Industriestraße, Halle 1 | 210.000,00 | 1.500,00 |",
    "| 3 | Einbrennofen mit Brenner und Steuerung | Bahnhofstraße 31 | 96.000,00 | 1.000,00 |",
    "| 4 | CNC-Abkantpresse 220 t, PB220-24-0317 | Industriestraße, Halle 2 | 128.000,00 | 1.500,00 |",
    "| 5 | Schraubenkompressor 37 kW | Industriestraße | 31.000,00 | 500,00 |", "",
    "Versichert sind unvorhergesehen eintretende Beschädigungen und Zerstörungen durch Bedienungsfehler, Ungeschicklichkeit, Konstruktions-, Material- und Ausführungsfehler, Kurzschluss, Überspannung, Versagen von Mess-, Regel- und Sicherheitseinrichtungen sowie Fremdkörper. Für Laserquelle und Optik gilt eine Zeitwertstaffel ab dem vierten Betriebsjahr.",
    "Mehrkosten für Eil- und Luftfracht sowie Überstunden sind bis 20 % des Schadens mitversichert. Der Ausfall der Produktion ist nicht Gegenstand dieser Polizze.",
    "Jahresprämie ab 01.11.2024 einschließlich Versicherungssteuer: 6.380,00 EUR (bisher 5.510,00 EUR). Hauptfälligkeit 01.10.", "",
    "Murfeld, am 28.10.2024", "Murfelder Versicherung AG, Technische Versicherungen",
]), fusszeile=MV["fuss"], titel="Polizze Maschinenbruch")

dok(VS + "scan_0044.pdf", "scan", "\n".join(MV["kopf"] + [
    "", "# Kfz-Flottenvertrag: Fahrzeugaufstellung zur Hauptfälligkeit 01.01.2025", "", ">> Rahmenpolizze: KF-6601288", "",
    VN, "",
    "| Kennzeichen | Fahrzeug | Haftpflicht EUR | Kasko | Kasko EUR | Stufe |",
    "| MF-101 AM | Lkw 3-Achs mit Ladekran, 26 t | 2.310,00 | Teilkasko | 640,00 | 4 |",
    "| MF-212 AM | Lkw 2-Achs Pritsche, 12 t | 1.480,00 | Teilkasko | 410,00 | 3 |",
    "| MF-733 AM | Pritschenwagen Doppelkabine mit Ladekran (Leasing) | 690,00 | Vollkasko | 1.120,00 | 5 |",
    "| MF-340 AM | Kastenwagen Montage 1 | 620,00 | Vollkasko | 780,00 | 2 |",
    "| MF-341 AM | Kastenwagen Montage 2 | 620,00 | Vollkasko | 780,00 | 2 |",
    "| MF-342 AM | Kastenwagen Montage 3 | 655,00 | Teilkasko | 290,00 | 6 |",
    "| MF-518 AM | Kombi Bauleitung | 410,00 | Vollkasko | 690,00 | 1 |",
    "| MF-519 AM | Kombi Bauleitung | 410,00 | Vollkasko | 690,00 | 3 |",
    "| MF-600 AM | Pkw Geschäftsführung | 385,00 | Vollkasko | 940,00 | 0 |",
    "| MF-77 ANH | Tieflade-Anhänger 3,5 t | 95,00 | keine | 0,00 | – |",
    "| MF-78 ANH | Langmaterial-Nachläufer | 255,00 | keine | 0,00 | – |", "",
    "Summe Haftpflicht 7.930,00 EUR, Summe Kasko 6.340,00 EUR, Flottenrabatt 7 % auf die Gesamtprämie: minus 998,90 EUR. Jahresprämie 2025 einschließlich Versicherungssteuer, ohne motorbezogene Versicherungssteuer: 13.271,10 EUR.",
    "Versicherungssumme Haftpflicht 20.000.000,00 EUR pauschal. Selbstbehalt Vollkasko 600,00 EUR, Teilkasko 350,00 EUR. Schadenfreiheitsrabatt wird je Fahrzeug geführt; drei schadenfreie Jahre der gesamten Flotte erhöhen den Flottenrabatt auf 10 %.",
    "Lenkerklausel: Fahrzeuge dürfen von allen Beschäftigten mit gültiger Lenkberechtigung gelenkt werden, Lehrlinge nur in Begleitung.", "",
    "Murfeld, am 02.12.2024", "Murfelder Versicherung AG, Kfz-Flotte",
]), nn=True)

dok(VS + "Polizze_Rechtsschutz.pdf", "pdf", "\n".join(MV["kopf"] + [
    "", "# Polizze Firmen-Rechtsschutzversicherung", "", ">> Polizzennummer: RS-3318450", ">> Ausfertigung vom 20.02.2021", "",
    VN, "",
    "## Versicherte Bausteine",
    "| Baustein | Versichert | Anmerkung |",
    "| Schadenersatz- und Straf-Rechtsschutz | ja | für Unternehmen und alle Beschäftigten in Ausübung ihrer Tätigkeit |",
    "| Arbeitsgerichts-Rechtsschutz | ja | als Dienstgeberin |",
    "| Sozialversicherungs-Rechtsschutz | ja | |",
    "| Allgemeiner Vertrags-Rechtsschutz für den Betriebsbereich | ja | Streitwertgrenze siehe unten |",
    "| Rechtsschutz für Grundstückseigentum und Miete | ja | beide Betriebsstätten |",
    "| Lenker- und Fahrzeug-Rechtsschutz | ja | alle auf die Versicherungsnehmerin zugelassenen Fahrzeuge |",
    "| Steuer-Rechtsschutz vor Gerichten | nein | |", "",
    "## Versicherungssumme und Grenzen",
    "Die Versicherungssumme beträgt 150.000,00 EUR je Versicherungsfall. Im Vertrags-Rechtsschutz besteht Versicherungsschutz für die Geltendmachung und Abwehr von Ansprüchen aus Verträgen über Lieferungen und Leistungen nur, wenn der Streitwert 3.000,00 EUR übersteigt und die Streitwertgrenze von 50.000,00 EUR nicht überschreitet. Liegt der Streitwert darüber, so besteht kein Versicherungsschutz, auch nicht anteilig. Das Inkasso unbestrittener Forderungen ist bis zu drei Fällen je Jahr mitversichert.",
    "Selbstbehalt 10 % der Kosten, mindestens 400,00 EUR; er entfällt, wenn ein Anwalt aus der Empfehlungsliste des Versicherers beauftragt wird.", "",
    "## Wartezeit",
    "Für Vertrags-, Arbeitsgerichts- und Miet-Rechtsschutz gilt eine Wartezeit von drei Monaten ab Versicherungsbeginn. Der Versicherungsfall gilt mit dem ersten behaupteten Verstoß als eingetreten.", "",
    "## Prämie und Laufzeit",
    "Jahresprämie einschließlich Versicherungssteuer 2.150,00 EUR, Hauptfälligkeit 01.03., Beginn 01.03.2021, Laufzeit zehn Jahre mit Kündigungsrecht zum Ende des dritten Jahres und danach jährlich.", "",
    "Murfeld, am 20.02.2021", "Murfelder Versicherung AG, Rechtsschutz",
]), fusszeile=MV["fuss"], titel="Polizze Rechtsschutz")

dok(VS + "Angebot_Cyberversicherung_2024.pdf", "pdf", brief(
    absender("VMS Versicherungsmakler Südsteiermark GmbH", "Unabhängiger Versicherungsmakler und Berater in Versicherungsangelegenheiten",
             "Grazer Straße 14, 8470 Murfeld", "Tel. 03452 555 630 · ortner@vms-makler.example"),
    EMPF + ["z. H. Frau Mag. Achleitner-Roth"], "Murfeld, 19.11.2024", "Angebot Cyber-Versicherung, wie im Jahresgespräch besprochen", [
        "Sehr geehrte Frau Mag. Achleitner-Roth,",
        "wie am 12.11. vereinbart, haben wir für Ihr Unternehmen drei Angebote für eine Cyber-Versicherung eingeholt. Das aus unserer Sicht beste Angebot stammt von der Alpenschild Versicherung AG:",
        "Versicherungssumme 500.000,00 EUR je Versicherungsfall und Jahr. Versichert sind Eigenschäden (Wiederherstellung von Daten und Systemen, Betriebsunterbrechung nach 12 Stunden Wartezeit bis 90 Tage, Forensik, Krisenberatung), Drittschäden (Datenschutzverletzungen, Vertragsstrafen gegenüber Zahlungsdienstleistern) und Erpressung durch Schadsoftware. Selbstbehalt 2.500,00 EUR. Jahresprämie 2.380,00 EUR einschließlich Versicherungssteuer.",
        "Voraussetzungen laut Fragebogen: tägliche Datensicherung mit einer vom Netz getrennten Kopie, Zwei-Faktor-Anmeldung für Fernzugriffe und E-Mail, Sicherheitsupdates binnen 30 Tagen, jährliche Schulung der Beschäftigten. Die Steuerungsrechner der Laseranlage und der Abkantpresse gelten als versichert, wenn sie in einem eigenen Netzsegment betrieben werden. Herr Pölzl hat den Fragebogen bereits mit uns durchgesehen; offen ist nur der Punkt Zwei-Faktor-Anmeldung beim Fernwartungszugang des Maschinenherstellers.",
        "Die beiden anderen Angebote (Summe 250.000,00 EUR zu 1.690,00 EUR und Summe 1.000.000,00 EUR zu 4.120,00 EUR) lege ich zum Vergleich bei. Das Angebot ist bis 31.01.2025 gültig. Einen Abschluss hat die Geschäftsführung bisher nicht beauftragt.",
    ], "Mit freundlichen Grüßen\n\nMag. Florian Ortner"), titel="Angebot Cyber")

dok(VS + "Versicherungsübersicht_2025.xlsx", "xlsx", blaetter=[("Übersicht", [
    ["Versicherungsübersicht Achleitner Metallbau GmbH, Stand 10.01.2025", None, None, None, None, None, None, None],
    ["Alle Verträge bei der Murfelder Versicherung AG, betreut über VMS Versicherungsmakler (Mag. Ortner). Zuständig im Haus: SAR, Schäden meldet R. Temmel."],
    [],
    ["Sparte", "Polizze", "Versicherungssumme", "Selbstbehalt", "Jahresprämie EUR", "Hauptfälligkeit", "Ablauf", "Anmerkung"],
    ["Betriebshaftpflicht", "BH-4471902", "5.000.000 pauschal", "1.000, Tätigkeitsschäden 10 % (500 bis 5.000)", 15890.00, "01.01.", "01.01.2028", "vorläufig, Umsatzmeldung bis 31.03."],
    ["Betriebsbündel Sach und BU", "SB-7723310", "Gebäude 4,2 Mio., Einrichtung 2,9 Mio., BU 2,6 Mio.", "500, Baucontainer 1.000", 11940.00, "01.04.", "01.04.2029", "Summen 2024 angepasst"],
    ["Maschinenbruch", "MB-2290417", "5 Maschinen, zusammen 963.000", "500 bis 2.500 je Maschine", 6380.00, "01.10.", "jährlich", "vinkuliert an Leasing"],
    ["Kfz-Flotte", "KF-6601288", "Haftpflicht 20 Mio.", "Vollkasko 600, Teilkasko 350", 13271.10, "01.01.", "jährlich", "11 Fahrzeuge und Anhänger"],
    ["Rechtsschutz", "RS-3318450", "150.000", "10 %, mindestens 400", 2150.00, "01.03.", "01.03.2031", "Vertragsstreit nur bis 50.000"],
    ["Cyber", "Angebot liegt vor", "500.000", "2.500", None, None, None, "Entscheidung GF offen"],
    [],
    ["Summe Jahresprämien", None, None, None, 49631.10],
])], autor="S. Achleitner-Roth")

dok(VS + "Praemienvorschreibung_Haftpflicht_2025.pdf", "scan", brief(
    MV, EMPF, "Murfeld, 03.12.2024", "Prämienvorschreibung 2025 · Polizze BH-4471902 · Betriebshaftpflicht", [
        "Sehr geehrte Damen und Herren,",
        "für das Versicherungsjahr 01.01.2025 bis 01.01.2026 schreiben wir Ihnen die Folgeprämie vor. Auf Grundlage Ihrer Umsatzmeldung vom 22.03.2024 (Nettoumsatz 2023: 7.912.400,00 EUR) wurde die Bemessungsgrundlage angepasst.",
        "Vorläufige Jahresprämie 2025 einschließlich 11 % Versicherungssteuer: 15.890,00 EUR. Nachverrechnung für 2024 aus der Prämienregulierung: 1.029,40 EUR. Gesamtbetrag: 16.919,40 EUR, fällig am 01.01.2025.",
        "Der Betrag wird von Ihrem Konto IBAN AT22 9999 7000 0815 4400 eingezogen. Wir ersuchen um Ihre Umsatzmeldung für 2024 bis 31.03.2025.",
    ], "Mit freundlichen Grüßen\nMurfelder Versicherung AG, Inkasso Gewerbe\nDieses Schreiben wurde maschinell erstellt und trägt keine Unterschrift."),
    stempel="EINGELANGT|06. Dez. 2024|Achleitner Metallbau")

dok(VS + "Präsentation1.pptx", "pptx", folien=[
    ("Jahresgespräch Versicherungen 2024", ["Achleitner Metallbau GmbH", "12.11.2024, Besprechungsraum Verwaltung", "VMS Versicherungsmakler Südsteiermark, Mag. Florian Ortner"]),
    ("Tagesordnung", ["Schadenverlauf 2020 bis 2024", "Änderungen im Betrieb: neue Maschine, Umsatz, Fuhrpark", "Marktlage und Prämien 2025", "Lücken: Cyber, Montage, Führungskräfte", "Nächste Schritte"]),
    ("Schadenverlauf", [
        "Schadenquote über fünf Jahre, alle Sparten: 41 % (Zahlungen und Reserven im Verhältnis zur Prämie)",
        "Betriebshaftpflicht allein: 23 %, sehr gut für die Branche",
        "Sach: 68 %, getrieben vom Hagel im August 2024 und vom Einbruch im Baucontainer",
        "Kfz: 47 %, zwei Parkschäden und ein Auffahrunfall",
        "Folge: keine Sanierungsforderung des Versicherers, Dauerrabatt bleibt"]),
    ("Änderungen im Betrieb", [
        "Abkantpresse seit 11/2024 in der Maschinenbruchpolizze, Prämie plus 870 EUR",
        "Umsatz 2023 über der Bemessungsgrundlage: Nachverrechnung Haftpflicht rund 1.000 EUR",
        "Photovoltaik Halle 2: im Gebäudewert enthalten, Ertragsausfall nicht versichert",
        "Freifläche Bahnhofstraße: Ware im Freien nur gegen Feuer versichert, nicht gegen Diebstahl"]),
    ("Markt 2025", [
        "Sachversicherer verlangen nach den Unwettern 2024 im Schnitt 8 bis 12 % mehr",
        "Für Achleitner ausverhandelt: Sach plus 4 %, Haftpflicht unverändert im Satz",
        "Kfz: Flottenrabatt bleibt bei 7 %, 10 % erst nach drei schadenfreien Jahren",
        "Selbstbehalt Sach von 500 auf 1.000 EUR würde 6 % Prämie sparen: Empfehlung ja"]),
    ("Lücken und Vorschläge", [
        "Cyber: bisher nichts versichert, Angebot bis Ende November",
        "Montageversicherung für Projekte über 300.000 EUR: fallweise, Angebot je Projekt",
        "Manager-Haftpflicht für Geschäftsführung und Prokuristin: ab rund 1.400 EUR im Jahr",
        "Elektronikversicherung für Server und Messgeräte: derzeit über Sach nur gegen Feuer und Einbruch"]),
    ("Nächste Schritte", [
        "Ortner: Cyber-Angebote bis 20.11., Vergleich Selbstbehalt Sach bis 30.11.",
        "Achleitner-Roth: Entscheidung Cyber und Selbstbehalt bis Jahresende",
        "Temmel: Schadenmeldungen künftig binnen drei Tagen mit Fotos an den Makler",
        "Nächstes Jahresgespräch: November 2025"]),
], autor="F. Ortner", nn=True)

dok(VS + "Certificate_of_Insurance_2025.pdf", "pdf", "\n".join(MV["kopf"] + [
    "", "# Certificate of Insurance", "", ">> Murfeld, 14 January 2025", "",
    "To whom it may concern", "",
    "We hereby confirm that Achleitner Metallbau GmbH, Industriestraße 8, 8472 Sankt Veit am Forst, Austria, holds the following general and product liability insurance with our company:", "",
    "| Policy number | BH-4471902 |",
    "| Insured business | Steel and metal construction, railings and stairs, facades, hall construction, including installation on site |",
    "| Period of insurance | 1 January 2025 to 1 January 2026, renewed annually |",
    "| Limit of indemnity | EUR 5,000,000 combined single limit for bodily injury and property damage, twice in the annual aggregate |",
    "| Extended product liability | EUR 500,000 per occurrence |",
    "| Territorial scope | European Union, Switzerland, Liechtenstein, Norway and the United Kingdom |",
    "| Excluded territories | United States of America, Canada, Australia |", "",
    "The premium for the current period has been paid. This certificate is issued for information only. It confers no rights on the holder and does not amend, extend or alter the cover provided by the policy.",
    "", "Murfelder Versicherung AG", "Andrea Paierl, Commercial Lines Underwriting",
]), fusszeile=MV["fuss"], titel="Certificate of Insurance")

# --- Schadensmeldungen (Serie, gleiches Formular) ---------------------------
SCH = VS + "Schäden/"


def schadensmeldung(sparte, polizze, schadennr, datum_meldung, tag, ort, hergang, beschaedigt, hoehe, dritte, polizei, zeugen, melder):
    return "\n".join([
        "# Schadensmeldung an die Murfelder Versicherung AG", "",
        "Versicherungsnehmerin: Achleitner Metallbau GmbH, Industriestraße 8, 8472 Sankt Veit am Forst",
        f"Sparte: {sparte} · Polizze: {polizze} · Schadennummer des Versicherers: {schadennr}",
        f"Gemeldet am {datum_meldung} über VMS Versicherungsmakler (Mag. Ortner)", "",
        "| Angabe | Eintrag |",
        f"| Schadentag und Uhrzeit | {tag} |",
        f"| Schadenort | {ort} |",
        f"| Beschädigte oder entwendete Sachen | {beschaedigt} |",
        f"| Geschätzte Schadenhöhe netto | {hoehe} |",
        f"| Geschädigte Dritte | {dritte} |",
        f"| Polizeiliche Anzeige | {polizei} |",
        f"| Zeugen | {zeugen} |", "",
        "## Schadenhergang", hergang, "",
        "## Erklärung",
        "Die Angaben wurden nach bestem Wissen gemacht. Ein Anerkenntnis gegenüber Dritten wurde nicht abgegeben. Die Versicherungsnehmerin ist zum Vorsteuerabzug berechtigt.", "",
        f"Sankt Veit am Forst, {datum_meldung}", f"{melder}",
    ])


dok(SCH + "Schadensmeldung_2023-02_Leitungswasser.pdf", "pdf", schadensmeldung(
    "Leitungswasser (Betriebsbündel)", "SB-7723310", "23/LW/004417", "16.02.2023", "in der Nacht vom 13. auf den 14.02.2023, entdeckt um 5:40 Uhr",
    "Bahnhofstraße 31, Anbau (Garderobe und Sanitärräume)",
    "Nach mehreren Nächten mit Temperaturen unter minus 12 Grad ist im Anbau die Kaltwasserleitung an der Außenwand hinter den Waschbecken aufgefroren und beim Auftauen an einer Lötstelle geplatzt. Der Heizkörper in der Garderobe war wegen eines defekten Thermostatventils kalt. Das Wasser ist rund fünf Stunden ausgetreten und unter der Tür in die Halle gelaufen. Herr Hodžić hat beim Aufsperren den Hauptwasserhahn geschlossen und die Hausverwaltung verständigt. Trocknungsgeräte wurden am selben Tag aufgestellt.",
    "Gipskartonwände und Dämmung im Anbau, Bodenbelag Garderobe, 14 Spinde (Sockel aufgequollen), zwei Paletten Pulverlack in Kartons (durchnässt), Trocknung",
    "8.400,00 EUR", "Gebäudeschaden betrifft die Vermieterin (Bahnhofsareal Sankt Veit Liegenschafts GmbH), dort eigens gemeldet", "nein",
    "Elvir Hodžić, Ing. Hubert Pongratz (Hausverwaltung)", "Roswitha Temmel, Sekretariat"), titel="Schadensmeldung")
dok(SCH + "scan_0176.pdf", "scan", schadensmeldung(
    "Einbruchdiebstahl (Betriebsbündel, Baucontainer)", "SB-7723310", "24/ED/001962", "19.03.2024", "Wochenende 16./17.03.2024, entdeckt am Montag, 18.03.2024, 6:50 Uhr",
    "Baustelle Wohnanlage Sonnleiten, Haus 3, Baucontainer der Versicherungsnehmerin",
    "Unbekannte Täter haben das Vorhängeschloss samt Schlossschutz des Stahlcontainers mit einem Trennschleifer aufgeschnitten und Werkzeug entwendet. Der Container stand innerhalb des Bauzauns; das Zauntor war laut Polier der Baufirma am Freitag um 16 Uhr versperrt worden. Die Schnittspuren und das zerstörte Schloss wurden von der Polizei fotografiert. Auch ein Container des Elektrikers wurde aufgebrochen.",
    "2 Magnetkernbohrmaschinen, 1 Schweißinverter 200 A samt Schlauchpaket, 3 Akku-Schlagschrauber mit Ladegeräten und 8 Akkus, 1 Rotationslaser, 2 Winkelschleifer, Kleinwerkzeug; Vorhängeschloss und Schlossschutz",
    "11.250,00 EUR (Wiederbeschaffung laut Liste des Einkaufs)", "keine", "ja, Polizeiinspektion Murfeld, GZ PAD/24/00418773/001/KRIM",
    "Anton Gschier (Obermonteur), Polier der Baumeisterfirma", "Roswitha Temmel, Sekretariat"), nn=True, stempel="GESENDET|19.03.2024 per Mail")
dok(SCH + "Schadensmeldung_2024-06_Haftpflicht_Oswald.docx", "docx", schadensmeldung(
    "Betriebshaftpflicht (Tätigkeitsschaden)", "BH-4471902", "24/HV/011386", "24.06.2024", "Freitag, 21.06.2024, gegen 10:30 Uhr",
    "Einfamilienhaus Dr. Gernot Oswald, Am Rosenhang 6, 8472 Sankt Veit am Forst, Wohnzimmer und Terrasse",
    "Bei der Montage eines Terrassengeländers hat unser Monteur die Fußplatten an der Betonplatte mit dem Winkelschleifer nachgearbeitet und zwei Laschen angeheftet. Der Funkenflug hat die dreiteilige Hebeschiebetür getroffen; in drei Scheiben haben sich Schleifperlen eingebrannt. Die Tür stand einen Spalt offen, dahinter sind auf dem Eichenparkett des Wohnzimmers auf rund 3 m² Brandflecken entstanden. Eine Schweißschutzdecke war im Fahrzeug, wurde aber nicht aufgelegt. Herr Dr. Oswald hat den Schaden sofort bemerkt; die Arbeiten wurden unterbrochen.",
    "3 Isolierglasscheiben der Hebeschiebetür samt Dichtungen (Kostenvoranschlag Glas Lackner 2.760,00 EUR), Eichenparkett Wohnzimmer, Abschleifen und Versiegeln der gesamten Fläche von 38 m² (Kostenvoranschlag Tischlerei 4.140,00 EUR)",
    "6.900,00 EUR", "Dr. Gernot Oswald, Eigentümer", "nein",
    "Markus Prettenthaler (Projektleitung, am Nachmittag vor Ort), Dr. Oswald", "Roswitha Temmel, Sekretariat"), autor="R. Temmel")
dok(SCH + "IMG_3907.jpg", "foto", schadensmeldung(
    "Sturm und Hagel (Betriebsbündel)", "SB-7723310", "24/ST/007731", "19.08.2024", "Samstag, 17.08.2024, zwischen 17:15 und 17:40 Uhr",
    "Industriestraße 8, Halle 2 (Dach) und Hof",
    "Bei dem Unwetter über dem Bezirk Murfeld haben Hagelkörner bis 5 cm neun der zwölf Lichtkuppeln der Halle 2 durchschlagen. Regenwasser ist auf die Abkantplätze und auf lagernde Bleche gelaufen. Die Feuerwehr Sankt Veit hat die Öffnungen noch am Abend mit Planen abgedeckt.",
    "9 Lichtkuppeln, Dachbahn an zwei Stellen, 14 Module der Photovoltaik, Blechpakete (Flugrost), Firmenschild",
    "23.700,00 EUR", "keine", "nein, Einsatzbestätigung der Feuerwehr liegt bei",
    "Dominik Pölzl (Bereitschaft), Feuerwehr Sankt Veit", "Roswitha Temmel"), nn=True)
dok(SCH + "Schadensmeldung_2025-01_Haftpflicht_Pkw.pdf", "scan", schadensmeldung(
    "Betriebshaftpflicht", "BH-4471902", "25/HV/000713", "23.01.2025", "Mittwoch, 22.01.2025, 14:10 Uhr",
    "Murfeld, Lindengasse, öffentlicher Parkstreifen vor der Wirtschaftszufahrt des Landesklinikums",
    "Beim Abladen eines Geländerelementes für die Fluchtstiege vom Lkw mit dem Ladekran hat sich ein Hebeband am Paket verschoben. Das Element (rund 85 kg) ist aus etwa einem Meter Höhe gekippt und auf die Motorhaube und den linken Kotflügel eines auf dem Parkstreifen abgestellten Pkw gefallen. Der Bereich war mit Leitkegeln abgesperrt, der Pkw stand außerhalb der Absperrung. Personen wurden nicht verletzt.",
    "Pkw Kombi, Kennzeichen MF-284 KR: Motorhaube, Kotflügel links, Scheinwerfer links (Kostenvoranschlag der Fachwerkstätte 4.380,00 EUR brutto für die Halterin)",
    "4.380,00 EUR", "Ingrid Kraxner, 8470 Murfeld, Halterin des Pkw (Pflegerin im Klinikum)", "ja, Unfallaufnahme durch die Polizeiinspektion Murfeld, kein Personenschaden",
    "Anton Gschier, Lukas Ferstl (Lehrling), Portier Lindengasse", "Roswitha Temmel, Sekretariat"), guete="schlecht")

dok(SCH + "Deckungsablehnung_teilweise_24-HV-011386.pdf", "scan", brief(
    MV, EMPF + ["über VMS Versicherungsmakler Südsteiermark GmbH"], "Murfeld, 02.08.2024",
    "Schadennummer 24/HV/011386 · Polizze BH-4471902 · Schadentag 21.06.2024 · Anspruchsteller Dr. Gernot Oswald", [
        "Sehr geehrte Damen und Herren,",
        "wir haben den Schadenfall nach Einlangen der Kostenvoranschläge und nach dem Lokalaugenschein unseres Sachverständigen Ing. Maierhofer vom 11.07.2024 geprüft und teilen Ihnen das Ergebnis mit.",
        "Verglasung der Hebeschiebetür: Die Haftung Ihres Unternehmens ist dem Grunde nach gegeben. Wir anerkennen die Kosten für drei Isolierglasscheiben samt Dichtungen mit 2.760,00 EUR. Nach Abzug des vereinbarten Selbstbehaltes für Tätigkeitsschäden von 500,00 EUR überweisen wir 2.260,00 EUR direkt an den Anspruchsteller.",
        "Eichenparkett im Wohnzimmer: Für diesen Teil des Schadens können wir keine Leistung erbringen. Nach der Besonderen Bedingung 6 der Polizze sind bei Trennschleif- und Schweißarbeiten außerhalb der Betriebsstätte brennbare Gegenstände im Umkreis von zehn Metern zu entfernen oder mit Schweißschutzdecken abzudecken und Öffnungen abzudichten. Ihr Mitarbeiter hat nach eigenen Angaben die mitgeführte Decke nicht aufgelegt und bei geöffneter Schiebetür gearbeitet, obwohl der Parkett unmittelbar dahinter lag. Wir werten das als grob fahrlässige Verletzung einer Obliegenheit, die für den Schaden am Parkett ursächlich war. Hinsichtlich der 4.140,00 EUR laut Kostenvoranschlag der Tischlerei sind wir daher leistungsfrei.",
        "Unabhängig davon weisen wir darauf hin, dass der Kostenvoranschlag das Abschleifen der gesamten Wohnzimmerfläche von 38 m² vorsieht, obwohl nach Ansicht unseres Sachverständigen eine Teilsanierung von rund 12 m² mit Kosten von etwa 1.600,00 EUR genügen würde.",
        "Gegen diese Entscheidung können Sie binnen eines Jahres Klage einbringen; andernfalls sind wir von der Verpflichtung zur Leistung frei (§ 12 Abs. 3 VersVG). Für ein Gespräch steht Ihnen unsere Sachbearbeiterin Frau Wippel unter der Durchwahl 942 zur Verfügung.",
    ], "Mit freundlichen Grüßen\n\nMurfelder Versicherung AG\nSchadenabteilung Haftpflicht\ni. A. Karin Wippel"),
    stempel="EINGELANGT|06. Aug. 2024|Achleitner Metallbau")

dok(SCH + "Mappe2.xlsx", "xlsx", blaetter=[("Tabelle1", [
    ["Schadenverlauf 2022 bis 2025 (für Makler, Stand 31.01.2025)", None, None, None, None, None, None],
    [],
    ["lfd.", "Schadentag", "Sparte", "Kurzbeschreibung", "gemeldet EUR", "Zahlung Versicherer EUR", "Status"],
    [1, "04.07.2022", "Kfz Kasko", "Parkschaden Kombi Bauleitung, Supermarkt Murfeld", 1870.00, 1270.00, "erledigt"],
    [2, "14.02.2023", "Leitungswasser", "Rohrbruch nach Frost, Anbau Bahnhofstraße", 8400.00, 7900.00, "erledigt"],
    [3, "28.09.2023", "Kfz Haftpflicht", "Auffahrunfall Kastenwagen Montage 3, Kreisverkehr", 3250.00, 3250.00, "erledigt, Rückstufung"],
    [4, "17.03.2024", "Einbruchdiebstahl", "Einbruch Baucontainer Sonnleiten", 11250.00, 10250.00, "erledigt"],
    [5, "21.06.2024", "Haftpflicht", "Funkenflug bei Geländermontage, Kunde Dr. O.", 6900.00, 2260.00, "teilweise abgelehnt, Rest selbst bezahlt"],
    [6, "17.08.2024", "Sturm/Hagel", "Lichtkuppeln Halle 2, PV-Module", 23700.00, 15000.00, "Akonto, Endabrechnung offen"],
    [7, "02.10.2024", "Kfz Kasko", "Parkschaden Pkw GF, Tiefgarage Graz", 2140.00, 1540.00, "erledigt"],
    [8, "22.01.2025", "Haftpflicht", "Geländerelement auf Pkw, Lindengasse Murfeld", 4380.00, None, "in Prüfung"],
    [],
    ["Summe", None, None, None, 61890.00, 41470.00],
])], autor="R. Temmel", nn=True)

# ===========================================================================
# Behörden
# ===========================================================================
BH = [">> Bezirkshauptmannschaft Murfeld", ">> Anlagenreferat", ">> Hauptplatz 3, 8470 Murfeld",
      ">> Bearbeiterin: Mag. Christine Url-Deutschmann, Tel. 03452 555 250-314"]

dok(B + "Bescheid_Betriebsanlage_Bahnhofstrasse.pdf", "scan", "\n".join(BH + [
    "", "Achleitner Metallbau GmbH", "z. H. Herrn Gerhard Achleitner", "Industriestraße 8", "8472 Sankt Veit am Forst", "",
    ">> GZ: BHMF-GEW-2023/1184-7", ">> Murfeld, am 02.10.2023", "",
    "!! Achleitner Metallbau GmbH, Betriebsanlage Bahnhofstraße 31, Sankt Veit am Forst; Änderung durch Errichtung und Betrieb einer Strahl- und Pulverbeschichtungsanlage; gewerbebehördliche Genehmigung", "",
    "# Bescheid", "",
    "## Spruch I: Genehmigung",
    "Die Bezirkshauptmannschaft Murfeld erteilt der Achleitner Metallbau GmbH gemäß §§ 74, 77 und 81 der Gewerbeordnung 1994 in Verbindung mit § 93 des ArbeitnehmerInnenschutzgesetzes die gewerbebehördliche Genehmigung für die Änderung der mit Bescheid vom 18.06.2019, GZ BHMF-GEW-2019/0377-5, genehmigten Betriebsanlage am Standort Bahnhofstraße 31, Grundstück Nr. 412/7, KG Sankt Veit, nach Maßgabe der mit dem Genehmigungsvermerk versehenen Projektunterlagen und der folgenden Beschreibung.",
    "",
    "## Beschreibung der Änderung",
    "In der bestehenden Halle werden errichtet und betrieben: eine Freistrahlkabine (6,0 × 4,0 × 3,5 m) mit Strahlmittelrückführung und Patronenfilter, Luftleistung 9.000 m³/h; eine Pulverbeschichtungskabine (8,0 × 3,2 × 3,5 m) mit Handpistolen, Zyklon und Nachfilter, Luftleistung 12.000 m³/h, mit Rückführung der gereinigten Luft in die Halle; ein gasbeheizter Kammer-Einbrennofen (8,5 × 2,4 × 3,2 m, Nennwärmeleistung 320 kW, Betriebstemperatur bis 220 °C) mit Fortluftführung über Dach, Mündung 2,0 m über First; eine Hängebahn mit Hub- und Senkstation; ein Pulverlager für höchstens 2.000 kg in einem eigenen Brandabschnitt.",
    "Betriebszeiten: Montag bis Freitag von 6 bis 22 Uhr, Samstag von 6 bis 14 Uhr. Beschäftigte am Standort: bis zu neun Personen in zwei Schichten.",
    "",
    "## Spruch II: Auflagen",
    "Die Genehmigung wird unter Vorschreibung folgender Auflagen erteilt:",
    "",
    "!! A. Gewerbetechnik und Maschinensicherheit",
    "1. Die Anlagen sind projektgemäß zu errichten. Die Fertigstellung ist der Behörde unter Anschluss der Konformitätserklärungen der Hersteller und einer Bestätigung des Errichters der Gasanlage schriftlich anzuzeigen.",
    "2. Die elektrische Anlage ist vor Inbetriebnahme und danach alle drei Jahre von einer Elektrofachkraft zu prüfen; in den explosionsgefährdeten Bereichen jährlich. Die Befunde sind im Anlagenbuch aufzubewahren.",
    "3. Die Pulverbeschichtungskabine darf nur betrieben werden, wenn die Absaugung läuft. Die Verriegelung zwischen Absaugung und Pistolenversorgung ist halbjährlich auf Funktion zu prüfen.",
    "4. Der Einbrennofen ist mit einer Temperaturüberwachung auszustatten, die den Brenner bei 250 °C selbsttätig abschaltet. Die Gasstrecke ist jährlich durch den Kundendienst des Brennerherstellers zu warten.",
    "5. Die Hängebahn samt Hub- und Senkstation ist vor der ersten Inbetriebnahme einer Abnahmeprüfung und danach jährlich einer wiederkehrenden Prüfung zu unterziehen.",
    "6. Die Strahlkabine darf nur mit Atemschutzhaube mit Frischluftversorgung betreten werden, solange gestrahlt wird. Die Tür ist mit dem Strahlvorgang zu verriegeln.",
    "",
    "!! B. Brand- und Explosionsschutz",
    "7. Für die Pulverbeschichtungskabine, den Zyklon, den Nachfilter und das Pulverlager ist ein Explosionsschutzdokument zu erstellen und aktuell zu halten. Die Zonen sind am Boden dauerhaft zu kennzeichnen.",
    "8. Alle leitfähigen Teile der Kabine, die Gehänge und die Werkstücke sind zu erden. Der Ableitwiderstand der Gehänge ist wöchentlich zu messen und aufzuzeichnen; Gehänge mit Pulveraufbau über 2 mm sind zu entschichten.",
    "9. Pulverablagerungen in der Kabine und im Umkreis von fünf Metern sind arbeitstäglich mit einem für brennbare Stäube zugelassenen Industriesauger zu entfernen. Das Abblasen mit Druckluft ist verboten.",
    "10. Das Pulverlager ist als eigener Brandabschnitt mit Wänden und Decke in der Feuerwiderstandsklasse REI 90 und einer selbstschließenden Tür EI2 30-C auszuführen.",
    "11. In der Halle sind zusätzlich vier Pulverlöscher zu 12 kg und im Bereich des Ofens zwei Kohlendioxidlöscher zu 5 kg bereitzuhalten und alle zwei Jahre zu überprüfen.",
    "12. Die Halle ist mit einer automatischen Brandmeldeanlage im Schutzumfang Vollschutz auszustatten, die an die Landeswarnzentrale angeschlossen wird. Bis zu deren Fertigstellung, längstens bis 31.03.2024, ist nach Betriebsschluss ein Kontrollgang durch eine unterwiesene Person durchzuführen und aufzuzeichnen.",
    "13. Feuergefährliche Arbeiten in der Halle bedürfen eines schriftlichen Freigabescheins des Brandschutzwartes.",
    "",
    "!! C. Schallschutz",
    "14. Die Hallentore an der Westseite (zum Wohngebiet Bahnweg) sind ab 19 Uhr geschlossen zu halten, ausgenommen für einzelne Ein- und Ausfahrten.",
    "15. Der Abluftventilator der Strahlkabine ist mit einem Schalldämpfer auszustatten, sodass am nächstgelegenen Wohnhaus Bahnweg 4 ein Beurteilungspegel von 45 dB bei Tag und 40 dB am Abend nicht überschritten wird. Der Nachweis ist binnen drei Monaten nach Inbetriebnahme durch eine Messung zu erbringen.",
    "16. Lade- und Staplerverkehr im Freien ist nach 20 Uhr nicht zulässig.",
    "",
    "!! D. Abfälle und Gewässerschutz",
    "17. Altpulver, Filterstäube und verbrauchtes Strahlmittel sind getrennt in geschlossenen, beschrifteten Behältern zu sammeln und einem befugten Sammler zu übergeben. Die Begleitscheine sind sieben Jahre aufzubewahren.",
    "18. Das Abfallwirtschaftskonzept des Betriebes ist binnen sechs Monaten um den Standort Bahnhofstraße zu ergänzen und der Behörde vorzulegen.",
    "19. Im Freien dürfen weder Pulver noch Strahlmittel oder Chemikalien gelagert oder umgefüllt werden. Die Einlaufschächte der Ladefläche sind mit Schlammfängen auszustatten.",
    "",
    "!! E. Arbeitnehmerschutz",
    "20. Die Arbeitsplätze an der Pulverbeschichtungskabine sind in die Arbeitsplatzevaluierung aufzunehmen. Den Beschäftigten sind partikelfiltrierende Halbmasken der Klasse FFP2, ableitfähiges Schuhwerk und antistatische Arbeitskleidung beizustellen.",
    "21. Für die Beschäftigten in der Strahlkabine sind Untersuchungen der Lärmeinwirkung nach der Verordnung über die Gesundheitsüberwachung zu veranlassen.",
    "22. In der Nähe der Pulverbeschichtungskabine ist eine Augendusche mit Trinkwasseranschluss zu errichten.",
    "23. Die Beschäftigten sind vor Aufnahme der Tätigkeit und danach jährlich nachweislich über die Gefahren durch brennbare Stäube, das Verhalten im Brandfall und die Bedienung der Anlagen zu unterweisen.",
    "",
    "!! F. Luftreinhaltung",
    "24. Der Reststaubgehalt in der Fortluft der Strahlkabine darf 5 mg/m³ nicht überschreiten. In der rückgeführten Luft der Pulverbeschichtungskabine darf er 1 mg/m³ nicht überschreiten; der Nachfilter ist mit einer Differenzdrucküberwachung mit Alarm auszustatten.",
    "25. In der Fortluft des Einbrennofens dürfen folgende Werte, bezogen auf trockenes Abgas im Normzustand, nicht überschritten werden: organische Stoffe, angegeben als Gesamtkohlenstoff, 50 mg/m³; Stickstoffoxide, angegeben als Stickstoffdioxid, 200 mg/m³; Kohlenmonoxid 100 mg/m³.",
    "26. Die Einhaltung der Werte nach den Auflagen 24 und 25 ist erstmals binnen sechs Monaten nach Inbetriebnahme und danach wiederkehrend alle drei Jahre durch Emissionsmessungen einer akkreditierten Prüfstelle nachzuweisen. Die Messungen sind bei höchster betriebsüblicher Auslastung durchzuführen; die Messöffnungen in den Fortluftleitungen sind nach den Angaben der Prüfstelle herzustellen. Die Messberichte sind der Behörde jeweils binnen acht Wochen unaufgefordert vorzulegen.",
    "27. Es dürfen nur Pulverlacke verarbeitet werden, die frei von Triglycidylisocyanurat sind und laut Sicherheitsdatenblatt beim Einbrennen nicht mehr als 1 % flüchtige Spaltprodukte abgeben. Die Sicherheitsdatenblätter sind am Standort aufzulegen.",
    "",
    "## Spruch III: Kosten",
    "Die Achleitner Metallbau GmbH hat binnen zwei Wochen ab Rechtskraft folgende Beträge zu entrichten: Verwaltungsabgabe nach Tarifpost 1 der Landes-Verwaltungsabgabenverordnung 218,00 EUR; Kommissionsgebühren für die Verhandlung am 14.09.2023 (vier Amtsorgane, fünf halbe Stunden) 276,00 EUR; Barauslagen für den nichtamtlichen schalltechnischen Sachverständigen 1.140,00 EUR; feste Gebühren nach dem Gebührengesetz 143,00 EUR; zusammen 1.777,00 EUR.",
    "",
    "## Begründung",
    "Mit Eingabe vom 26.06.2023 hat die Achleitner Metallbau GmbH um Genehmigung der Änderung angesucht und Projektunterlagen in vierfacher Ausfertigung vorgelegt, die am 21.07.2023 um ein schalltechnisches Projekt ergänzt wurden. Die Grundeigentümerin hat dem Ansuchen zugestimmt.",
    "Die Behörde hat am 14.09.2023 an Ort und Stelle eine mündliche Verhandlung durchgeführt, zu der die Nachbarn durch Anschlag an der Amtstafel der Gemeinde, durch Anschlag auf dem Betriebsgrundstück und durch persönliche Verständigung der Eigentümer der angrenzenden Grundstücke geladen wurden. Die Nachbarn Johanna und Erich Tscherne, Bahnweg 4, haben Einwendungen wegen Lärms in den Abendstunden und wegen Geruchs erhoben.",
    "Der gewerbetechnische Amtssachverständige hat ausgeführt, dass die Anlagen dem Stand der Technik entsprechen und bei Einhaltung der Auflagen A und B Gefährdungen nicht zu erwarten sind. Der schalltechnische Sachverständige hat errechnet, dass bei geschlossenen Westtoren und mit dem vorgeschriebenen Schalldämpfer die Planungsrichtwerte für Wohngebiet eingehalten werden. Der Amtssachverständige für Luftreinhaltung hat festgestellt, dass bei Einhaltung der Werte der Auflage 25 und der vorgesehenen Mündungshöhe an den nächsten Wohnhäusern weder Geruchswahrnehmungen in erheblichem Ausmaß noch Überschreitungen der Immissionsgrenzwerte zu erwarten sind. Das Arbeitsinspektorat hat der Genehmigung unter Vorschreibung der Auflagen E zugestimmt.",
    "Den Einwendungen der Nachbarn wurde durch die Auflagen 14 bis 16 und 24 bis 27 Rechnung getragen. Soweit sie darüber hinausgehen, waren sie abzuweisen, weil nach dem Ergebnis des Ermittlungsverfahrens eine Gefährdung der Gesundheit ausgeschlossen ist und Belästigungen auf ein zumutbares Maß beschränkt werden.",
    "Die Kostenentscheidung stützt sich auf die im Spruch genannten Bestimmungen.",
    "",
    "## Rechtsmittelbelehrung",
    "Gegen diesen Bescheid kann binnen vier Wochen nach Zustellung Beschwerde an das Landesverwaltungsgericht Steiermark erhoben werden. Die Beschwerde ist schriftlich bei der Bezirkshauptmannschaft Murfeld einzubringen und hat den Bescheid zu bezeichnen, die Gründe und das Begehren zu enthalten. Die Eingabegebühr beträgt 30,00 EUR.",
    "",
    "## Hinweise",
    "Die Genehmigung erlischt, wenn der Betrieb der geänderten Anlage nicht binnen fünf Jahren nach Rechtskraft aufgenommen wird. Die baurechtliche Bewilligung für die Dachdurchdringungen ist bei der Gemeinde eigens zu erwirken.",
    "",
    "Ergeht an: Achleitner Metallbau GmbH; Bahnhofsareal Sankt Veit Liegenschafts GmbH als Grundeigentümerin; Arbeitsinspektorat Steiermark; Gemeinde Sankt Veit am Forst; Johanna und Erich Tscherne, Bahnweg 4.",
    "",
    "Für den Bezirkshauptmann:", "Mag. Christine Url-Deutschmann", "(elektronisch gefertigt)",
]), stempel="EINGELANGT|05. Okt. 2023|Achleitner Metallbau", pt=12)

dok(B + "IMG_4417.jpg", "foto", "\n".join([
    ">> Bezirkshauptmannschaft Murfeld", ">> Anlagenreferat", ">> GZ: BHMF-GEW-2023/1184-3", ">> Murfeld, am 24.08.2023", "",
    "# Kundmachung", "",
    "Die Achleitner Metallbau GmbH hat um die gewerbebehördliche Genehmigung für die Änderung ihrer Betriebsanlage in Sankt Veit am Forst, Bahnhofstraße 31, durch Errichtung einer Strahl- und Pulverbeschichtungsanlage mit Einbrennofen angesucht.", "",
    "Darüber wird die mündliche Verhandlung mit Ortsaugenschein anberaumt für",
    "!! Donnerstag, 14. September 2023, 10:00 Uhr",
    "Treffpunkt: Bahnhofstraße 31, vor dem Tor Süd.", "",
    "Nachbarn verlieren ihre Stellung als Partei, soweit sie nicht spätestens am Tag vor der Verhandlung bei der Behörde oder während der Verhandlung Einwendungen erheben. Die Projektunterlagen liegen bis dahin während der Amtsstunden im Gemeindeamt Sankt Veit am Forst und bei der Bezirkshauptmannschaft, Zimmer 2.14, zur Einsicht auf.", "",
    "Angeschlagen am 25.08.2023, abzunehmen am 15.09.2023.", "",
    "Für den Bezirkshauptmann: Mag. Url-Deutschmann",
]), nn=True)

dok(B + "Auflagen_Fristen_Bahnhofstrasse.xlsx", "xlsx", blaetter=[("Auflagen", [
    ["Auflagenverfolgung Betriebsanlage Bahnhofstraße (Bescheid der BH vom 02.10.2023)", None, None, None, None, None],
    ["Geführt von S. Zmugg. Erledigt heißt: Nachweis liegt im Anlagenbuch."],
    [],
    ["Auflage", "Stichwort", "verantwortlich", "Frist oder Rhythmus", "Stand", "Nachweis"],
    [1, "Fertigstellungsanzeige", "TW", "bei Fertigstellung", "erledigt 19.01.2024", "Schreiben an BH"],
    [2, "Elektroprüfung, Ex-Bereiche", "DP", "jährlich im Jänner", "erledigt 01/2025", "Befund Elektro Moitzi"],
    [5, "Hängebahn Abnahme und Prüfung", "EH", "jährlich mit den Kranen", "erledigt 11/2024", "Prüfbuch"],
    [7, "Explosionsschutzdokument", "SZ", "laufend aktuell", "Fassung 2 vom 03/2024", "QM-Ablage"],
    [8, "Erdung Gehänge messen", "Schichtführer", "wöchentlich", "läuft", "Liste an der Kabine"],
    [12, "Brandmeldeanlage", "TW", "31.03.2024", "erledigt 12.03.2024, Abnahme durch Prüfstelle", "Abnahmebefund"],
    [15, "Schallmessung Bahnweg 4", "SZ", "3 Monate nach Inbetriebnahme", "erledigt 04/2024, 43 dB Tag", "Messbericht"],
    [18, "Abfallwirtschaftskonzept ergänzen", "SZ", "6 Monate", "erledigt 02/2024", "an BH gesendet"],
    [22, "Augendusche", "EH", "vor Inbetriebnahme", "erledigt", "Foto"],
    [23, "Unterweisung brennbare Stäube", "SZ", "jährlich im Februar", "erledigt 02/2025", "Unterschriftenliste"],
    [26, "Emissionsmessung", "SZ", "Erstmessung erledigt 06/2024", "Folgetermin im Kalender QM vorgemerkt", "Messbericht an BH 07/2024"],
])], autor="S. Zmugg")

dok(B + "Baubewilligung_Zubau_Halle2.pdf", "scan", "\n".join([
    ">> Gemeinde Sankt Veit am Forst", ">> Baubehörde erster Instanz", ">> Hauptplatz 1, 8472 Sankt Veit am Forst", "",
    "Achleitner Metallbau GmbH", "Industriestraße 8", "8472 Sankt Veit am Forst", "",
    ">> Zahl: BAU-131/9-2022", ">> Sankt Veit am Forst, am 07.07.2022", "",
    "# Bescheid", "",
    "## Spruch",
    "Der Achleitner Metallbau GmbH wird gemäß §§ 19 und 29 des Steiermärkischen Baugesetzes die Baubewilligung für den Zubau einer Fertigungshalle (Halle 2) an die bestehende Halle 1 auf dem Grundstück Nr. 377/1, KG Sankt Veit, Industriestraße 8, nach Maßgabe der Einreichpläne des Planverfassers Baumeister Ing. Franz Loibner vom 14.03.2022 erteilt.",
    "Ausmaß: 36,0 × 24,0 m, Traufenhöhe 8,20 m, Stahlskelett mit Sandwichpaneelen, Flachdach mit 12 Lichtkuppeln, vorbereitet für eine Photovoltaikanlage.", "",
    "## Auflagen",
    "1. Die Bauführung ist der Baubehörde vor Beginn anzuzeigen; der Bauführer hat die Anzeige mitzufertigen.",
    "2. Der Grenzabstand zum Grundstück Nr. 377/4 von mindestens 5,00 m ist einzuhalten und nach Herstellung der Fundamente durch einen Vermesser zu bestätigen.",
    "3. Die Niederschlagswässer der Dachfläche (864 m²) sind über ein Retentionsbecken mit mindestens 22 m³ auf eigenem Grund zur Versickerung zu bringen. Eine Einleitung in den Regenwasserkanal der Industriestraße ist nicht gestattet.",
    "4. Auf dem Bauplatz sind für den Zubau acht weitere Kfz-Stellplätze herzustellen, davon einer barrierefrei, sowie ein überdachter Abstellplatz für zehn Fahrräder. Die Stellplätze sind in einem Lageplan nachzuweisen.",
    "5. Die Feuerwehrumfahrt an der Nord- und Ostseite ist in einer Breite von 3,50 m mit einer Tragfähigkeit für 16 t herzustellen und zu kennzeichnen.",
    "6. Die Fassade zur Industriestraße ist in einem gedeckten Grauton auszuführen; ein Farbmuster ist dem Bauamt vorzulegen.",
    "7. Entlang der östlichen Grundgrenze ist eine Bepflanzung mit heimischen Sträuchern auf einer Länge von 30 m anzulegen.",
    "8. Nach Vollendung ist um die Benützungsbewilligung anzusuchen. Dem Ansuchen sind die Bescheinigung des Bauführers, das Abnahmeprotokoll der Elektroanlage und der Rauchfangkehrerbefund anzuschließen.", "",
    "## Kosten",
    "Bauabgabe 6.912,00 EUR, Verwaltungsabgabe 327,00 EUR, Kommissionsgebühren 96,00 EUR.", "",
    "## Rechtsmittelbelehrung",
    "Gegen diesen Bescheid kann binnen zwei Wochen ab Zustellung Berufung an den Gemeinderat erhoben werden.", "",
    "Der Bürgermeister als Baubehörde: Ing. Reinhold Kogler",
]), stempel="EINGELANGT|11. Juli 2022|Achleitner Metallbau")

AI = absender("Arbeitsinspektorat Steiermark", "Aufsichtsbezirk Süd", "Liebenauer Gürtel 20, 8041 Graz", "Tel. 0316 555 482-0")
dok(B + "Arbeitsinspektorat_Aufforderung_2024-03.pdf", "scan", brief(
    AI, EMPF + ["z. H. der Geschäftsführung"], "Graz, 18.03.2024", "Aufforderung gemäß § 9 Abs. 1 Arbeitsinspektionsgesetz · GZ 0331-117/4-AI12/24", [
        "Sehr geehrte Damen und Herren,",
        "bei der Besichtigung Ihrer Arbeitsstätte Industriestraße 8 am 12.03.2024 durch Arbeitsinspektor Dipl.-Ing. Harald Pucher, in Anwesenheit von Ing. Thomas Wurzinger und der Sicherheitsvertrauensperson Sandra Zmugg, wurden folgende Übertretungen von Arbeitnehmerschutzvorschriften festgestellt:",
        "1. Galerie über dem Blechlager in Halle 1: Die Übergabestelle für Paletten ist auf einer Breite von 2,40 m nicht gegen Absturz gesichert (Absturzhöhe 3,10 m). Es ist eine Schleuse oder ein selbstschließendes Schutzgitter anzubringen (§ 11 Arbeitsstättenverordnung).",
        "2. Brückenkran 5 t in Halle 1: Im Prüfbuch fehlt der Vermerk über die Behebung des bei der wiederkehrenden Prüfung im November 2023 festgestellten Mangels am Hubendschalter (§ 8 Arbeitsmittelverordnung).",
        "3. Schweißplätze 3 und 4: Die Absaugarme erfassen den Schweißrauch nicht wirksam, ein Arm ist am Gelenk gebrochen. Die Absaugung ist instand zu setzen und die Wirksamkeit durch eine Messung nachzuweisen (§ 16 Grenzwerteverordnung).",
        "4. Lager für Druckgasflaschen im Freien: Volle und leere Flaschen sind nicht getrennt, drei Flaschen waren nicht gegen Umfallen gesichert.",
        "5. Für den Lehrling an der Abkantpresse liegt keine Unterweisung nach der Verordnung über Beschäftigungsverbote und -beschränkungen für Jugendliche auf.",
        "6. Im Sanitätskasten der Schlosserei fehlen Verbandmaterial und die Liste der Ersthelfer.",
        "Sie werden aufgefordert, den rechtmäßigen Zustand bis 30.04.2024 herzustellen und dem Arbeitsinspektorat darüber schriftlich zu berichten. Sollte dieser Aufforderung nicht entsprochen werden, müsste Anzeige an die Bezirksverwaltungsbehörde erstattet werden.",
    ], "Mit freundlichen Grüßen\n\nDipl.-Ing. Harald Pucher\nArbeitsinspektor"), guete="schlecht", stempel="EINGELANGT|21. März 2024|Achleitner Metallbau")

dok(B + "Arbeitsinspektorat_Bericht_Maengelbehebung.docx", "docx", brief(
    AM, ["Arbeitsinspektorat Steiermark", "Aufsichtsbezirk Süd", "z. H. Herrn Dipl.-Ing. Harald Pucher", "Liebenauer Gürtel 20", "8041 Graz"],
    "Sankt Veit am Forst, 24.04.2024", "Ihre Aufforderung vom 18.03.2024, GZ 0331-117/4-AI12/24 · Bericht über die Herstellung des rechtmäßigen Zustandes", [
        "Sehr geehrter Herr Dipl.-Ing. Pucher,",
        "zu den sechs Punkten Ihrer Aufforderung berichten wir wie folgt:",
        "Zu 1 (Galerie über dem Blechlager): Am 08.04.2024 haben wir eine Palettenschleuse mit Kippgitter aus eigener Fertigung eingebaut. Die Übergabestelle ist damit in jeder Stellung gegen Absturz gesichert. Zwei Fotos liegen bei.",
        "Zu 2 (Brückenkran 5 t): Der Hubendschalter wurde bereits am 04.12.2023 von der Krantechnik Steirerland GmbH getauscht; nur die Eintragung fehlte. Der Prüfer hat den Vermerk am 26.03.2024 im Prüfbuch nachgetragen (Kopie der Seite anbei).",
        "Zu 3 (Schweißplätze 3 und 4): Beide Absaugarme wurden durch neue Arme mit 3 m Reichweite ersetzt, die Filtereinheit hat neue Patronen erhalten. Die Messung der Schweißrauchkonzentration durch die Unfallversicherungsanstalt ist für den 14.05.2024 vereinbart; den Messbericht reichen wir nach.",
        "Zu 4 (Druckgasflaschen): Das Flaschenlager hat eine Trennwand aus Gitterelementen und zwei beschriftete Abteile (voll, leer) bekommen. Jede Stellreihe hat eine Kette. Die Staplerfahrer wurden am 02.04.2024 unterwiesen.",
        "Zu 5 (Lehrling): Lukas Ferstl wurde am 20.03.2024 durch den Werkstattleiter Elvir Hodžić an der Abkantpresse unterwiesen; die Unterweisung ist dokumentiert und vom gesetzlichen Vertreter gegengezeichnet. Bis zur Vollendung des 18. Lebensjahres am 09.08.2024 arbeitet er an der Maschine nur unter Aufsicht.",
        "Zu 6 (Sanitätskasten): Alle fünf Sanitätskästen wurden am 19.03.2024 aufgefüllt, die Liste der neun Ersthelfer hängt an jedem Kasten. Frau Zmugg prüft die Kästen ab sofort vierteljährlich.",
        "Wir ersuchen um Kenntnisnahme und stehen für eine Nachschau gerne zur Verfügung.",
    ], "Mit freundlichen Grüßen\n\nIng. Thomas Wurzinger, technischer Leiter\nSandra Zmugg, Sicherheitsvertrauensperson\n\nBeilagen: 2 Fotos, Kopie Prüfbuch, Unterweisungsnachweis"),
    autor="S. Zmugg", fusszeile=AM["fuss"])

dok(B + "Foerderungsvertrag_Investition_2022.pdf", "pdf", paragrafen(
    "Förderungsvertrag Nr. WF-2022-10-0734",
    ["zwischen", "Steirische Wirtschaftsimpuls GmbH, Förderstelle des Landes, Burgring 18, 8010 Graz (im Folgenden: Förderstelle)",
     "und", f"{AM_PARTEI} (im Folgenden: Förderungsnehmerin)",
     "Programm: Wachstumsschritt Produktion, Aktionslinie Digitalisierung der Fertigung"],
    [("Gegenstand der Förderung", [
        "Gefördert wird das Vorhaben „Automatisierter Blechzuschnitt“: Anschaffung einer Faserlaser-Schneidanlage 6 kW mit Wechseltisch, Absaugung und Programmierplatz samt Anbindung an die Arbeitsvorbereitung, am Standort Industriestraße 8, 8472 Sankt Veit am Forst.",
        "Die anerkannten Projektkosten betragen 450.000,00 EUR netto. Nicht anerkannt wurden Fundament- und Elektroarbeiten in Eigenleistung sowie die Finanzierungskosten.",
    ]),
     ("Höhe und Art", [
        "Die Förderung wird als nicht rückzahlbarer Beitrag in Höhe von 10 % der anerkannten Projektkosten gewährt, höchstens 45.000,00 EUR. Sie ist eine De-minimis-Beihilfe im Sinn der Verordnung (EU) Nr. 1407/2013.",
        "Die Finanzierung über Leasing ist zulässig, sofern der Leasingvertrag eine Laufzeit von mindestens 60 Monaten aufweist und die Leasinggeberin der Förderstelle schriftlich bestätigt, die Anlage während der Bindungsdauer am Standort zu belassen.",
    ]),
     ("Durchführung und Abrechnung", [
        "Das Vorhaben ist zwischen 01.07.2022 und 31.03.2023 durchzuführen. Die Abrechnung samt Rechnungen, Zahlungsnachweisen, Leasingvertrag, Übernahmeprotokoll und einem Sachbericht ist bis spätestens 30.06.2023 über das Förderportal einzureichen.",
        "Die Auszahlung erfolgt in einem Betrag nach Prüfung der Abrechnung auf das Konto IBAN AT22 9999 7000 0815 4400.",
    ]),
     ("Auflagen", [
        "Die geförderte Anlage ist für die Dauer von 60 Monaten ab der Auszahlung am Standort zu belassen und betrieblich zu nutzen. Innerhalb dieser Bindungsdauer darf sie weder veräußert noch vermietet oder stillgelegt werden; die Übersiedlung an einen anderen Standort in der Steiermark bedarf der Zustimmung der Förderstelle.",
        "Die Förderungsnehmerin schafft im Zusammenhang mit dem Vorhaben mindestens zwei Vollzeitarbeitsplätze und hält den Beschäftigtenstand von 44 Vollzeitäquivalenten (Stichtag 30.06.2022) während der Bindungsdauer im Jahresdurchschnitt.",
        "An der Anlage ist die vom Land bereitgestellte Hinweistafel anzubringen. Den Organen der Förderstelle, des Landesrechnungshofes und der Europäischen Kommission ist Einsicht in alle Unterlagen zu gewähren; diese sind zehn Jahre aufzubewahren.",
    ]),
     ("Rückforderung", [
        "Die Förderung ist samt Zinsen von 4 % über dem Basiszinssatz zu erstatten, wenn die Förderstelle über wesentliche Umstände unrichtig unterrichtet wurde, Auflagen nicht eingehalten werden oder über das Vermögen der Förderungsnehmerin vor Ablauf der Bindungsdauer ein Insolvenzverfahren eröffnet wird. Bei einem Verstoß gegen die Bindungsdauer wird der Betrag zeitanteilig gekürzt.",
    ]),
     ("Schlussbestimmungen", ["Gerichtsstand ist Graz. Änderungen bedürfen der Schriftform."])],
    unterschriften("Graz, am 10.10.2022", "Steirische Wirtschaftsimpuls GmbH", "Achleitner Metallbau GmbH")),
    titel="Förderungsvertrag")

dok(B + "scan_0093.pdf", "scan", "\n".join([
    ">> Amt der Steiermärkischen Landesregierung", ">> Abteilung 16 Verkehr und Landeshochbau", ">> Referat Sondertransporte", ">> Stempfergasse 7, 8010 Graz", "",
    "Achleitner Metallbau GmbH", "Industriestraße 8", "8472 Sankt Veit am Forst", "",
    ">> GZ: ABT16-ST-88214/2023-2", ">> Graz, am 05.06.2023", "",
    "# Bescheid: Ausnahmebewilligung für einen Sondertransport", "",
    "Gemäß § 39 und § 101 Abs. 5 des Kraftfahrgesetzes 1967 wird der Achleitner Metallbau GmbH die Bewilligung erteilt, mit dem Sattelkraftfahrzeug des Transportunternehmens Schwertransporte Leitgeb GmbH (Zugmaschine MF-905 SL, Nachläufer MF-41 SLN) unteilbare Ladung mit folgenden Abmessungen zu befördern:", "",
    "| Merkmal | Wert |",
    "| Ladung | 2 Hauptträger eines Fußgängerstegs, verschweißt, je 9,8 t |",
    "| Gesamtlänge des Transports | 27,50 m |",
    "| Breite | 4,20 m |",
    "| Höhe | 4,15 m |",
    "| Gesamtgewicht | 38,6 t |",
    "| Zeitraum | 19.06.2023 bis 30.06.2023, zwei Fahrten |", "",
    "Fahrtstrecke: Sankt Veit am Forst, Industriestraße – L 611 – Kreisverkehr Murfeld Süd – B 73 – Abzweigung Forstbachweg – Baustelle Forstbachsteg. Länge 6,4 km.", "",
    "## Auflagen",
    "1. Der Transport ist von einem Begleitfahrzeug der Stufe 3 mit Wechselverkehrszeichen anzuführen; im Kreisverkehr Murfeld Süd ist zusätzlich eine Absicherung nach hinten durch ein zweites Begleitfahrzeug erforderlich.",
    "2. Die Fahrten dürfen nur zwischen 20 Uhr und 5 Uhr durchgeführt werden, nicht in den Nächten auf Samstag, Sonntag und Feiertage.",
    "3. Im Kreisverkehr Murfeld Süd sind zwei Verkehrszeichen und ein Leitpflock vorübergehend zu entfernen und unmittelbar nach der Durchfahrt wieder aufzustellen. Die Straßenmeisterei Murfeld ist drei Werktage vorher zu verständigen (Tel. 03452 555 760).",
    "4. Die Brücke über den Mühlgang (B 73, km 14,2) ist allein, in Fahrbahnmitte und mit höchstens 10 km/h zu befahren.",
    "5. Bei Sichtweiten unter 150 m, Schneefahrbahn oder Sturm ist die Fahrt zu unterlassen.",
    "6. Dieser Bescheid ist im Original mitzuführen.", "",
    "Kosten: Verwaltungsabgabe 87,20 EUR, Gebühren 47,30 EUR.", "",
    "Für die Landesregierung: Ing. Peter Kollmann",
]), nn=True, stempel="EINGELANGT|07. Juni 2023|Achleitner Metallbau")

dok(B + "Gewerbeberechtigung_Auszug.pdf", "pdf", "\n".join([
    "# Auszug aus dem Gewerbeinformationssystem Austria", "", ">> Abfragedatum: 09.01.2024", "",
    "| Feld | Inhalt |",
    "| GISA-Zahl | 31907455 |",
    "| Gewerbeinhaberin | Achleitner Metallbau GmbH, FN 912345 k |",
    "| Gewerbewortlaut | Metalltechnik für Metall- und Maschinenbau (Handwerk) |",
    "| Standort | Industriestraße 8, 8472 Sankt Veit am Forst |",
    "| Weitere Betriebsstätte | Bahnhofstraße 31, 8472 Sankt Veit am Forst (angezeigt am 02.05.2019) |",
    "| Entstehung der Gewerbeberechtigung | 02.11.1987 |",
    "| Gewerberechtlicher Geschäftsführer | Ing. Thomas Wurzinger, bestellt mit Wirkung vom 01.03.2016 |",
    "| Zuständige Behörde | Bezirkshauptmannschaft Murfeld |",
    "| Status | aufrecht |", "",
    "Weitere Gewerbeberechtigungen derselben Inhaberin: Handelsgewerbe (freies Gewerbe), GISA-Zahl 31907462; Oberflächentechnik, eingeschränkt auf Pulverbeschichten (Handwerk), GISA-Zahl 34118209, entstanden am 15.01.2024 (vorgemerkt).", "",
    "Dieser Auszug wurde elektronisch erstellt und ist ohne Unterschrift gültig.",
]), titel="GISA-Auszug")

dok(B + "IMG_4502.jpg", "foto", "\n".join([
    ">> Gemeinde Sankt Veit am Forst", ">> Feuerpolizei", "",
    "# Niederschrift über die Feuerbeschau", "",
    "Objekt: Achleitner Metallbau GmbH, Industriestraße 8. Datum: 23.10.2024, 8:30 bis 10:15 Uhr.",
    "Kommission: Bgm. Ing. Kogler, HBI Manfred Greistorfer (Feuerwehr), Rauchfangkehrermeister Schantl. Für den Betrieb: E. Hodžić, S. Zmugg.", "",
    "| Nr. | Feststellung | Frist |",
    "| 1 | Notausgang Halle 1 Nord durch Gitterboxen verstellt | sofort |",
    "| 2 | Zwei Feuerlöscher in Halle 2 ohne gültige Prüfplakette | 4 Wochen |",
    "| 3 | Brandschutztür zum Lacklager mit Keil offen gehalten | sofort |",
    "| 4 | Fluchtwegplan Verwaltung zeigt alten Grundriss | 3 Monate |",
    "| 5 | Blitzschutz Halle 2: Befund fehlt | 3 Monate |", "",
    "Nächste Feuerbeschau in vier Jahren. Die Behebung ist dem Gemeindeamt schriftlich zu melden.",
]), nn=True)

# ===========================================================================
# Recht
# ===========================================================================
KANZLEI = absender("Mayrhuber Kienzl Rechtsanwälte OG", "Dr. Stefan Mayrhuber · Dr. Barbara Kienzl", "Herrengasse 9, 8010 Graz",
                   "Tel. 0316 555 771 · kanzlei@mayrhuber-kienzl.example · R-Code S 908841",
                   fuss="Mayrhuber Kienzl Rechtsanwälte OG · FN 906632 p · Anderkonto IBAN AT35 9999 8000 0021 7706")
Z = R + "Zirbenhof/"
ZIRBENHOF = ["Zirbenhof Betriebs GmbH", "z. H. Herrn Leopold Sudi", "Almweg 3", "8463 Hochrain"]

dok(Z + "Mahnschreiben_Kanzlei_2024-01-19.pdf", "pdf", brief(
    KANZLEI, ZIRBENHOF + ["", "Einschreiben, vorab per E-Mail"], "Graz, 19.01.2024",
    "Achleitner Metallbau GmbH / Zirbenhof Betriebs GmbH · Schlussrechnung Terrassenüberdachung · unser Zeichen 24/017-BK", [
        "Sehr geehrter Herr Sudi,",
        "die Achleitner Metallbau GmbH hat uns mit ihrer Vertretung beauftragt. Unsere Mandantin hat für Ihr Unternehmen auf Grund des Werkvertrages vom 22.06.2023 die Terrassenüberdachung beim Hotel Zirbenhof hergestellt. Das Werk wurde am 05.10.2023 abgenommen und wird seither von Ihnen benützt.",
        "Die Schlussrechnung Nr. AR-2023-0412 vom 02.11.2023 über 23.328,00 EUR brutto (30 % des Werklohns) war am 16.11.2023 fällig. Trotz zweier Mahnungen vom 24.11.2023 und vom 12.12.2023 haben Sie nicht bezahlt. Mit Ihrem Mail vom 15.12.2023 berufen Sie sich auf Feuchtigkeit am Wandanschluss und auf Farbunterschiede an zwei Stützen.",
        "Dazu halten wir fest: Die im Abnahmeprotokoll vermerkten Punkte hat unsere Mandantin bis 20.10.2023 erledigt. Ein Wassereintritt durch die Überdachung selbst liegt nach der Überprüfung vom November nicht vor; die Feuchtigkeitsspuren stammen aus der Fassade oberhalb des Anschlusses. Selbst wenn ein Mangel bestünde, wären Sie nur berechtigt, einen angemessenen Teil des Werklohns zurückzuhalten, nicht aber fast ein Drittel.",
        "Wir fordern Sie auf, den Betrag von 23.328,00 EUR samt 9,2 Prozentpunkten Zinsen über dem Basiszinssatz seit 17.11.2023 sowie die Kosten unseres Einschreitens von 473,81 EUR bis längstens 02.02.2024 auf unser Anderkonto zu überweisen. Sollte die Zahlung nicht fristgerecht einlangen, haben wir Auftrag, ohne weitere Ankündigung Klage einzubringen.",
        "Unsere Mandantin ist unabhängig davon bereit, den Wandanschluss gemeinsam mit Ihrem Fassadenbauer zu besichtigen.",
    ], "Mit freundlichen Grüßen\n\nDr. Barbara Kienzl"), fusszeile=KANZLEI["fuss"], titel="Mahnschreiben")

dok(Z + "Klage_LG_Graz_Werklohn.pdf", "pdf", "\n".join([
    "An das", "Landesgericht für Zivilrechtssachen Graz", "Marburger Kai 49, 8010 Graz", "",
    ">> eingebracht im elektronischen Rechtsverkehr am 19.02.2024", ">> Geschäftszahl: 17 Cg 48/24m", "",
    "| | |",
    "| Klagende Partei | Achleitner Metallbau GmbH, FN 912345 k, Industriestraße 8, 8472 Sankt Veit am Forst |",
    "| vertreten durch | Mayrhuber Kienzl Rechtsanwälte OG, Herrengasse 9, 8010 Graz (R-Code S 908841), Vollmacht erteilt |",
    "| Beklagte Partei | Zirbenhof Betriebs GmbH, FN 907419 w, Almweg 3, 8463 Hochrain |",
    "| wegen | 23.328,00 EUR samt Anhang (Werklohn) |", "",
    "# KLAGE", "",
    "einfach, mit Beilagen ./A bis ./K, Halbschrift für die beklagte Partei",
    "Pauschalgebühr nach Tarifpost 1 GGG in Höhe von 792,00 EUR wird eingezogen.",
    "", "===",
    "## 1. Zuständigkeit",
    "Die Parteien haben in § 6 des Werkvertrages die Zuständigkeit des sachlich zuständigen Gerichtes in Murfeld vereinbart. Da der Streitwert 15.000,00 EUR übersteigt und in Murfeld kein Gerichtshof erster Instanz besteht, ist das Landesgericht für Zivilrechtssachen Graz sachlich und örtlich zuständig, in dessen Sprengel Murfeld liegt. Beide Parteien sind Unternehmer; es liegt ein beiderseitiges Unternehmergeschäft vor.",
    "",
    "## 2. Der Werkvertrag",
    "Die klagende Partei betreibt ein Unternehmen für Stahl- und Metallbau. Die beklagte Partei führt in Hochrain das Hotel Zirbenhof mit Restaurant.",
    "Mit Werkvertrag vom 22.06.2023 (Beilage ./A) hat die beklagte Partei die klagende Partei mit Planung, Fertigung und Montage einer Terrassenüberdachung in Stahl-Glas-Bauweise über der Südterrasse des Restaurants beauftragt: Grundfläche 14,40 × 5,20 m, sechs Stützen, Sparren aus Hohlprofilen, Eindeckung mit Verbund-Sicherheitsglas, Rinne, Fallrohre und Anschluss an die Bestandsfassade. Vereinbart wurde ein Pauschalwerklohn von 64.800,00 EUR netto, das sind 77.760,00 EUR brutto, zahlbar zu 30 % bei Auftragserteilung, zu 40 % bei Montagebeginn und zu 30 % nach Abnahme.",
    "Die Fundamente und die Elektroinstallation hatte die beklagte Partei beizustellen. Die Fassade oberhalb des Anschlusses, ein Wärmedämmverbundsystem aus dem Jahr 2011, war nicht Gegenstand des Auftrages.",
    "",
    "## 3. Ausführung und Abnahme",
    "Die klagende Partei hat die Statik und die Werkstattpläne erstellt (Beilage ./B), die von der beklagten Partei am 14.07.2023 freigegeben wurden. Die Montage begann am 18.09.2023 und wurde am 28.09.2023, einen Tag vor dem vereinbarten Termin, abgeschlossen.",
    "Am 05.10.2023 fand die gemeinsame Abnahme statt. Für die beklagte Partei nahmen der Geschäftsführer Leopold Sudi und der Haustechniker teil, für die klagende Partei der Projektleiter Markus Prettenthaler und der Obermonteur Anton Gschier. Im Abnahmeprotokoll (Beilage ./C) wurden drei Punkte festgehalten: fehlende Abdeckkappen an vier Schraubenköpfen, ein Kratzer in der Beschichtung der Stütze 3, Silikonreste auf zwei Glasscheiben. Das Protokoll enthält den Satz „Die Leistung wird übernommen“ und ist von beiden Seiten unterschrieben.",
    "Die klagende Partei hat alle drei Punkte am 19. und 20.10.2023 erledigt. Der Haustechniker der beklagten Partei hat die Erledigung auf dem Regiezettel bestätigt (Beilage ./D). Die Terrasse ist seit 07.10.2023 in Betrieb.",
    "",
    "## 4. Rechnungen und Zahlungen",
    "Die erste Teilrechnung vom 26.06.2023 über 23.328,00 EUR und die zweite Teilrechnung vom 18.09.2023 über 31.104,00 EUR hat die beklagte Partei bezahlt. Mit Schlussrechnung Nr. AR-2023-0412 vom 02.11.2023 (Beilage ./E) hat die klagende Partei den Restbetrag von 23.328,00 EUR brutto in Rechnung gestellt. Die Rechnung war nach dem Vertrag binnen 14 Tagen, somit am 16.11.2023, fällig.",
    "Die beklagte Partei hat weder auf die Mahnungen vom 24.11.2023 und 12.12.2023 (Beilagen ./F und ./G) noch auf das anwaltliche Aufforderungsschreiben vom 19.01.2024 (Beilage ./H) Zahlung geleistet.",
    "",
    "## 5. Zu den Einwendungen der beklagten Partei",
    "Erstmals mit E-Mail vom 15.12.2023 (Beilage ./I), also mehr als zwei Monate nach der Abnahme und nach der zweiten Mahnung, hat die beklagte Partei behauptet, bei starkem Regen trete am Wandanschluss Feuchtigkeit aus, und zwei Stützen wiesen einen anderen Farbton auf als die übrigen.",
    "Die klagende Partei hat die Beanstandung ernst genommen, obwohl sie erst mit dem genannten E-Mail in dieser Form erhoben wurde; ein Anruf des Haustechnikers war ihr bereits Anfang November zugegangen. Am 07.11.2023 hat sie in Anwesenheit des Haustechnikers der beklagten Partei eine Beregnungsprüfung durchgeführt. Dabei wurden die gesamte Glasfläche und das Anschlussblech 30 Minuten lang über eine Beregnungsleiste mit rund 600 Litern Wasser beaufschlagt. Weder an den Auflagerprofilen noch am Anschlussblech ist Wasser auf die Unterseite gelangt. Das Ergebnis ist in einem Aktenvermerk samt 14 Lichtbildern festgehalten (Beilage ./J).",
    "Die Feuchtigkeitsspuren, die die beklagte Partei beanstandet, befinden sich rund 40 cm oberhalb des Anschlussbleches an der Bestandsfassade. Sie rühren von einem gerissenen Fensterbankanschluss im ersten Obergeschoß her, über den Niederschlagswasser hinter den Oberputz gelangt. Auf diesen Riss hat der Obermonteur der klagenden Partei bereits während der Montage mündlich und der Projektleiter mit E-Mail vom 26.09.2023 schriftlich hingewiesen (Beilage ./K). Die klagende Partei ist damit ihrer Warnpflicht nachgekommen; für den Zustand der Bestandsfassade hat sie nicht einzustehen.",
    "Der behauptete Farbunterschied liegt innerhalb der Toleranzen, die bei Pulverbeschichtungen verschiedener Chargen im Farbton DB 703 üblich und nach den Richtlinien der Gütegemeinschaft zulässig sind. Bei der Abnahme wurde er nicht beanstandet. Ein Mangel liegt nicht vor.",
    "Selbst wenn das Gericht einen Mangel annehmen sollte, wäre die Zurückbehaltung des gesamten Restwerklohns schikanös: Die Kosten einer Abdichtung des Anschlusses betragen nach dem Kostenvoranschlag eines Spenglers höchstens 1.900,00 EUR netto, das sind weniger als 3 % des Werklohns.",
    "",
    "## 6. Rechtliche Beurteilung",
    "Der Werklohn ist mit der Vollendung des Werkes fällig (§ 1170 ABGB). Das Werk wurde abgenommen und wird benützt. Ein Leistungsverweigerungsrecht nach § 1052 ABGB besteht nur bei Vorliegen eines Mangels und nur, soweit es nicht zur Schikane ausgeübt wird. Die Beweislast für den Mangel trifft nach der vorbehaltlosen Übernahme die beklagte Partei.",
    "",
    "## 7. Zinsen",
    "Die klagende Partei begehrt Zinsen in der gesetzlichen Höhe von 9,2 Prozentpunkten über dem Basiszinssatz (§ 456 UGB) seit 17.11.2023, dem Tag nach der Fälligkeit, sowie den Pauschalbetrag für Betreibungskosten von 40,00 EUR (§ 458 UGB).",
    "",
    "## 8. Beweise",
    "Urkunden: Beilagen ./A bis ./K wie angeführt.",
    "Zeugen: Markus Prettenthaler, Projektleiter, und Anton Gschier, Obermonteur, beide per Adresse der klagenden Partei; der Haustechniker der beklagten Partei, Name wird nachgereicht.",
    "Parteienvernehmung: Mag. Sabine Achleitner-Roth, Prokuristin, für die klagende Partei.",
    "Sachverständiger aus dem Fachgebiet Metallbau und Glasbau zum Beweis dafür, dass die Überdachung fachgerecht hergestellt und dicht ist; Ortsaugenschein.",
    "",
    "## 9. Urteilsbegehren",
    "Die klagende Partei stellt den Antrag auf Fällung des folgenden Urteils:",
    "Die beklagte Partei ist schuldig, der klagenden Partei binnen 14 Tagen bei sonstiger Exekution 23.328,00 EUR samt Zinsen in Höhe von 9,2 Prozentpunkten über dem Basiszinssatz seit 17.11.2023 sowie 40,00 EUR an Betreibungskosten zu zahlen und die Prozesskosten zu Handen der Klagevertreterin zu ersetzen.",
    "",
    "| Kostenverzeichnis | EUR |",
    "| Klage, Tarifpost 3A RATG | 696,50 |",
    "| 60 % Einheitssatz | 417,90 |",
    "| ERV-Zuschlag | 4,10 |",
    "| 20 % Umsatzsteuer | 223,70 |",
    "| Pauschalgebühr | 792,00 |",
    "| Summe | 2.134,20 |", "",
    "Graz, am 19.02.2024", "Achleitner Metallbau GmbH", "vertreten durch Dr. Barbara Kienzl",
]), pt=12, fusszeile="17 Cg 48/24m · Achleitner Metallbau GmbH gegen Zirbenhof Betriebs GmbH", titel="Klage")

dok(Z + "scan_0159.pdf", "scan", "\n".join([
    ">> Mag. Konrad Edlinger, Rechtsanwalt", ">> Sackstraße 21, 8010 Graz", "",
    "An das Landesgericht für Zivilrechtssachen Graz", "", ">> 17 Cg 48/24m", "",
    "Klagende Partei: Achleitner Metallbau GmbH, vertreten durch Mayrhuber Kienzl Rechtsanwälte OG",
    "Beklagte Partei: Zirbenhof Betriebs GmbH, vertreten durch Mag. Konrad Edlinger", "",
    "# KLAGEBEANTWORTUNG", "",
    "Die beklagte Partei bestreitet das Klagebegehren dem Grunde und der Höhe nach, beantragt kostenpflichtige Klagsabweisung und wendet ein:", "",
    "## 1. Mangelhaftigkeit des Werkes",
    "Die Überdachung ist am Wandanschluss undicht. Bei Schlagregen aus Südwest tritt seit Oktober 2023 Wasser zwischen Anschlussblech und Fassade ein, läuft an der Wand herab und hat im Restaurant die Laibung der Terrassentür durchfeuchtet. Die klagende Partei hat das Anschlussblech ohne Hinterlegung eines Dichtbandes lediglich mit einer Silikonfuge an den Oberputz angeschlossen. Das entspricht nicht den Fachregeln für Bauspenglerarbeiten.",
    "Der von der klagenden Partei behauptete Versuch im Herbst 2023 war ungeeignet, weil dabei nur von oben und ohne Winddruck beregnet wurde. Ein gerissener Fensterbankanschluss ist der beklagten Partei nicht bekannt; ein Warnschreiben hat sie nicht erhalten.",
    "Die Stützen 2 und 5 weisen einen deutlich helleren Farbton auf als die übrigen vier. Der Unterschied ist für jeden Gast aus drei Metern erkennbar und bei einem Betrieb der gehobenen Kategorie nicht hinzunehmen.", "",
    "## 2. Fehlende Fälligkeit",
    "Wegen dieser Mängel, die bei der Abnahme nicht erkennbar waren, ist der restliche Werklohn nicht fällig. Die beklagte Partei hat die Verbesserung mit E-Mail vom 15.12.2023 verlangt. Die klagende Partei hat sie verweigert.", "",
    "## 3. Gegenforderung",
    "Hilfsweise wendet die beklagte Partei bis zur Höhe der Klagsforderung folgende Gegenforderungen aufrechnungsweise ein: Kosten der Sanierung des Wandanschlusses und der Türlaibung laut Angebot der Spenglerei Fuchsbichler 6.240,00 EUR; Neubeschichtung zweier Stützen 1.860,00 EUR; Entgang aus der Sperre von vier Tischen an zwölf Regentagen 1.500,00 EUR; zusammen 9.600,00 EUR.", "",
    "## 4. Beweise",
    "Leopold Sudi als Partei; Haustechniker Rupert Hasewend als Zeuge; Sachverständiger für Bauspenglerei; Lichtbilder Beilagen ./1 bis ./9.", "",
    "Graz, am 21.03.2024", "Zirbenhof Betriebs GmbH",
]), nn=True, stempel="EINGELANGT|26. März 2024|Achleitner Metallbau")

dok(Z + "scan_0188.pdf", "scan", "\n".join([
    ">> REPUBLIK ÖSTERREICH", ">> Landesgericht für Zivilrechtssachen Graz", ">> 17 Cg 48/24m – 14", "",
    "# Protokoll", "",
    "aufgenommen am 12.11.2024 vor dem Landesgericht für Zivilrechtssachen Graz. Beginn 9:30 Uhr, Ende 11:05 Uhr.",
    "Richterin: Mag. Verena Stocker. Schriftführung: Tonaufnahme.",
    "Rechtssache: Klagende Partei Achleitner Metallbau GmbH, vertreten durch Dr. Barbara Kienzl; beklagte Partei Zirbenhof Betriebs GmbH, vertreten durch Mag. Konrad Edlinger; wegen 23.328,00 EUR s. A.",
    "Erschienen: für die klagende Partei Mag. Sabine Achleitner-Roth mit Dr. Kienzl; für die beklagte Partei Leopold Sudi mit Mag. Edlinger; der Sachverständige Dipl.-Ing. Ewald Truppe.", "",
    "Der Sachverständige erörtert sein schriftliches Gutachten vom 30.09.2024. Die Verglasung und die Auflagerprofile sind dicht. Am Wandanschluss fehlt ein vorkomprimiertes Dichtband hinter dem Anschlussblech; bei Winddruck kann dort Wasser eindringen. Daneben besteht ein Riss am Fensterbankanschluss im ersten Obergeschoß, der nicht der klagenden Partei zuzurechnen ist. Beide Ursachen wirken zusammen. Den Aufwand für das Nachrüsten des Dichtbandes schätzt er auf 2.400,00 EUR netto. Der Farbunterschied der Stützen liegt an der Grenze der Toleranz und ist ein optischer, kein technischer Mangel.", "",
    "Nach Erörterung der Sach- und Rechtslage schließen die Parteien folgenden", "",
    "## Vergleich",
    "1. Die beklagte Partei verpflichtet sich, der klagenden Partei zu Handen der Klagevertreterin binnen 14 Tagen 17.500,00 EUR zu zahlen.",
    "2. Die klagende Partei verpflichtet sich, bis 31.01.2025 am Wandanschluss der Terrassenüberdachung auf eigene Kosten ein Dichtband nachzurüsten und die Dichtprofile der ersten Scheibenreihe zu tauschen. Die beklagte Partei lässt vorher den Fensterbankanschluss auf ihre Kosten sanieren und gibt den Termin zwei Wochen im Voraus bekannt.",
    "3. Die Sachverständigengebühren von 3.860,00 EUR tragen die Parteien je zur Hälfte. Im Übrigen trägt jede Partei ihre Kosten selbst.",
    "4. Mit diesem Vergleich sind sämtliche wechselseitigen Ansprüche aus dem Werkvertrag vom 22.06.2023 bereinigt und verglichen, ausgenommen Gewährleistungsansprüche für die nach Punkt 2 erbrachten Arbeiten.",
    "5. Der Vergleich wird rechtswirksam, wenn er nicht von einer der Parteien bis 26.11.2024 mit Schriftsatz widerrufen wird.", "",
    "Die Richterin: Mag. Stocker",
]), nn=True, stempel="EINGELANGT|18. Nov. 2024|Achleitner Metallbau")

dok(Z + "Honorarnote_Kanzlei_Zirbenhof.pdf", "pdf", "\n".join(KANZLEI["kopf"] + [
    "", *EMPF, "z. H. Frau Mag. Sabine Achleitner-Roth", "",
    ">> Honorarnote Nr. HN 2024/0612", ">> Graz, 09.12.2024", ">> Akt 24/017-BK", "",
    "# Honorarnote", "",
    "Causa: Achleitner Metallbau GmbH gegen Zirbenhof Betriebs GmbH, LG für ZRS Graz. Leistungszeitraum 15.01.2024 bis 29.11.2024.", "",
    "| Datum | Leistung | Betrag EUR |",
    "| 19.01.2024 | Aufforderungsschreiben, Tarifpost 2 samt Einheitssatz | 394,84 |",
    "| 19.02.2024 | Klage, Tarifpost 3A samt Einheitssatz und ERV-Zuschlag | 1.118,50 |",
    "| 08.04.2024 | Vorbereitender Schriftsatz | 1.114,40 |",
    "| 14.05.2024 | Vorbereitende Tagsatzung, 2/2 Stunden | 1.114,40 |",
    "| 26.08.2024 | Befundaufnahme mit dem Sachverständigen in Hochrain, 4/2 Stunden samt Reisezeit | 1.671,60 |",
    "| 21.10.2024 | Äußerung zum Gutachten | 557,20 |",
    "| 12.11.2024 | Tagsatzung mit Vergleich, 4/2 Stunden | 2.228,80 |",
    "| | Konferenzen, Telefonate, Korrespondenz pauschal | 480,00 |", "",
    ">> Honorar netto: 8.679,74 EUR",
    ">> 20 % Umsatzsteuer: 1.735,95 EUR",
    ">> Barauslagen (Pauschalgebühr 792,00; halbe Sachverständigengebühr 1.930,00; Fahrtkosten 58,80): 2.780,80 EUR",
    ">> Gesamt: 13.196,49 EUR",
    ">> abzüglich Kostenvorschuss vom 12.02.2024: - 3.000,00 EUR",
    ">> offener Betrag: 10.196,49 EUR", "",
    "Der Vergleichsbetrag von 17.500,00 EUR ist am 22.11.2024 auf unserem Anderkonto eingelangt. Wir verrechnen den offenen Betrag vereinbarungsgemäß damit und überweisen Ihnen 7.303,51 EUR auf Ihr Konto bei der Volksbank Murfeld.",
    "Eine Deckung durch die Rechtsschutzversicherung bestand nicht, weil der Versicherer den Fall mit Schreiben vom 30.01.2024 wegen eines Vorschadens aus demselben Vertragsverhältnis abgelehnt hat.", "",
    "Mit freundlichen Grüßen", "Dr. Barbara Kienzl",
]), fusszeile=KANZLEI["fuss"], titel="Honorarnote")

dok(Z + "Aktennotiz Telefonat Kienzl.txt", "txt", """AKTENNOTIZ SAR, 22.10.2024, 16:20
Telefonat mit Dr. Kienzl wegen Zirbenhof (Verhandlung am 12.11.)

- Gutachten Truppe ist für uns durchwachsen. Glas und Profile dicht, aber das Band hinter dem
  Blech am Wandanschluss fehlt. Das wird uns die Richterin anlasten, auch wenn der Riss beim
  Fensterbrett oben die Hauptursache ist.
- Einschätzung Kienzl: 70 zu 30 für uns beim Kapital, aber wenn wir durchprozessieren, kommt noch
  ein Ergänzungsgutachten (mind. 2.000) und eine weitere Tagsatzung. Urteil nicht vor Sommer 2025,
  Berufung möglich.
- Sudi hat über Edlinger 14.000 angeboten, jeder zahlt seine Kosten. Zu wenig.
- Ihre Empfehlung: Vergleich ab 16.000 annehmen, Ziel 18.000. Nachbesserung Band können wir
  anbieten, kostet uns einen halben Tag mit zwei Mann plus Material, ca. 900.
- GA einverstanden (kurz Rücksprache 16:45): Untergrenze 16.500, Band ja, aber erst wenn Sudi die
  Fensterbank richten lässt. Kein Wort mehr über die Farbe der Stützen.
- Wichtig für Markus: Warnmail vom 26.09.2023 ausdrucken und mitgeben, Edlinger bestreitet
  den Zugang. Lesebestätigung gibt es keine. Künftig Warnungen mit Zustellnachweis.
- Kosten bisher laut Kienzl rund 6.000 netto ohne Gericht und SV.

Wiedervorlage 08.11. (Unterlagen für Verhandlung)
""", nn=True)

dok(Z + "Mappe4.xlsx", "xlsx", blaetter=[("Tabelle1", [
    ["Zirbenhof: Forderung, Zinsen, Ergebnis nach Vergleich (PK, 02.12.2024)", None, None, None],
    [],
    ["Position", "Betrag EUR", "Datum", "Anmerkung"],
    ["Schlussrechnung AR-2023-0412", 23328.00, "02.11.2023", "fällig 16.11.2023"],
    ["Zinsen 17.11.2023 bis 12.11.2024", 3026.22, None, "362 Tage zu 13,08 % (Basiszinssatz 3,88 % plus 9,2), nur zur Information"],
    ["Forderung samt Zinsen", 26354.22, "12.11.2024", "rechnerisch"],
    [],
    ["Vergleichsbetrag", 17500.00, "22.11.2024", "Eingang Anderkonto Kanzlei"],
    ["Ausbuchung Forderung (Kapital)", -5828.00, "30.11.2024", "Konto Forderungsverluste, USt-Berichtigung 971,33"],
    [],
    ["Kosten Kanzlei laut Honorarnote, brutto mit Barauslagen", -13196.49, "09.12.2024", "davon 3.000,00 Vorschuss im Februar"],
    ["Nachbesserung Dichtband (geschätzt)", -900.00, "01/2025", "2 Mann, halber Tag"],
    ["Überweisung der Kanzlei an uns", 7303.51, "erwartet 12/2024", ""],
    [],
    ["Was vom Restwerklohn bleibt (17.500 minus Kosten netto, grob)", 5400.00, None, "Vorsteuer aus Honorar abziehbar"],
])], autor="P. Kaltenegger", nn=True)

GRABNER_RA = absender("Dr. Helmut Zangl, Rechtsanwalt", "Stadtplatz 7, 8470 Murfeld", "Tel. 03452 555 833 · Fax 03452 555 833-9")
dok(R + "Abmahnung_Wettbewerb_Fax.pdf", "scan", brief(
    GRABNER_RA, EMPF + ["z. H. der Geschäftsführung", "per Fax 03453 555 40-9 und Einschreiben"], "Murfeld, 08.05.2024",
    "Stahlbau Grabner GmbH / Achleitner Metallbau GmbH · Unterlassung irreführender Werbung", [
        "Sehr geehrte Damen und Herren,",
        "ich vertrete die Stahlbau Grabner GmbH, Murfeld. Meine Mandantin musste feststellen, dass Sie auf Ihrer Website unter „Über uns“ sowie in einem Inserat in den Murfelder Bezirksnachrichten vom 26.04.2024 mit der Aussage werben: „Der einzige nach EN 1090 zertifizierte Metallbaubetrieb im Bezirk Murfeld“.",
        "Diese Behauptung ist unrichtig. Meine Mandantin verfügt seit 14.11.2023 über ein Zertifikat der werkseigenen Produktionskontrolle nach EN 1090-1 für die Ausführungsklasse EXC2; eine Kopie liegt bei. Ihre Werbung ist damit zur Irreführung über die geschäftlichen Verhältnisse geeignet und verstößt gegen § 2 UWG.",
        "Namens meiner Mandantin fordere ich Sie auf, die beanstandete Aussage sofort von der Website zu entfernen, sie künftig zu unterlassen und die beiliegende, mit einer Vertragsstrafe von 5.000,00 EUR je Verstoß bewehrte Unterlassungserklärung bis 17.05.2024 unterfertigt zurückzusenden. Die Kosten meines Einschreitens von 1.286,40 EUR sind binnen derselben Frist zu überweisen.",
        "Nach fruchtlosem Ablauf der Frist werde ich meiner Mandantin empfehlen, Klage auf Unterlassung samt Antrag auf einstweilige Verfügung und Urteilsveröffentlichung einzubringen.",
    ], "Hochachtungsvoll\n\nDr. Helmut Zangl"), guete="fax")

dok(R + "Unterlassungserklaerung_Grabner_final.docx", "docx", "\n".join([
    "# Unterlassungserklärung", "",
    "Die Achleitner Metallbau GmbH, Industriestraße 8, 8472 Sankt Veit am Forst, verpflichtet sich gegenüber der Stahlbau Grabner GmbH, Murfeld, ohne Anerkennung einer Rechtspflicht, aber rechtsverbindlich,", "",
    "1. es ab sofort zu unterlassen, im geschäftlichen Verkehr zu behaupten, sie sei der einzige nach EN 1090 zertifizierte Metallbaubetrieb im Bezirk Murfeld, oder sinngleiche Aussagen zu verbreiten;",
    "2. für jeden Fall der schuldhaften Zuwiderhandlung nach dem 31.05.2024 eine Vertragsstrafe von 2.000,00 EUR an die Stahlbau Grabner GmbH zu zahlen;",
    "3. der Stahlbau Grabner GmbH die Kosten des anwaltlichen Einschreitens mit einem Pauschalbetrag von 800,00 EUR zu ersetzen.", "",
    "Die Website wurde am 10.05.2024 geändert (neuer Wortlaut: „Seit 2012 nach EN 1090 zertifiziert, Ausführungsklasse EXC2“). Bereits gedruckte Prospekte mit der alten Aussage (rund 400 Stück) werden nicht mehr verteilt. Für das bereits erschienene Inserat wird keine Gegendarstellung geschuldet.", "",
    "Diese Erklärung weicht von dem mit Schreiben vom 08.05.2024 übermittelten Entwurf in den Punkten 2 und 3 ab; Dr. Zangl hat der Änderung mit E-Mail vom 15.05.2024 namens seiner Mandantin zugestimmt.", "",
    "Sankt Veit am Forst, am 16.05.2024", "", "Gerhard Achleitner, Geschäftsführer",
]), autor="S. Achleitner-Roth", titel="Unterlassungserklärung")

dok(R + "Stellungnahme_Regress_Verzinkung_Sonnleiten.pdf", "pdf", brief(
    KANZLEI, EMPF + ["z. H. Frau Mag. Sabine Achleitner-Roth", "per E-Mail"], "Graz, 03.09.2024",
    "Rechtliche Stellungnahme · Balkongeländer Wohnanlage Sonnleiten, Haus 2 · Rückgriff auf die Verzinkerei Obersteier GmbH · Akt 24/131-BK", [
        "Sehr geehrte Frau Mag. Achleitner-Roth,",
        "Sie haben uns um eine Einschätzung ersucht, ob Ihr Unternehmen die Aufwendungen für die Nacharbeit an den Balkongeländern von Haus 2 von der Verzinkerei zurückverlangen kann. Wir gehen von folgendem Sachverhalt aus:",
        "Die Verzinkerei hat am 14.05.2024 die Geländer für Haus 2 (Lieferschein 24-3371, 4.180 kg, Duplex-taugliche Ausführung bestellt) ausgeliefert. Ihr Lager hat die Ware am selben Tag übernommen und bis zur Pulverbeschichtung am 03. und 04.06.2024 auf der Freifläche in der Bahnhofstraße gelagert, in Bündeln und ohne Zwischenhölzer. Nach der Montage hat die Bauherrin am 02.07.2024 an 23 von 64 Elementen Pickel und Krater in der Beschichtung sowie graue, raue Stellen an den Handläufen gerügt. Sie haben die betroffenen Elemente demontiert, entschichtet, neu beschichtet und wieder montiert. Der Aufwand beträgt laut Ihrer Aufstellung 7.850,00 EUR netto.",
        "Nach dem Rahmenvertrag vom 22.02.2024 sind Mängel binnen zehn Werktagen ab Übernahme schriftlich mit Fotos zu rügen. Eine solche Rüge ist nicht erfolgt; die erste schriftliche Mitteilung an die Verzinkerei stammt vom 05.07.2024. Soweit die Ursache in Zinkasche, Hartzinkresten und nicht verputzten Tropfnasen liegt, wären das Mängel gewesen, die bei einer Eingangsprüfung erkennbar waren. Für diese ist der Anspruch aus Gewährleistung nach § 377 UGB und nach dem Vertrag verloren.",
        "Anders ist die Lage bei Ausgasungen aus Poren des Zinküberzugs, die erst beim Einbrennen des Pulvers sichtbar werden. Das ist ein verdeckter Mangel, wenn die Verzinkerei entgegen der Bestellung nicht Duplex-tauglich gearbeitet, insbesondere im Wasserbad abgekühlt hat. Dafür spricht der Vermerk „WB“ auf dem Laufzettel, den Herr Feldhofer bei der Verzinkerei fotografiert hat. Ein verdeckter Mangel ist unverzüglich nach Entdeckung zu rügen; die Mitteilung vom 05.07.2024, drei Tage nach der Rüge der Bauherrin, wäre rechtzeitig.",
        "Dem wird die Verzinkerei entgegenhalten, dass Weißrost aus der Lagerung nach der Übernahme nach dem Vertrag ausdrücklich kein Mangel ist. Die Lagerung in Bündeln im Freien über fast drei Wochen im regenreichen Mai ist ein Umstand, der Ihnen zuzurechnen ist und die Haftung der Verzinkerei zumindest mindert.",
        "Zusammengefasst halten wir einen Rückgriff für etwa die Hälfte des Aufwandes für durchsetzbar, sofern ein Gutachten die Ausgasung als Hauptursache bestätigt. Ein Prozess in Leoben über rund 4.000,00 EUR steht in keinem Verhältnis zum Aufwand und würde die laufende Geschäftsbeziehung belasten. Wir empfehlen, den Anspruch in voller Höhe schriftlich anzumelden, den Laufzettel als Beleg anzuführen und eine Gutschrift von 50 % auf die nächste Sammelrechnung vorzuschlagen. Für die Zukunft raten wir zu einer dokumentierten Eingangsprüfung mit Fotos binnen drei Werktagen und zur Lagerung auf Kanthölzern unter Dach.",
        "Unsere Leistung verrechnen wir nach Zeitaufwand (2,5 Stunden).",
    ], "Mit freundlichen Grüßen\n\nDr. Barbara Kienzl"), fusszeile=KANZLEI["fuss"], titel="Stellungnahme Regress")

I = R + "Insolvenz_Kreuzer/"
dok(I + "Forderungsanmeldung_Wohnbau_Kreuzer.pdf", "pdf", "\n".join([
    "An das", "Landesgericht für Zivilrechtssachen Graz als Insolvenzgericht", "", ">> 26 S 71/23k", "",
    "# Forderungsanmeldung im Konkursverfahren", "",
    "Schuldnerin: Wohnbau Kreuzer GmbH, FN 902288 b, Feldgasse 12, 8430 Kaindorf",
    "Insolvenzverwalter: Dr. Martin Pilz, Rechtsanwalt, Neutorgasse 44, 8010 Graz",
    "Gläubigerin: Achleitner Metallbau GmbH, Industriestraße 8, 8472 Sankt Veit am Forst", "",
    "Die Gläubigerin meldet folgende Insolvenzforderung an:", "",
    "| Rechnung | Datum | Leistung | Betrag brutto EUR |",
    "| AR-2023-0266 | 11.07.2023 | Stiegengeländer Reihenhäuser Kaindorf, Haus A bis C | 9.480,00 |",
    "| AR-2023-0301 | 22.08.2023 | Französische Balkone, 12 Stück | 4.320,00 |",
    "| | | Zinsen bis zur Eröffnung am 09.10.2023 | 216,40 |",
    "| | | Kosten der Mahnklage (Zahlungsbefehl vom 26.09.2023) | 263,60 |",
    "| Summe | | | 14.280,00 |", "",
    "Die Forderungen beruhen auf dem Auftrag vom 03.04.2023. Die Leistungen wurden mängelfrei abgenommen (Protokolle vom 06.07. und 17.08.2023). Ein vollstreckbarer Zahlungsbefehl des Bezirksgerichtes Murfeld liegt vor.",
    "Die Gläubigerin macht darüber hinaus ein Aussonderungsrecht an 14 noch nicht montierten, auf der Baustelle gelagerten Geländerelementen geltend (Eigentumsvorbehalt laut Punkt 7 der Geschäftsbedingungen, Wert 2.940,00 EUR netto). Diese sind in der angemeldeten Summe nicht enthalten.",
    "Beilagen: Rechnungen, Auftrag, Abnahmeprotokolle, Zahlungsbefehl, Lieferscheine. Die Pauschalgebühr von 25,00 EUR wurde überwiesen.", "",
    "Sankt Veit am Forst, am 06.11.2023", "Achleitner Metallbau GmbH, Mag. Sabine Achleitner-Roth, Prokuristin",
]), titel="Forderungsanmeldung")

dok(I + "scan_0215.pdf", "scan", brief(
    absender("Dr. Martin Pilz, Rechtsanwalt", "als Insolvenzverwalter der Wohnbau Kreuzer GmbH", "Neutorgasse 44, 8010 Graz", "Tel. 0316 555 208"),
    EMPF, "Graz, 14.02.2025", "Konkurs Wohnbau Kreuzer GmbH · 26 S 71/23k · Schlussverteilung", [
        "Sehr geehrte Damen und Herren,",
        "das Insolvenzgericht hat mit Beschluss vom 05.02.2025 die Schlussrechnung genehmigt und den Verteilungsentwurf bestätigt. Ihre Forderung wurde in der Prüfungstagsatzung vom 12.12.2023 mit 14.280,00 EUR festgestellt.",
        "Auf die festgestellten Insolvenzforderungen von insgesamt 3.914.600,00 EUR entfällt eine Quote von 8,5 %. Auf Ihre Forderung entfallen somit 1.213,80 EUR, die ich in den nächsten Tagen auf Ihr Konto IBAN AT22 9999 7000 0815 4400 überweise. Eine Zwischenverteilung hat nicht stattgefunden.",
        "Die von Ihnen ausgesonderten 14 Geländerelemente haben Sie am 23.01.2024 von der Baustelle Kaindorf abgeholt; dieser Punkt ist erledigt.",
        "Nach Durchführung der Verteilung wird der Konkurs aufgehoben. Für die Berichtigung der Umsatzsteuer wenden Sie sich bitte an Ihre steuerliche Vertretung; der uneinbringliche Teil beträgt 13.066,20 EUR.",
    ], "Mit freundlichen Grüßen\n\nDr. Martin Pilz"), nn=True, stempel="EINGELANGT|18. Feb. 2025|Achleitner Metallbau")

# ===========================================================================
# Fragen: (Frage, Pfad, Art)
# ===========================================================================
FRAGEN = [
    # wortgleich
    ("Bonusstaffel Jahresvereinbarung Stahlhandel Murtal", RV + "Jahresvereinbarung_Stahlhandel_Murtal_2024.pdf", "wortgleich"),
    ("Flüssigargon Standtank Tankmiete Laufzeit", RV + "Gasliefervertrag_Hirschmugl.pdf", "wortgleich"),
    ("Ausnahmebewilligung Sondertransport Begleitfahrzeug Kreisverkehr", B + "scan_0093.pdf", "wortgleich"),
    ("Mobilkran 100 t Stundensatz An- und Abfahrt", RV + "Konditionen_Kranverleih_Hoedl_2024-25.xlsx", "wortgleich"),
    ("Schadenquote Jahresgespräch Makler", VS + "Präsentation1.pptx", "wortgleich"),
    ("Vertragsregister Wiedervorlage Kündigungsfrist", V + "Übersicht_laufende_Verträge.xlsx", "wortgleich"),
    # umschrieben
    ("Wieso ersetzt man uns den verbrannten Boden beim Privatkunden nicht?", SCH + "Deckungsablehnung_teilweise_24-HV-011386.pdf", "umschrieben"),
    ("Ab wann gehört der Platz draußen neben dem Beschichtungswerk auch uns zum Abstellen und was zahlen wir dafür?", M + "Nachtrag1_Mietvertrag.docx", "umschrieben"),
    ("Um welche Zeit kommt die Kommission wegen der neuen Kabine zu uns heraus?", B + "IMG_4417.jpg", "umschrieben"),
    ("Was haben wir dem Amt zurückgeschrieben, was nach dem Rundgang des Kontrollors alles repariert wurde?", B + "Arbeitsinspektorat_Bericht_Maengelbehebung.docx", "umschrieben"),
    ("Wie lange dürfen wir die mitfinanzierte Maschine nicht verkaufen?", B + "Foerderungsvertrag_Investition_2022.pdf", "umschrieben"),
    ("Kann man den Lohnverzinker für die fleckigen Teile zur Kasse bitten?", R + "Stellungnahme_Regress_Verzinkung_Sonnleiten.pdf", "umschrieben"),
    ("Was passiert, wenn uns die Fremdfirma Leute ohne Papiere schickt?", WV + "Subunternehmervertrag_Krainer_Montage.pdf", "umschrieben"),
    ("Wie viele Parkplätze müssen wir wegen dem Anbau zusätzlich herrichten?", B + "Baubewilligung_Zubau_Halle2.pdf", "umschrieben"),
    ("Wie oft pro Woche kommt die Putzfirma ins Büro?", S + "neu (2).docx", "umschrieben"),
    ("Was kriegen wir für den Alteisen-Abfall aus der Fertigung bezahlt?", S + "Dokument2.docx", "umschrieben"),
    # nummer
    ("L-2023-31102", L + "Leasingvertrag_Stapler.pdf", "nummer"),
    ("Garantie HG-24-1203", G + "scan_0201.pdf", "nummer"),
    ("GISA 31907455", B + "Gewerbeberechtigung_Auszug.pdf", "nummer"),
    ("Honorarnote 2024/0612", Z + "Honorarnote_Kanzlei_Zirbenhof.pdf", "nummer"),
    # tippfehler
    ("wartungsvertag kran prufung jarlich", W + "scan_0057.pdf", "tippfehler"),
    ("versichrungs ubersicht selbstbehalt je sparte", VS + "Versicherungsübersicht_2025.xlsx", "tippfehler"),
    ("rechtschutz poliz streitwert grenze", VS + "Polizze_Rechtsschutz.pdf", "tippfehler"),
    ("verzinkng mengen 2024 mindestmenge stand", RV + "Verzinkung_Mengen_2024.xlsx", "tippfehler"),
    # serie
    ("Mit welchem Schreiben wurde die Miete für die Bahnhofstraße auf 6.460,55 Euro angehoben?", M + "Wertsicherung_Miete_2024.pdf", "serie"),
    ("In welchem Jahr blieb der Mietzins Bahnhofstraße gleich, weil die Fünf-Prozent-Schwelle nicht überschritten war?", M + "scan_0164.pdf", "serie"),
    ("Rahmenvertrag Verzinkerei: welche Fassung sah noch 220 Tonnen Mindestmenge vor?", RV + "Rahmenvertrag_Verzinkung_Entwurf_v1.docx", "serie"),
    ("Rahmenvertrag Verzinkerei mit dem Zusatz, dass dienstags und freitags abgeholt wird", RV + "Rahmenvertrag_Verzinkerei_2024.pdf", "serie"),
    ("Wie hoch ist die monatliche Leasingrate für die Abkantpresse?", L + "Leasingvertrag_Abkantpresse.pdf", "serie"),
    ("Wie viele Kilometer im Jahr sind beim Leasing des Pritschenwagens vereinbart?", L + "scan_0139.pdf", "serie"),
    ("Schadensmeldung Einbruch Baucontainer: welches Werkzeug wurde gestohlen?", SCH + "scan_0176.pdf", "serie"),
    ("Bis wann gilt die Haftrücklassgarantie für das Weingut Tschermonegg?", G + "IMG_3318.jpg", "serie"),
    # lang
    ("Müssen wir bei Glatteis selber salzen und schaufeln oder macht das der Hausherr?", M + "Mietvertrag_Bahnhofstrasse31.pdf", "lang"),
    ("Wen müssen wir vorab verständigen, bevor wir den Autokran hochfahren, damit die Rettungsflieger nicht gefährdet sind?", WV + "Werkvertrag_Landesklinikum_Fluchtstiege.pdf", "lang"),
    ("Wer kommt dafür auf, wenn unsere Leute einen geborgten Steiger ruinieren?", VS + "Polizze_Betriebshaftpflicht_BH-4471902.pdf", "lang"),
    ("In welchen Abständen muss ein Gutachter kommen und ausmessen, was bei der Lackiererei beim Kamin rauskommt?", B + "Bescheid_Betriebsanlage_Bahnhofstrasse.pdf", "lang"),
    ("Wann wurde das Glasdach mit dem Gartenschlauch getestet, ob es tropft?", Z + "Klage_LG_Graz_Werklohn.pdf", "lang"),
    # fremdsprache
    ("Wie viele Jahre muss der englische Maschinenhersteller Ersatzteile für unsere Anlagen vorrätig halten?", RV + "Brightforge_Master_Supply_Agreement_2022.pdf", "fremdsprache"),
    ("Neue Zahlungsbedingungen mit Brightforge ab Oktober 2024: wie viel Prozent Anzahlung bei Bestellung?", RV + "scan_0147.pdf", "fremdsprache"),
    ("training slides for project managers on construction contracts: duty to warn, penalties, final invoice", V + "Schulung_Vertraege_am_Bau.pptx", "fremdsprache"),
]
