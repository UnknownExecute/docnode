# -*- coding: utf-8 -*-
"""Öffentliche und interne Unterlagen."""
from geruest import *  # noqa: F401,F403


# ================================================================ öffentlich
@dok("Marketing/Preisliste_Massmoebel_2026.pdf", "oeffentlich",
     "Preisliste für Kunden; nur Firmenanschrift, Telefon und E-Mail, keine Person")
def preisliste():
    return [
        ("h", "Preisliste Maßmöbel und Innenausbau 2026"),
        f"{FIRMA}\n{F_STR}, {F_PLZ} {F_ORT}\nZweigstelle Tirol: {T_STR}, {T_PLZ} {T_ORT}",
        "Gültig ab 1. Januar 2026 für Privatkunden. Alle Preise in Euro einschließlich der gesetzlichen "
        "Mehrwertsteuer (Deutschland 19 %, Österreich 20 %). Die Preise sind Richtwerte für übliche "
        "Ausführungen. Ein verbindliches Angebot erstellen wir nach dem Aufmaß vor Ort.",
        ("t", [
            ["Leistung", "Ausführung", "Einheit", "Preis ab"],
            ["Einbauschrank, raumhoch", "Dekorspanplatte weiß, Drehtüren", "lfm", 1180.0],
            ["Einbauschrank, raumhoch", "Eiche furniert, geölt", "lfm", 1890.0],
            ["Küchenzeile ohne Geräte", "Schichtstoff, Arbeitsplatte 38 mm", "lfm", 1450.0],
            ["Küchenzeile ohne Geräte", "Massivholzfront Zirbe oder Eiche", "lfm", 2380.0],
            ["Esstisch massiv", "Eiche, 200 x 95 cm, geölt", "Stück", 2150.0],
            ["Eckbank mit Truhe", "Fichte Altholz, Sitzpolster", "lfm", 890.0],
            ["Garderobe nach Maß", "bis 1,60 m Breite", "Stück", 1640.0],
            ["Zimmertür mit Zarge", "Röhrenspan, Weißlack", "Stück", 620.0],
            ["Zimmertür mit Zarge", "Eiche furniert, Massivholzanleimer", "Stück", 980.0],
            ["Treppenstufen erneuern", "Buche oder Eiche massiv", "Stufe", 185.0],
            ["Planung und Visualisierung", "wird bei Auftrag angerechnet", "Stunde", 92.0],
            ["Montage", "je Monteur, zuzüglich Anfahrt", "Stunde", 68.0],
        ]),
        "Anfahrt: Im Umkreis von 30 km um Grassau und Kufstein berechnen wir eine Pauschale von 45,00 Euro. "
        "Darüber hinaus 0,95 Euro je gefahrenem Kilometer.",
        "Holz ist ein Naturprodukt. Abweichungen in Farbe und Maserung gegenüber Mustern sind kein Mangel. "
        "Es gelten unsere Allgemeinen Geschäftsbedingungen in der jeweils aktuellen Fassung.",
        f"Beratung und Termine: Telefon {T('08641 97532-0')} (Grassau), {T(T_TEL)} (Kufstein), "
        f"E-Mail {M(F_MAIL)}",
    ]


@dok("Marketing/Pressemitteilung_Zweigstelle_Kufstein.docx", "oeffentlich",
     "Pressetext mit Namen der Geschäftsführung und Pressekontakt; Namen ja, aber öffentlich")
def presse():
    return [
        ("h", "Pressemitteilung"),
        "Achental Holzwerkstätten eröffnen neue Ausstellung in Kufstein",
        "Grassau/Kufstein, 14. September 2026. Die Achental Holzwerkstätten GmbH erweitert ihre Zweigstelle in "
        "Kufstein um einen Ausstellungsraum mit 240 Quadratmetern. Ab dem 3. Oktober zeigt der Betrieb dort "
        "Küchen, Einbaumöbel und Innentüren aus heimischen Hölzern. Die Tischlerei mit eigenem Planungsbüro "
        "beschäftigt an beiden Standorten zusammen 31 Mitarbeiterinnen und Mitarbeiter, davon sechs Lehrlinge.",
        f"„Viele unserer Kunden kommen aus dem Tiroler Unterland. Mit der Ausstellung müssen sie für ein "
        f"Muster nicht mehr über die Grenze fahren“, sagt Geschäftsführer {N(ACHLEITNER)}. Die Zweigstelle "
        f"wurde 2019 gegründet und wird von Tischlermeister {N(EGGER)} geleitet. Geplant wird weiterhin im "
        f"Stammhaus in Grassau, wo {NT(LECHNER)} das Planungsbüro führt.",
        "In die Erweiterung hat das Unternehmen rund 380.000 Euro investiert. Die Fassade wurde mit "
        "Lärchenholz aus dem Kaisergebirge verkleidet, das Dach trägt eine Photovoltaikanlage mit 48 kWp. "
        "Zur Eröffnung am Samstag, 3. Oktober, von 10 bis 16 Uhr gibt es Führungen, eine Drechselvorführung "
        "und ein Kinderprogramm. Der Eintritt ist frei.",
        "Über das Unternehmen: Die Achental Holzwerkstätten GmbH wurde 1987 in Grassau im Chiemgau gegründet. "
        "Der Betrieb fertigt Möbel und Innenausbauten für private Bauherren, Hotels und Arztpraxen im "
        "Chiemgau, im Raum Rosenheim und in Tirol.",
        f"Pressekontakt:\n{N(DEMIR)}\n{FIRMA}\n{F_STR}, {F_PLZ} {F_ORT}\nTelefon {T('+49 8641 97532-17')}\n"
        f"{M('presse@achental-holzwerkstaetten.de')}",
        "Abdruck honorarfrei, Belegexemplar erbeten. Bildmaterial in Druckqualität senden wir gern zu.",
    ]


@dok("Personal/Stellenanzeige_Tischlergeselle.pdf", "oeffentlich",
     "Öffentliches im Personalordner; redet über Bezahlung, nennt aber kein Entgelt einer Person")
def stellenanzeige():
    return [
        ("h", "Schreiner / Tischler (m/w/d) für Montage und Werkstatt"),
        "Standort Grassau im Chiemgau oder Kufstein in Tirol, Vollzeit, ab sofort",
        "Wir sind eine Tischlerei mit eigenem Planungsbüro und 31 Leuten an zwei Standorten. Bei uns entstehen "
        "Küchen, Einbaumöbel und komplette Innenausbauten für Privatkunden, Hotels und Praxen. Vom ersten "
        "Aufmaß bis zur letzten Sockelleiste machen wir alles selbst.",
        "Ihre Aufgaben\n- Möbel und Innenausbauten nach Zeichnung fertigen\n- Montage beim Kunden, meist im "
        "Umkreis von 60 km\n- Arbeit an CNC-Bearbeitungszentrum und Kantenanleimmaschine nach Einarbeitung\n"
        "- Lehrlinge anleiten",
        "Das bringen Sie mit\n- abgeschlossene Ausbildung als Schreiner oder Tischler\n- Führerschein Klasse B, "
        "gern auch BE\n- sauberes Arbeiten und einen freundlichen Umgang mit Kunden",
        "Das bieten wir\n- Bezahlung über Tarif, je nach Erfahrung, dazu Urlaubs- und Weihnachtsgeld\n"
        "- in Österreich Entlohnung nach Kollektivvertrag für das holzverarbeitende Gewerbe mit Überzahlung\n"
        "- 30 Tage Urlaub, Vier-Tage-Woche in der Montage möglich\n- eigenes Werkzeug und Arbeitskleidung\n"
        "- Zuschuss zur betrieblichen Altersvorsorge und zum Fahrrad-Leasing",
        f"Ihre Bewerbung senden Sie bitte an {N(WIMMER)}, {M('bewerbung@achental-holzwerkstaetten.de')}. "
        f"Fragen beantwortet sie gern unter {T('08641 97532-12')}. Ein kurzer Lebenslauf genügt, "
        "ein Anschreiben brauchen wir nicht.",
        f"{FIRMA}, {F_STR}, {F_PLZ} {F_ORT}\nZweigstelle Tirol, {T_STR}, {T_PLZ} {T_ORT}",
        "Hinweise zum Umgang mit Ihren Bewerbungsdaten finden Sie auf unserer Website unter „Karriere“.",
    ]


@dok("Vorlagen/AGB_2026.pdf", "oeffentlich",
     "AGB: Firmenanschrift und Abschnitt über Datenschutz, aber keinerlei Personendaten", serif=True)
def agb():
    return [
        ("h", "Allgemeine Geschäftsbedingungen"),
        f"{FIRMA}, {F_STR}, {F_PLZ} {F_ORT} – Stand Januar 2026",
        "§ 1 Geltung\nDiese Bedingungen gelten für alle Verträge über die Herstellung, Lieferung und Montage "
        "von Möbeln und Innenausbauten zwischen uns und unseren Kunden. Abweichende Bedingungen des Kunden "
        "gelten nur, wenn wir ihnen schriftlich zugestimmt haben.",
        "§ 2 Angebot und Vertragsschluss\nUnsere Angebote sind 30 Tage gültig. Der Vertrag kommt mit der "
        "schriftlichen Auftragsbestätigung zustande. Zeichnungen, Entwürfe und Visualisierungen bleiben unser "
        "Eigentum und dürfen Dritten ohne unsere Zustimmung nicht zugänglich gemacht werden.",
        "§ 3 Preise und Zahlung\nEs gelten die Preise der Auftragsbestätigung. Bei Aufträgen über 5.000 Euro "
        "sind 40 % bei Auftragserteilung, 40 % bei Lieferung und 20 % nach Abnahme fällig. Rechnungen sind "
        "innerhalb von 10 Tagen ohne Abzug zu zahlen.",
        "§ 4 Lieferung und Montage\nLiefertermine sind nur verbindlich, wenn sie schriftlich als verbindlich "
        "bezeichnet sind. Der Kunde sorgt dafür, dass die Räume zum vereinbarten Termin frei zugänglich, "
        "trocken und beheizt sind. Wartezeiten, die wir nicht zu vertreten haben, berechnen wir nach Aufwand.",
        "§ 5 Eigentumsvorbehalt\nDie gelieferte Ware bleibt bis zur vollständigen Bezahlung unser Eigentum.",
        "§ 6 Gewährleistung\nEs gelten die gesetzlichen Fristen. Holz arbeitet. Fugenbildung, Farbveränderung "
        "durch Licht und geringe Maßänderungen bei wechselnder Luftfeuchte sind kein Mangel. Offensichtliche "
        "Mängel sind uns innerhalb von 14 Tagen nach Abnahme in Textform anzuzeigen.",
        "§ 7 Datenschutz\nWir verarbeiten personenbezogene Daten unserer Kunden nur, soweit das für die "
        "Abwicklung des Vertrags, für die gesetzliche Aufbewahrung und für die Gewährleistung nötig ist. "
        "Einzelheiten stehen in unserer Datenschutzerklärung, die wir auf Wunsch zusenden.",
        "§ 8 Gerichtsstand und anwendbares Recht\nFür Verträge mit dem Stammhaus gilt deutsches Recht, "
        "Gerichtsstand für Kaufleute ist Traunstein. Für Verträge mit der Zweigniederlassung Tirol gilt "
        "österreichisches Recht, Gerichtsstand für Unternehmer ist Kufstein. Zwingende Vorschriften zum "
        "Schutz von Verbrauchern bleiben unberührt.",
    ]


@dok("Marketing/Flyer_Tag_der_offenen_Werkstatt.png", "oeffentlich",
     "Flyer nur als Bild (OCR nötig); Straßen nach Personen benannt, nur Telefonnummer", scan=True)
def flyer():
    return [
        ("h", "Tag der offenen Werkstatt"),
        ("h", "Samstag, 3. Oktober 2026, 10 bis 16 Uhr"),
        f"Achental Holzwerkstätten\n{T_STR}, {T_PLZ} {T_ORT}",
        "Wir eröffnen unsere neue Ausstellung in Kufstein und laden Sie herzlich ein. Schauen Sie unseren "
        "Tischlern über die Schulter, riechen Sie frisch gehobelte Zirbe und nehmen Sie Ideen für Ihr "
        "Zuhause mit.",
        "Programm\n10.00 Uhr  Begrüßung und Rundgang durch die Ausstellung\n11.00 Uhr  Vorführung am "
        "CNC-Bearbeitungszentrum\n13.00 Uhr  Drechseln zum Mitmachen für Kinder ab 8 Jahren\n"
        "14.30 Uhr  Vortrag: Küche planen ohne Reue\n15.30 Uhr  Verlosung eines Schneidbretts aus Nussbaum",
        "Für das leibliche Wohl sorgt der Musikverein mit Kaffee, Kuchen und Kiachln.",
        "So finden Sie uns: Von der Autobahn A 12, Ausfahrt Kufstein Süd, der Beschilderung Richtung Zentrum "
        "folgen. Nach der Kreuzung Andreas-Hofer-Straße links in die Salurner Straße. Parkplätze gibt es "
        "bei uns im Hof und am Josef-Egger-Platz gegenüber.",
        f"Fragen? Rufen Sie uns an: {T('05372 61234')}",
        "Eintritt frei. Wir freuen uns auf Sie!",
    ]


@dok("Marketing/Referenzen_Website.txt", "oeffentlich",
     "Text für die Website: Orts-, Produkt- und Hotelnamen, Straßen mit Personennamen, keine Person")
def referenzen():
    return [
        ("h", "Referenzen (Text für die Website, Rubrik Projekte)"),
        "Hotel Kaiserblick, Ellmau\nNeugestaltung von 24 Zimmern und der Zirbenstube. Betten, Schränke und "
        "Wandverkleidungen aus Zirbe und Altholz, Waschtische aus Eiche mit Mineralwerkstoff. Bauzeit acht "
        "Wochen in der Zwischensaison 2025.",
        "Praxisgemeinschaft am Stadtplatz, Traunstein\nEmpfangstheke, Wartebereich und sechs Behandlungsräume. "
        "Fronten in Schichtstoff, Griffleisten aus Eiche. Alle Oberflächen desinfektionsmittelbeständig.",
        "Stadtwerke Achental, Verwaltungsgebäude Hans-Sachs-Straße, Grassau\nAkustikdecken und Wandpaneele aus "
        "Weißtanne für den Sitzungssaal, 180 Quadratmeter, schwer entflammbar ausgerüstet.",
        "Kindergarten St. Martin, Ebbs\nGarderoben, Podeste und eine Spielburg aus Birke Multiplex. "
        "Kanten gerundet, Lack speichel- und schweißecht nach DIN 53160.",
        "Wohnhaus am Wilden Kaiser\nKüche in Eiche geräuchert mit Arbeitsplatte aus Naturstein, Einbauschränke "
        "im ganzen Haus, Treppe mit Stufen aus Esche. Den Namen der Bauherren nennen wir auf deren Wunsch nicht.",
        "Buchhandlung am Ludwig-Thoma-Platz, Prien\nRegalwände bis 3,40 Meter Höhe mit fahrbarer Leiter, "
        "Kassentisch aus Kirschbaum. Beschläge von Nordic Fittings, Beleuchtung in den Fachböden.",
        "Gasthof Zum Alten Zoll, Niederndorf\nNeue Gaststube mit Eckbänken, Tischen und Schank. Die alten "
        "Deckenbalken von 1780 haben wir aufgearbeitet und wieder eingebaut.",
        "Bilder: siehe Ordner Marketing/Fotos_frei. Nur Bilder verwenden, die dort liegen.",
    ]


@dok("Tirol/Oeffnungszeiten_Anfahrt_Kufstein.docx", "oeffentlich",
     "Aushang und Websitetext; Straßen mit Personennamen (Andreas-Hofer-Straße), nur Firmenkontakt")
def anfahrt():
    return [
        ("h", "Ausstellung Kufstein – Öffnungszeiten und Anfahrt"),
        f"Achental Holzwerkstätten, Zweigstelle Tirol\n{T_STR}\n{T_PLZ} {T_ORT}",
        ("t", [
            ["Tag", "Ausstellung", "Werkstatt und Büro"],
            ["Montag bis Donnerstag", "9.00–12.00 und 14.00–17.30 Uhr", "7.00–16.30 Uhr"],
            ["Freitag", "9.00–12.00 Uhr", "7.00–12.00 Uhr"],
            ["Samstag", "nach Vereinbarung", "geschlossen"],
        ]),
        "An österreichischen Feiertagen ist die Zweigstelle geschlossen, auch wenn in Bayern gearbeitet wird. "
        "Zwischen Weihnachten und Heilig Drei König machen wir Betriebsurlaub.",
        "Mit dem Auto: A 12 Inntalautobahn, Ausfahrt Kufstein Süd. Richtung Zentrum, nach 800 Metern an der "
        "Kreuzung Andreas-Hofer-Straße links, dann die zweite Straße rechts. Kundenparkplätze im Hof.",
        "Mit der Bahn: Vom Bahnhof Kufstein sind es zu Fuß 12 Minuten über die Innbrücke und die "
        "Franz-Josef-Platz-Unterführung. Die Stadtbuslinie 2 hält an der Haltestelle Salurner Straße.",
        "Lieferanten fahren bitte über die Einfahrt Feldgasse an die Rampe. Anlieferung nur Montag bis "
        "Donnerstag von 7.00 bis 15.00 Uhr.",
        f"Telefon {T('+43 5372 61234')}, E-Mail {M(T_MAIL)}",
    ]


@dok("Marketing/Unternehmenspraesentation.pptx", "oeffentlich",
     "Präsentation für Kunden und Messen; Namen der Geschäftsführung, Firmenkontakt")
def praesentation():
    return [
        ("Achental Holzwerkstätten", ["Tischlerei und Planungsbüro", "Grassau im Chiemgau · Kufstein in Tirol"]),
        ("Wer wir sind", ["Gegründet 1987 in Grassau", "31 Beschäftigte, davon 6 Lehrlinge",
                          "Zweigstelle Kufstein seit 2019",
                          f"Geschäftsführung: {N(ACHLEITNER)} und {NT(LECHNER)}",
                          f"Leitung Zweigstelle Tirol: {N(EGGER)}, Tischlermeister"]),
        ("Was wir machen", ["Küchen und Einbaumöbel nach Maß", "Innenausbau für Hotels und Gastronomie",
                            "Praxis- und Ladeneinrichtungen", "Innentüren, Treppen, Akustikdecken",
                            "Planung, Visualisierung und Bauleitung aus einer Hand"]),
        ("Wie wir arbeiten", ["Aufmaß mit 3D-Laser, Planung in CAD", "5-Achs-Bearbeitungszentrum, Kantenanlage, "
                              "eigene Lackiererei", "Holz aus Bayern und Tirol, PEFC-zertifiziert",
                              "Eigene Montageteams, keine Subunternehmer"]),
        ("Ausgewählte Projekte", ["Hotel Kaiserblick, Ellmau: 24 Zimmer und Zirbenstube",
                                  "Praxisgemeinschaft am Stadtplatz, Traunstein",
                                  "Sitzungssaal Stadtwerke Achental, Grassau",
                                  "Kindergarten St. Martin, Ebbs"]),
        ("Kontakt", [f"{F_STR}, {F_PLZ} {F_ORT}, Telefon {T(F_TEL)}",
                     f"{T_STR}, {T_PLZ} {T_ORT}, Telefon {T(T_TEL)}",
                     M(F_MAIL), F_WEB]),
    ]


@dok("Personal/Datenschutzhinweise_Bewerber.pdf", "oeffentlich",
     "Redet nur ÜBER Personendaten, Gesundheit und Religion (Art. 13 DSGVO); liegt im Personalordner")
def ds_bewerber():
    return [
        ("h", "Datenschutzhinweise für Bewerberinnen und Bewerber"),
        "Information nach Art. 13 der Datenschutz-Grundverordnung (DSGVO)",
        f"Verantwortlich für die Verarbeitung ist die {FIRMA}, {F_STR}, {F_PLZ} {F_ORT}. Für Bewerbungen "
        f"an die Zweigniederlassung Tirol gilt dasselbe. Fragen zum Datenschutz richten Sie bitte an "
        f"{M('datenschutz@achental-holzwerkstaetten.de')} oder telefonisch an {T('08641 97532-0')}.",
        "Welche Daten wir verarbeiten\nWir verarbeiten die Angaben, die Sie uns mit Ihrer Bewerbung schicken: "
        "Name, Anschrift, Telefonnummer, E-Mail-Adresse, Geburtsdatum, Lebenslauf, Zeugnisse und gegebenenfalls "
        "ein Foto. Angaben zu Gesundheit, Religion, Gewerkschaftszugehörigkeit oder Herkunft brauchen wir für "
        "die Auswahl nicht. Bitte lassen Sie solche Angaben weg.",
        "Zweck und Rechtsgrundlage\nWir verwenden Ihre Daten nur, um über die Begründung eines "
        "Beschäftigungsverhältnisses zu entscheiden (§ 26 BDSG, Art. 6 Abs. 1 lit. b DSGVO). Gehaltsvorstellungen "
        "nehmen wir nur zur Kenntnis, wenn Sie sie von sich aus nennen.",
        "Wer Ihre Daten sieht\nIhre Unterlagen sehen nur die Personalabteilung, die Geschäftsführung und die "
        "Leitung der Abteilung, für die Sie sich bewerben. Wir geben nichts an Dritte weiter.",
        "Wie lange wir speichern\nKommt es nicht zu einer Einstellung, löschen wir Ihre Unterlagen sechs Monate "
        "nach der Absage. Möchten Sie, dass wir Ihre Bewerbung für spätere Stellen aufheben, brauchen wir dafür "
        "Ihre ausdrückliche Einwilligung. Sie können sie jederzeit widerrufen.",
        "Ihre Rechte\nSie können Auskunft, Berichtigung, Löschung und Einschränkung der Verarbeitung verlangen "
        "und sich bei einer Aufsichtsbehörde beschweren. In Bayern ist das das Landesamt für "
        "Datenschutzaufsicht in Ansbach, in Österreich die Datenschutzbehörde in Wien.",
    ]


# ================================================================ intern
@dok("Werkstatt/Arbeitsanweisung_Formatkreissaege.pdf", "intern",
     "Arbeitsanweisung ganz ohne Personendaten; erwähnt Verletzungen nur allgemein")
def aa_saege():
    return [
        ("h", "Arbeitsanweisung AA-07: Formatkreissäge Altendorf F 45"),
        "Geltungsbereich: Zuschnitt Halle 1, Grassau. Stand: 02/2026. Diese Anweisung hängt an der Maschine "
        "und ist Teil der jährlichen Unterweisung.",
        "1. Wer darf an die Maschine\nNur unterwiesene Beschäftigte ab 18 Jahren. Lehrlinge ab 16 Jahren nur "
        "unter Aufsicht eines Gesellen und erst nach bestandenem Maschinenlehrgang TSM 1.",
        "2. Vor dem Einschalten\n- Sägeblatt auf Risse und fehlende Zähne prüfen, Spaltkeil höchstens 8 mm "
        "hinter dem Zahnkranz\n- Schutzhaube auf Werkstückdicke absenken\n- Absaugung einschalten, Schieber "
        "öffnen\n- Schiebestock und Schiebeholz liegen griffbereit",
        "3. Beim Sägen\n- Schmale Werkstücke unter 120 mm nur mit Schiebestock führen\n- Nie über das laufende "
        "Blatt greifen, Abschnitte mit dem Schiebeholz entfernen\n- Verdeckte Schnitte und Einsetzschnitte nur "
        "mit Rückschlagsicherung\n- Keine Handschuhe, keine weiten Ärmel, lange Haare unter die Mütze",
        "4. Nach der Arbeit\nMaschine ausschalten, Stillstand abwarten, Blatt unter den Tisch fahren. "
        "Späne nur mit Handfeger oder Sauger entfernen, nie mit Druckluft.",
        "5. Störungen und Unfälle\nBei Störungen Not-Aus drücken und den Werkstattleiter holen. Reparaturen "
        "macht nur die Instandhaltung. Schnittverletzungen sofort versorgen: Verbandkasten am Meisterbüro, "
        "Ersthelfer laut Aushang. Jeder Unfall wird ins Verbandbuch eingetragen, auch ein kleiner.",
        "6. Lärm und Staub\nAb 85 dB(A) ist Gehörschutz Pflicht, an dieser Maschine also immer. Bei "
        "Buchen- und Eichenstaub zusätzlich Maske FFP2, wenn die Absaugung gestört ist.",
    ]


@dok("Werkstatt/Maschinenwartungsplan_2026.xlsx", "intern",
     "Wartungsplan mit Kürzeln statt Namen und Herstellernamen wie Felder, Weinig, Hans Hundegger")
def wartung():
    k = ["Maschine", "Hersteller / Typ", "Standort", "Intervall", "Letzte Wartung", "Nächste Wartung",
         "Zuständig (Kürzel)", "Bemerkung"]
    return {"Wartung 2026": [k,
        ["Formatkreissäge", "Altendorf F 45", "Grassau Halle 1", "halbjährlich", "12.03.2026", "14.09.2026", "MH", ""],
        ["Kantenanleimmaschine", "Homag Edgeteq S-240", "Grassau Halle 1", "vierteljährlich", "05.08.2026", "04.11.2026", "MH", "Leimbecken gereinigt"],
        ["CNC-Bearbeitungszentrum", "Biesse Rover A 1632", "Grassau Halle 2", "jährlich (Hersteller)", "21.01.2026", "20.01.2027", "extern", "Wartungsvertrag Nr. 44-2071"],
        ["Abrichthobel", "Martin T54", "Grassau Halle 1", "halbjährlich", "12.03.2026", "14.09.2026", "FL", "Messer gewechselt"],
        ["Dickenhobel", "Martin T45", "Grassau Halle 1", "halbjährlich", "12.03.2026", "14.09.2026", "FL", ""],
        ["Breitbandschleifmaschine", "Felder Finish 1352", "Grassau Halle 2", "vierteljährlich", "18.07.2026", "16.10.2026", "TO", "Schleifband K150 nachbestellen"],
        ["Vierseitenhobel", "Weinig Cube Plus", "Grassau Halle 2", "jährlich", "02.02.2026", "01.02.2027", "MH", ""],
        ["Abbundanlage", "Hans Hundegger K2i", "Grassau Halle 3", "jährlich (Hersteller)", "09.04.2026", "08.04.2027", "extern", "nur für Treppenwangen genutzt"],
        ["Absauganlage", "Schuko Vacomat 350", "Grassau außen", "monatlich Sichtprüfung", "01.10.2026", "02.11.2026", "TO", "Funkenlöschanlage geprüft"],
        ["Lackierkabine", "Schuko Colorstar", "Grassau Halle 2", "vierteljährlich", "22.08.2026", "20.11.2026", "extern", "Filtermatten getauscht"],
        ["Formatkreissäge", "Felder K 700 S", "Kufstein", "halbjährlich", "30.04.2026", "30.10.2026", "JE", ""],
        ["Kantenanleimmaschine", "Holz-Her Auriga 1308", "Kufstein", "vierteljährlich", "11.09.2026", "11.12.2026", "SM", ""],
        ["Stapler", "Linde E 16", "Grassau Lager", "jährlich UVV", "15.05.2026", "14.05.2027", "extern", "Prüfplakette vorhanden"],
        ["Kompressor", "Kaeser SX 6", "Grassau Halle 1", "jährlich", "15.05.2026", "14.05.2027", "TO", "Kondensat wöchentlich ablassen"],
    ], "Hinweise": [
        ["Hinweise"],
        ["Kürzel siehe Telefonliste. Externe Wartungen meldet das Büro an."],
        ["Jede Wartung im Maschinenbuch an der Maschine eintragen."],
        ["Elektrische Prüfung ortsveränderlicher Geräte (DGUV V3) läuft getrennt, Liste im Meisterbüro."],
    ]}


@dok("Geschaeftsfuehrung/Protokoll_Teambesprechung_KW41.docx", "intern",
     "Besprechungsnotiz mit Teilnehmernamen; Kundenprojekte nur als Stichwort, keine Anschriften")
def protokoll():
    return [
        ("h", "Protokoll Teambesprechung KW 41"),
        f"Datum: Montag, 5. Oktober 2026, 7.15 bis 8.05 Uhr, Besprechungsraum Grassau\n"
        f"Anwesend: {N(ACHLEITNER)}, {N(LECHNER)}, {N(HUBER)}, {N(MAIER)}, {N(DEMIR)}, {N(OBERMUELLER)}; "
        f"aus Kufstein per Video: {N(EGGER)}\nProtokoll: {N(MAIER)}",
        "1. Rückblick Eröffnung Kufstein\nRund 400 Besucher, 23 Beratungstermine vereinbart. Der Parkplatz hat "
        "nicht gereicht, nächstes Mal mit der Gemeinde wegen der Wiese an der Feldgasse reden. Die Musterküche "
        "in Eiche geräuchert kam am besten an.",
        "2. Auslastung\nWerkstatt Grassau ist bis KW 49 voll. Kufstein hat ab KW 46 Luft. Zwei Küchen aus dem "
        "Chiemgau werden deshalb in Kufstein gebaut und von dort montiert. Die Zeichnungen gehen bis Freitag "
        "hinüber.",
        "3. Hotel Kaiserblick, zweiter Bauabschnitt\nMontagebeginn bleibt der 9. November. Das Zirbenholz ist "
        "geliefert und liegt zum Akklimatisieren in Halle 3. Für die Montage werden zwei Teams gebraucht, "
        "Unterkunft stellt das Hotel.",
        "4. Kantenanleimmaschine\nDer Leimauftrag ist seit der Wartung wieder gleichmäßig. Trotzdem sollen bis "
        "Jahresende zwei Angebote für eine neue Maschine mit Nullfuge eingeholt werden.",
        "5. Lehrlinge\nDas Gesellenstück der Abschlussklasse muss bis 12. Dezember angemeldet sein. "
        "Der Maschinenkurs TSM 2 findet im Januar in Rosenheim statt.",
        "6. Verschiedenes\n- Weihnachtsfeier am 18. Dezember beim Gasthof Zum Alten Zoll\n- Neue "
        "Arbeitskleidung wird in KW 44 anprobiert\n- Die Schulung zum Datenschutz wird im November wiederholt, "
        "Termin folgt",
        ("t", [["Aufgabe", "Wer", "Bis"],
               ["Zeichnungen Küchen an Kufstein", N(DEMIR), "09.10."],
               ["Angebote Kantenanleimmaschine", N(HUBER), "18.12."],
               ["Parkplatz mit Gemeinde klären", N(EGGER), "30.10."],
               ["Unterkunft Hotel bestätigen", N(MAIER), "16.10."]]),
        "Nächste Besprechung: Montag, 19. Oktober, 7.15 Uhr.",
    ]


@dok("Werkstatt/Lagerliste_Plattenmaterial.xlsx", "intern",
     "Lagerliste mit Produkt- und Herstellernamen (Egger, Pfleiderer, Kaindl), keine Personen")
def lager():
    k = ["Art.-Nr.", "Bezeichnung", "Hersteller", "Format mm", "Stärke mm", "Bestand Platten", "Mindestbestand",
         "Lagerplatz", "EK je m²"]
    return {"Platten": [k,
        ["P-1001", "Spanplatte roh P2", "Pfleiderer", "2800 x 2070", 19, 46, 20, "R1-01", 6.85],
        ["P-1004", "Spanplatte roh P2", "Pfleiderer", "2800 x 2070", 25, 18, 10, "R1-02", 8.9],
        ["P-1100", "Dekorspan W1000 ST9 Premiumweiß", "Egger", "2800 x 2070", 19, 62, 30, "R1-04", 11.4],
        ["P-1112", "Dekorspan H1180 ST37 Eiche Halifax natur", "Egger", "2800 x 2070", 19, 14, 10, "R1-05", 17.95],
        ["P-1127", "Dekorspan U702 ST9 Kaschmirgrau", "Egger", "2800 x 2070", 19, 9, 10, "R1-06", 13.2],
        ["P-1203", "MDF roh", "Kaindl", "2800 x 2070", 19, 31, 15, "R2-01", 9.75],
        ["P-1204", "MDF schwarz durchgefärbt", "Kaindl", "2800 x 2070", 19, 6, 5, "R2-02", 21.3],
        ["P-1310", "Multiplex Birke BB/BB", "Koskisen", "2500 x 1250", 18, 22, 10, "R2-05", 34.6],
        ["P-1311", "Multiplex Birke BB/BB", "Koskisen", "2500 x 1250", 24, 8, 6, "R2-06", 45.1],
        ["P-1402", "Dreischichtplatte Fichte AB/B", "Tilly", "5000 x 2050", 19, 12, 8, "R3-01", 28.4],
        ["P-1408", "Dreischichtplatte Zirbe A/B", "Tilly", "4000 x 1250", 20, 7, 6, "R3-02", 96.0],
        ["P-1415", "Dreischichtplatte Eiche", "Tilly", "4000 x 1250", 19, 5, 6, "R3-03", 118.5],
        ["P-1501", "Tischlerplatte Stäbchen Gabun", "Moralt", "2500 x 1720", 19, 11, 6, "R3-05", 31.9],
        ["P-1602", "Schichtstoff 0,8 mm Weiß", "Resopal", "3050 x 1320", 0.8, 40, 20, "R4-01", 9.1],
        ["P-1650", "Mineralwerkstoff Glacier White", "Corian", "3658 x 760", 12, 4, 2, "R4-04", 212.0],
    ], "Furnier": [
        ["Art.-Nr.", "Holzart", "Qualität", "Stärke mm", "Bestand m²", "Lagerplatz"],
        ["F-2001", "Eiche europäisch", "A, schlicht", 0.6, 310, "F1"],
        ["F-2002", "Eiche europäisch", "Astig", 0.9, 120, "F1"],
        ["F-2010", "Nussbaum amerikanisch", "A", 0.6, 85, "F2"],
        ["F-2015", "Kirschbaum europäisch", "A/B", 0.6, 40, "F2"],
        ["F-2020", "Weißtanne", "A, Rift", 0.9, 260, "F3"],
        ["F-2031", "Zirbe", "astig", 0.9, 145, "F3"],
    ]}


@dok("Geschaeftsfuehrung/Info_Tariferhoehung_2027.pdf", "intern",
     "Redet nur ÜBER Lohn (Prozentsätze, Tarifgruppen), nennt kein Entgelt einer Person")
def tarif():
    return [
        ("h", "Information an alle Beschäftigten: Löhne und Gehälter ab 2027"),
        ("rechts", "Grassau, 20. Oktober 2026"),
        "Liebe Kolleginnen und Kollegen,",
        "die Tarifparteien des bayerischen Schreinerhandwerks haben sich geeinigt. Wir übernehmen das Ergebnis "
        "wie in den Vorjahren für alle Beschäftigten in Grassau, auch für die, deren Arbeitsvertrag nicht auf "
        "den Tarif verweist.",
        "Für Grassau gilt:\n- Zum 1. Januar 2027 steigen die Ecklöhne und Gehälter um 3,1 %.\n- Zum 1. Januar "
        "2028 folgt eine weitere Erhöhung um 2,4 %.\n- Die Ausbildungsvergütungen steigen in allen Lehrjahren "
        "um 50 Euro im Monat.\n- Die übertarifliche Zulage bleibt in ihrer Höhe bestehen und wird nicht "
        "angerechnet.",
        "Für Kufstein gilt der österreichische Kollektivvertrag für das holz- und kunststoffverarbeitende "
        "Gewerbe. Dort wird im Frühjahr verhandelt, die Erhöhung wirkt üblicherweise zum 1. Mai. Sobald der "
        "Abschluss vorliegt, informieren wir gesondert. Sonderzahlungen (Urlaubszuschuss und "
        "Weihnachtsremuneration) bleiben unverändert.",
        "Was Sie tun müssen: nichts. Die Lohnbuchhaltung stellt die neuen Sätze mit der Abrechnung für Januar "
        "um. Wer wissen möchte, was das für die eigene Abrechnung bedeutet, kann sich an das Personalbüro "
        "wenden. Über einzelne Löhne sprechen wir wie immer nur unter vier Augen.",
        "Mit dem Leasing von Diensträdern ändert sich nichts. Die Umwandlung wird weiter vom Bruttolohn "
        "berechnet.",
        "Die Geschäftsführung",
    ]


@dok("Personal/Urlaubsplan_2027.xlsx", "intern",
     "Urlaubsplan im Personalordner: Namen (Nachname, Vorname) und Zeiträume, sonst nichts; Zweifelsfall intern")
def urlaub():
    k = ["Name", "Standort", "Anspruch Tage", "Resturlaub 2026", "Winter", "Ostern/Pfingsten", "Sommer", "Herbst",
         "geplant Tage"]
    d = [
        (ACHLEITNER, "Grassau", 30, 4, "02.01.–08.01.", "", "09.08.–27.08.", "", 19),
        (LECHNER, "Grassau", 30, 0, "", "29.03.–02.04.", "26.07.–13.08.", "02.11.–06.11.", 25),
        (HUBER, "Grassau", 30, 6, "02.01.–08.01.", "18.05.–21.05.", "16.08.–03.09.", "", 23),
        (MAIER, "Grassau", 30, 2, "", "29.03.–09.04.", "30.08.–10.09.", "", 20),
        (WIMMER, "Grassau", 30, 1, "15.02.–19.02.", "", "02.08.–20.08.", "27.10.–29.10.", 23),
        (DEMIR, "Grassau", 28, 0, "", "", "05.07.–23.07.", "", 15),
        (LINDNER, "Grassau", 28, 3, "02.01.–08.01.", "", "13.09.–24.09.", "", 15),
        (OBERMUELLER, "Grassau", 30, 0, "", "18.05.–21.05.", "02.08.–20.08.", "", 19),
        (SCHMID, "Grassau", 25, 0, "15.02.–19.02. (Faschingsferien)", "", "02.08.–13.08.", "", 15),
        (EGGER, "Kufstein", 25, 2, "", "", "19.07.–06.08.", "25.10.–29.10.", 20),
        (THALER, "Kufstein", 25, 0, "08.02.–12.02.", "", "23.08.–03.09.", "", 15),
        (MAIR, "Kufstein", 25, 5, "", "29.03.–02.04.", "09.08.–20.08.", "", 15),
        (JOVANOVIC, "Kufstein", 25, 0, "", "", "05.07.–16.07.", "", 10),
    ]
    return {"Urlaub 2027": [k] + [[NK(p)] + list(r) for p, *r in d], "Regeln": [
        ["Regeln zur Urlaubsplanung"],
        ["Betriebsurlaub: 24.12.2026 bis 06.01.2027 (Kufstein) bzw. bis 01.01.2027 (Grassau)."],
        ["In der Montage dürfen höchstens zwei Leute je Standort gleichzeitig fehlen."],
        ["Urlaub in den Schulferien haben zuerst Beschäftigte mit schulpflichtigen Kindern."],
        ["Anträge bis 31.01.2027 im Personalbüro abgeben, danach gilt: wer zuerst kommt."],
    ]}


@dok("Einkauf/Lieferantenliste.xlsx", "intern",
     "Firmen mit Personennamen, Firmenanschriften, Postfach, Ansprechpartner; keine Wohnanschrift. "
     "Zweifelsfall intern/vertraulich (keine Konditionen enthalten)")
def lieferanten():
    k = ["Lieferant", "Warengruppe", "Straße / Postfach", "PLZ", "Ort", "Land", "Ansprechpartner", "Telefon",
         "E-Mail", "Kunden-Nr. bei Lieferant"]
    return {"Lieferanten": [k,
        ["Holz Reiter GmbH", "Schnittholz, Platten", "Industriestr. 9", "83301", "Traunreut", "DE", N(REITER), T(REITER.tel), M(REITER.mail), "10482"],
        ["Beschläge Kaltenbrunner KG", "Beschläge, Schrauben", "Postfach 12 40", "83004", "Rosenheim", "DE", N(RIEDL), T(RIEDL.tel), M(RIEDL.mail), "K-20771"],
        ["Lackfabrik Dr. Stöckl & Söhne GmbH", "Lacke, Öle, Beizen", "Dr.-Konrad-Stöckl-Str. 2", "85748", "Garching b. München", "DE", NT(STOECKL), T(STOECKL.tel), M(STOECKL.mail), "301-5582"],
        ["Furnierwerk Inntal GmbH", "Furniere", "Gewerbepark Süd 7", "6130", "Schwaz", "AT", "Verkauf Innendienst", T("+43 5242 555 31"), M("verkauf@furnierwerk-inntal.at"), "AH-118"],
        ["Glaserei Moosbrugger GmbH", "Glas, Spiegel", "Peter-Mayr-Straße 14", "6020", "Innsbruck", "AT", N(GRUBER), T(GRUBER.tel), M(GRUBER.mail), "4471"],
        ["Nordic Fittings AB", "Auszüge, Scharniere", "Verkstadsgatan 14", "553 05", "Jönköping", "SE", N(LINDQVIST), T(LINDQVIST.tel), M(LINDQVIST.mail), "DE-00918"],
        ["Naturstein Wolfgang Hallweger e.K.", "Arbeitsplatten Stein", "Am Steinbruch 1", "83376", "Truchtlaching", "DE", "Büro", T("08667 5552-0"), M("info@hallweger-stein.de"), "–"],
        ["Schleifmittel Süd GmbH & Co. KG", "Schleifbänder, Vlies", "Carl-Benz-Ring 22", "84478", "Waldkraiburg", "DE", "Bestellannahme", T("08638 55540"), M("bestellung@schleifmittel-sued.de"), "77120"],
        ["Tiroler Zirbenholz Sägewerk Franz Kogler", "Zirbe, Lärche", "Sägewerkstraße 3", "6534", "Serfaus", "AT", "Sägewerk", T("+43 5476 555 08"), M("holz@kogler-zirbe.at"), "–"],
        ["Elektrogroßhandel Chiemgau eG", "Leuchten, Elektromaterial", "Otto-Hahn-Str. 5", "83278", "Traunstein", "DE", "Zentrale", T("0861 5559-0"), M("zentrale@eg-chiemgau.de"), "200381"],
        ["Maschinen Lorenz Stadlhuber GmbH", "Maschinen, Service", "Münchener Str. 120", "83022", "Rosenheim", "DE", "Service-Hotline", T("08031 55588-55"), M("service@stadlhuber-maschinen.de"), "S-0457"],
        ["Verpackung & Versand Alpenland", "Kartonagen, Folie", "Postfach 55", "6300", "Wörgl", "AT", "–", T("+43 5332 555 60"), M("office@alpenland-verpackung.at"), "–"],
    ]}


@dok("Werkstatt/Baustellenliste_KW42.pdf", "intern",
     "Baustellenadressen (Hotel, Gemeinde, Praxis, Stadtwerke) sind keine Wohnanschriften; Bauleiter mit Diensthandy")
def baustellen():
    return [
        ("h", "Baustellenliste KW 42 (12.–16. Oktober 2026)"),
        "Abfahrt Grassau 6.30 Uhr, Abfahrt Kufstein 6.45 Uhr. Änderungen nur über das Büro.",
        ("t", [
            ["Baustelle", "Anschrift der Baustelle", "Arbeiten", "Team / Bauleiter", "Tage"],
            ["Hotel Kaiserblick", "Kaiserbergstraße 1, 6352 Ellmau", "Aufmaß 2. Bauabschnitt, Musterzimmer",
             f"{N(EGGER)}, {T('+43 664 5550 431')}", "Mo–Di"],
            ["Stadtwerke Achental, Sitzungssaal", "Hans-Sachs-Straße 12, 83224 Grassau",
             "Wandpaneele Nachbesserung Fuge Achse C", f"{N(OBERMUELLER)}, {T('0171 5550118')}", "Mo"],
            ["Praxisgemeinschaft am Stadtplatz", "Stadtplatz 18, 83278 Traunstein, 2. OG",
             "Empfangstheke Montage, Anschluss Elektro durch Fremdfirma", f"{N(OBERMUELLER)}, {T('0171 5550118')}",
             "Di–Do"],
            ["Kindergarten St. Martin", "Kirchplatz 4, 6341 Ebbs", "Garderoben montieren, Spielburg aufstellen",
             f"{N(MAIR)}, {T('+43 664 5550 437')}", "Mi–Fr"],
            ["Buchhandlung am Ludwig-Thoma-Platz", "Ludwig-Thoma-Platz 3, 83209 Prien a. Chiemsee",
             "Regalwand Ergänzung, Leiterschiene", f"{N(LINDNER)}, {T('0171 5550121')}", "Do"],
            ["Gasthof Zum Alten Zoll", "Zollstraße 2, 6342 Niederndorf", "Schank liefern und einbauen",
             f"{N(MAIR)}, {T('+43 664 5550 437')}", "Mo–Di"],
            ["Gemeindeamt Schleching", "Schulstraße 4, 83259 Schleching", "Akustikdecke Trauungszimmer",
             f"{N(LINDNER)}, {T('0171 5550121')}", "Mo–Mi"],
        ]),
        "Hinweise\n- Ellmau: Anmeldung an der Rezeption, Parken nur im Wirtschaftshof.\n- Traunstein: Aufzug "
        "darf für Material benutzt werden, Schutzmatten liegen im Bus 2.\n- Ebbs: Montage nur bis 12 Uhr "
        "möglich, danach ist der Kindergarten wieder in Betrieb.\n- Prien: Ladezone vor dem Haus nur bis 10 Uhr.",
        "Material und Werkzeug bis Freitag der Vorwoche auf den Kommissionierwagen. Fehlteile sofort ans Büro "
        "melden, nicht erst auf der Baustelle.",
    ]


@dok("Geschaeftsfuehrung/Notiz_Schulung_Datenschutz.txt", "intern",
     "Mitschrift einer Schulung: redet über Gehalt, Krankheit, Passwörter, Religion, enthält aber nichts davon")
def ds_schulung():
    return [
        "Mitschrift Schulung Datenschutz, 23.09.2026, 13.30-15.00 Uhr, Besprechungsraum\n"
        "(für alle, die nicht dabei waren - bitte lesen)",
        "1. Was sind personenbezogene Daten?\nAlles, was sich auf einen bestimmten Menschen bezieht: Name, "
        "Wohnanschrift, Telefonnummer, Geburtsdatum, Bankverbindung, aber auch ein Foto von der Baustelle, auf "
        "dem der Kunde zu sehen ist. Firmenanschriften gehören nicht dazu, der Ansprechpartner bei der Firma "
        "aber schon.",
        "2. Besonders heikle Daten\nGesundheit (Krankmeldungen, Atteste, Schwerbehinderung), Religion (steht "
        "wegen der Kirchensteuer auf der Lohnabrechnung), Gewerkschaft, dazu alles rund um Lohn und Gehalt. "
        "Solche Unterlagen gehören nur ins Personalbüro und in den verschlossenen Schrank. Nicht auf den "
        "Kopierer legen und vergessen!",
        "3. Typische Fehler bei uns\n- Lieferschein mit Kundenadresse liegt offen im Bus\n- Kundenliste als "
        "Excel per Mail an die private Adresse geschickt, um daheim weiterzuarbeiten\n- Passwort klebt am "
        "Bildschirm\n- Lebenslauf eines Bewerbers bleibt nach dem Gespräch im Besprechungsraum liegen\n"
        "- Fotos von Kundenwohnungen in der privaten Chatgruppe",
        "4. Was tun?\n- Kundendaten nur im Laufwerk Kunden speichern, nicht auf dem Desktop\n- Unterlagen mit "
        "Namen und Adressen in die blaue Tonne (wird geschreddert), nicht ins Altpapier\n- Passwörter nur im "
        "Passwortprogramm, nie in einer Textdatei oder Tabelle\n- Wer eine Krankmeldung bekommt, gibt sie "
        "ungelesen ans Personalbüro weiter\n- Bei Verlust von Handy, Laptop oder Ordner sofort die "
        "Geschäftsführung anrufen, auch am Wochenende. Eine Datenpanne muss innerhalb von 72 Stunden gemeldet "
        "werden.",
        "5. Fragen aus der Runde\nDürfen wir Geburtstage im Kalender eintragen? Ja, wenn die Person einverstanden "
        "ist. Dürfen Monteure die Telefonnummer des Kunden im Diensthandy haben? Ja, das gehört zum Auftrag. "
        "Nach Abschluss wieder löschen.",
        "Unterlagen der Referentin liegen im Laufwerk Allgemein unter Schulungen. Wiederholung im November.",
    ]


@dok("Werkstatt/Brandschutzordnung_Teil_B.pdf", "intern",
     "Betriebsunterlage ohne Personendaten; Sammelplatz und Ortsangaben, keine Telefonnummer")
def brandschutz():
    return [
        ("h", "Brandschutzordnung Teil B nach DIN 14096"),
        "Für alle Beschäftigten am Standort Grassau, Gewerbestraße 14. Stand: Juli 2026",
        "Brandverhütung\nIn allen Hallen und im Lager ist Rauchen verboten. Geraucht wird nur am Unterstand "
        "neben dem Fahrradständer. Holzstaub ist brennbar und in der richtigen Mischung explosionsfähig. "
        "Deshalb: Maschinen und Böden täglich absaugen, nicht abblasen. Ölgetränkte Lappen können sich selbst "
        "entzünden und gehören ausgebreitet in den roten Metallbehälter mit Deckel vor der Lackiererei.",
        "Brand- und Rauchausbreitung\nBrandschutztüren zwischen Halle 1, Halle 2 und Lackiererei nicht "
        "verkeilen. Die Türen schließen bei Rauch von selbst und dürfen nicht verstellt werden.",
        "Flucht- und Rettungswege\nGänge zwischen den Maschinen mindestens 1,20 Meter frei halten. "
        "Plattenwagen nicht vor Notausgängen abstellen, auch nicht kurz.",
        "Melde- und Löscheinrichtungen\nHandfeuermelder hängen an jedem Hallenausgang. Feuerlöscher: Schaum in "
        "den Hallen, CO2 an der CNC und im Serverraum. Die Funkenlöschanlage der Absaugung löst selbsttätig aus.",
        "Verhalten im Brandfall\n1. Ruhe bewahren.\n2. Brand melden: Handfeuermelder drücken, Notruf der "
        "Feuerwehr wählen.\n3. In Sicherheit bringen: Maschinen über Not-Aus abschalten, gefährdete Personen "
        "warnen, Hilflose mitnehmen, Türen schließen.\n4. Sammelplatz aufsuchen: Parkplatz an der Einfahrt "
        "Gewerbestraße, beim Fahnenmast. Dort zählt der Werkstattleiter durch.\n5. Löschversuch nur ohne "
        "Eigengefährdung.",
        "Besondere Verhaltensregeln\nLackiererei: Bei Alarm Zuluft abschalten, Gebinde schließen. Nach einem "
        "Brand die Halle erst betreten, wenn die Feuerwehr sie freigibt.",
    ]


@dok("Personal/Leitfaden_Krankmeldung.docx", "intern",
     "Redet nur über Krankheit (Ablauf der Krankmeldung), keine Gesundheitsangabe zu einer Person; im Personalordner")
def leitfaden_krank():
    return [
        ("h", "Krank – was tun? Leitfaden für alle Beschäftigten"),
        "Stand: März 2026. Gilt für Grassau und Kufstein, Unterschiede sind gekennzeichnet.",
        f"1. Sofort Bescheid geben\nWer krank ist, meldet sich am ersten Tag vor Arbeitsbeginn, spätestens um "
        f"7.00 Uhr, telefonisch im Büro: Grassau {T('08641 97532-12')}, Kufstein {T('05372 61234-10')}. "
        f"Wenn niemand abhebt, bitte auf den Anrufbeantworter sprechen oder eine E-Mail an "
        f"{M('personal@achental-holzwerkstaetten.de')} schicken. Eine Nachricht an Kollegen reicht nicht.",
        "2. Was wir wissen müssen\nNur zwei Dinge: dass Sie nicht kommen und wie lange es voraussichtlich "
        "dauert. Woran Sie erkrankt sind, geht uns nichts an und muss niemand sagen. Ausnahme: Arbeitsunfall "
        "oder Wegeunfall, den müssen wir der Berufsgenossenschaft bzw. der AUVA melden.",
        "3. Ärztliche Bescheinigung\nDeutschland: Ab dem vierten Kalendertag brauchen wir die ärztliche "
        "Feststellung. Die Praxis übermittelt die Arbeitsunfähigkeit elektronisch an die Krankenkasse, wir "
        "rufen sie dort ab. Sie müssen uns nur sagen, dass Sie beim Arzt waren und bis wann Sie "
        "krankgeschrieben sind.\nÖsterreich: Die Krankenstandsbestätigung bitte ab dem ersten Tag vorlegen, "
        "wenn wir sie verlangen, sonst ab dem vierten. Die ÖGK meldet Beginn und Ende elektronisch.",
        "4. Lohnfortzahlung\nIn Deutschland zahlen wir bis zu sechs Wochen den Lohn weiter, danach gibt es "
        "Krankengeld von der Kasse. In Österreich richtet sich die Dauer der Entgeltfortzahlung nach den "
        "Dienstjahren.",
        "5. Krank im Urlaub\nTage mit ärztlicher Bescheinigung werden nicht auf den Urlaub angerechnet. "
        "Bitte auch aus dem Urlaub sofort melden.",
        "6. Zurück nach längerer Krankheit\nWer innerhalb eines Jahres länger als sechs Wochen krank war, "
        "bekommt von uns ein Angebot für ein Gespräch zur Wiedereingliederung (BEM). Die Teilnahme ist "
        "freiwillig. Was dort besprochen wird, bleibt im Personalbüro.",
    ]


@dok("Geschaeftsfuehrung/Unterweisung_Arbeitssicherheit_2026.pptx", "intern",
     "Schulungsfolien ohne Personendaten; Unfallzahlen nur als Statistik")
def folien_sicherheit():
    return [
        ("Jährliche Unterweisung Arbeitssicherheit 2026", ["Achental Holzwerkstätten", "Grassau und Kufstein"]),
        ("Unfälle im Betrieb 2025", ["7 meldepflichtige Unfälle, davon 4 auf Montage", "Häufigste Ursache: "
                                     "Schnitt an Hand und Fingern", "2 Wegeunfälle im Winter",
                                     "Kein Unfall an der Formatkreissäge seit 2022",
                                     "Ziel 2026: höchstens 4 meldepflichtige Unfälle"]),
        ("Maschinen", ["Schutzhauben benutzen, auch für den einen schnellen Schnitt",
                       "Schiebestock unter 120 mm Breite", "Keine Handschuhe an drehenden Werkzeugen",
                       "Störung: Not-Aus, dann Werkstattleiter", "Lehrlinge nur mit Maschinenkurs"]),
        ("Montage und Baustelle", ["Leitern prüfen, Podestleiter statt Anlegeleiter",
                                   "Sicherheitsschuhe S3 und Schnittschutzhandschuhe beim Tragen von Platten",
                                   "Lasten über 25 kg zu zweit oder mit Tragehilfe",
                                   "Ladungssicherung: Zurrgurte, Antirutschmatten, Trennwand"]),
        ("Gefahrstoffe", ["Lacke und Härter nur in der Lackiererei mit laufender Abluft",
                          "Sicherheitsdatenblätter im Ordner an der Tür", "Ölgetränkte Lappen in den roten Behälter",
                          "Hautschutzplan am Waschbecken beachten"]),
        ("Lärm, Staub, Ergonomie", ["Gehörschutz ab 85 dB(A)", "Absaugung immer einschalten",
                                    "Hubtisch nutzen, Arbeitshöhe einstellen", "Vorsorge G 20 und G 44 alle drei Jahre"]),
        ("Erste Hilfe und Brandschutz", ["Verbandkästen: Meisterbüro, Halle 2, jeder Bus",
                                         "Ersthelfer laut Aushang", "Sammelplatz Grassau: Parkplatz am Fahnenmast",
                                         "Sammelplatz Kufstein: Hof an der Feldgasse"]),
    ]


@dok("Scans/scan_0007.pdf", "intern",
     "Gescannter Aushang zum Betriebsausflug: Name und Handynummer des Organisators, nichtssagender Dateiname", scan=True)
def aushang():
    return [
        ("h", "Betriebsausflug 2026"),
        "Liebe Kolleginnen und Kollegen aus Grassau und Kufstein,",
        "heuer geht es am Freitag, 26. Juni, gemeinsam auf die Kampenwand. Die Werkstatt bleibt an diesem Tag "
        "an beiden Standorten geschlossen.",
        "Ablauf\n8.00 Uhr   Treffpunkt Talstation Kampenwandbahn in Aschau\n8.30 Uhr   Auffahrt, danach "
        "Wanderung zur Steinlingalm (etwa 40 Minuten, feste Schuhe!)\n12.00 Uhr  Mittagessen auf der Alm, "
        "die Firma lädt ein\n14.30 Uhr  Abstieg oder Talfahrt\n16.00 Uhr  Ausklang im Biergarten in Aschau",
        "Die Kufsteiner fahren mit dem Firmenbus, Abfahrt 7.00 Uhr an der Salurner Straße. Wer aus Grassau "
        "eine Mitfahrgelegenheit braucht, trägt sich bitte in die Liste am Meisterbüro ein.",
        "Bei Regen fahren wir stattdessen ins Holztechnische Museum nach Rosenheim und gehen danach zum Kegeln.",
        f"Anmeldung bis 12. Juni bei {N(LINDNER)}, am besten per Nachricht an {T('0160 55501877')}. "
        "Bitte dazuschreiben, ob vegetarisch gewünscht wird.",
        "Partnerinnen, Partner und Kinder sind herzlich eingeladen. Die Bergbahn zahlt die Firma für alle.",
        "Auf einen schönen Tag!",
    ]


@dok("Einkauf/CNC_Handover_Notes_Service.pdf", "intern",
     "Englische Lieferantenunterlage (Wartungshinweise), ohne Personendaten")
def cnc_notes():
    return [
        ("h", "Handover notes after annual service – Rover A 1632"),
        "Customer: Achental Holzwerkstaetten GmbH, Gewerbestrasse 14, 83224 Grassau, Germany\n"
        "Machine no. 1000028817 · Service order SO-2026-00412 · Date of service: 21 January 2026",
        "Work carried out\n- Lubrication of all linear guides and ball screws on X, Y and Z axes\n- Replacement "
        "of vacuum pump filter and inspection of vanes (wear 30 %, replacement recommended at next service)\n"
        "- Spindle run-in programme and vibration measurement: 0.8 mm/s, within tolerance\n- Calibration of "
        "tool length sensor and C axis reference\n- Software update to bSolid 4.2, backup of machine data on "
        "customer USB stick",
        "Findings\nThe suction cups of table 3 are worn and no longer hold narrow parts safely. Six cups "
        "132 x 54 mm should be replaced. The safety mat at the right loading area reacts with a delay; "
        "the connector was cleaned and the function is OK now, please observe.",
        "Recommendations for the operator\n1. Check the oil level of the central lubrication every Monday.\n"
        "2. Drain the condensate from the air service unit weekly.\n3. Clean the tool holders and the spindle "
        "cone with the felt cleaner only, never with compressed air.\n4. Run the warm-up programme when the "
        "hall temperature is below 12 °C.\n5. Do not change the parameter set P0420–P0460 without consulting "
        "our hotline.",
        "Next service due: January 2027 or at 2,000 spindle hours, whichever comes first. Current counter: "
        "11,460 h.",
        "This report was explained to the workshop manager on site and a copy was left at the machine.",
    ]


@dok("Sonstiges/Hans-Sachs-Strasse_Aufmass.txt", "intern",
     "Aufmaßnotiz: Straßennamen, die wie Personen aussehen (Hans-Sachs-Straße, Franz-Xaver-Gabelsberger-Weg), keine Person")
def aufmass_hs():
    return [
        "AUFMASS Sitzungssaal Stadtwerke, Hans-Sachs-Straße 12, Grassau\n07.10.2026, Nachbesserung + Erweiterung",
        "Zugang über Hintereingang Franz-Xaver-Gabelsberger-Weg, Schlüssel beim Hausmeister im EG holen "
        "(nur vormittags da). Aufzug bis 1. OG, dann halbe Treppe.",
        "Wand Achse C (Fensterseite)\n- Länge 11,84 m, Höhe 3,02 m links / 3,00 m rechts (Boden fällt 2 cm)\n"
        "- 3 Fenster je 1,76 x 1,48 m, Brüstung 0,92 m\n- Paneelraster 600 mm, Fuge bei Paneel 7 auf 8 klafft "
        "4 mm -> Unterkonstruktion nachsetzen",
        "Wand Achse A (Türseite)\n- Länge 11,80 m\n- Doppeltür 1,90 x 2,20 m mittig, T30-RS, Zarge bleibt\n"
        "- neue Paneele Weißtanne Rift, B1, wie Bestand, 14 Stück 600 x 2980 + 2 Passstücke",
        "Decke\n- Akustiksegel 6 Stück 2400 x 1200, abgehängt 25 cm\n- Segel 4 hängt 8 mm durch, "
        "Seilhalter nachstellen",
        "Sonstiges\n- Steckdosen in Achse A auf 30 cm OKFF, 5 Stück, Ausschnitte 68 mm\n- Heizkörpernischen "
        "bleiben offen, Gitter Eiche liefert Bauherr\n- Lieferung nur über Albrecht-Dürer-Platz anfahren, "
        "Hans-Sachs-Straße ist Einbahn\n- Material: 14 Paneele, 2 Passstücke, 30 lfm UK-Latte 30/50, "
        "Klammern, Kleber",
        "Montage geplant KW 46, 2 Mann, 2 Tage.",
    ]


@dok("Geschaeftsfuehrung/Telefonliste_intern.pdf", "intern",
     "Interne Telefonliste: Namen, Durchwahlen, Diensthandys, E-Mail; keine privaten Anschriften")
def telefonliste():
    z = [["Name", "Funktion", "Standort", "Durchwahl", "Diensthandy", "E-Mail", "Kürzel"]]
    d = [(ACHLEITNER, "Geschäftsführung", "Grassau", "-11", "0171 5550101", "GA"),
         (LECHNER, "Geschäftsführung, Planung", "Grassau", "-15", "0171 5550102", "VL"),
         (WIMMER, "Personal", "Grassau", "-12", "", "PW"),
         (MAIER, "Buchhaltung, Büro", "Grassau", "-13", "", "SM"),
         (DEMIR, "Planung, Presse", "Grassau", "-17", "0171 5550117", "AD"),
         (HUBER, "Werkstattleitung", "Grassau", "-20", "0171 5550120", "MH"),
         (LINDNER, "Werkstatt, Montage", "Grassau", "-21", "0171 5550121", "FL"),
         (OBERMUELLER, "Montage", "Grassau", "", "0171 5550118", "TO"),
         (EGGER, "Leitung Zweigstelle", "Kufstein", "-11", "+43 664 5550 431", "JE"),
         (THALER, "Planung", "Kufstein", "-12", "+43 664 5550 433", "MT"),
         (JOVANOVIC, "Büro", "Kufstein", "-10", "", "KJ"),
         (MAIR, "Montage", "Kufstein", "", "+43 664 5550 437", "SM2")]
    for p, fu, ort, dw, handy, kz in d:
        mail = f"{p.vor[0].lower()}.{p.nach.lower()}".replace("ü", "ue").replace("ć", "c").replace("ş", "s")
        z.append([N(p), fu, ort, dw, T(handy) if handy else "", M(mail + "@achental-holzwerkstaetten.de"), kz])
    return [
        ("h", "Telefonliste intern"),
        f"Zentrale Grassau {T('08641 97532-0')} · Zentrale Kufstein {T('05372 61234')} · Stand 01.10.2026",
        ("t", z),
        "Durchwahlen gelten jeweils für die Zentrale des Standorts. Zwischen den Standorten: 8 vorwählen.",
        "Störung Telefonanlage oder Netzwerk: Systemhaus anrufen, Nummer steht am Serverschrank. "
        "Die Liste ist nur für den internen Gebrauch und wird nicht an Kunden oder Lieferanten gegeben.",
    ]
