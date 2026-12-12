"""Die 80 Testfragen: (Frage, erwartete Datei relativ zum Korpus, Art).

``wortgleich``: wichtige Suchwörter stehen wörtlich im Zieldokument.
``umschrieben``: die Inhaltswörter der Frage kommen im Zieldokument nicht vor,
auch nicht als Wortanfang (geprüft von ``korpus_pruefen.py``).
"""
ER = "Buchhaltung/Eingangsrechnungen/2024/"
AR = "Buchhaltung/Ausgangsrechnungen/2024/"
POST = "Scans/Posteingang/"
HANDY = "Scans/Handy/"
V = "Verträge/"
K = "Kunden/"
O = "Organisation/"
PB = "Projekte/Wohnanlage_Birkenweg/"
PK = "Projekte/Kindergarten_Oberweidach/"
W, U = "wortgleich", "umschrieben"

FRAGEN = [
    # --- Text-PDFs ----------------------------------------------------------
    ("Rechnung Elektro Brandner März 2024 Mantelleitung", ER + "RE-2024-03187_Elektro_Brandner.pdf", W),
    ("Was haben die zwei Ladestationen für E-Autos im Einkauf gekostet?", ER + "Rechnung_240611.pdf", U),
    ("Rechnung 58211 Wand-WC Duschwanne Waschtisch", ER + "Ortner_Pichl_2024-02.pdf", W),
    ("Was hat der Produzent für den Transport der Heizmaschine zur Kita verlangt?", ER + "doc03394.pdf", U),
    ("Rechnung Rohrwerk Steyrtal Kupferrohr Pressfitting März 2024", ER + "doc03412.pdf", W),
    ("Wie viel haben die Leute mit dem renovierten Badezimmer am Ende noch zu zahlen?", AR + "AR-2024-0112_Wiesinger.pdf", U),
    ("1. Teilrechnung Küchenlüftung 60 % der Auftragssumme", AR + "AR-2024-0147.pdf", W),
    ("Kündigungsfrist Mietvertrag Lagerhalle Halle 3", V + "Mietvertrag_Lager_Halle3.pdf", W),
    ("Ist uns Neonreklame vorne am Gebäude erlaubt, und wie groß maximal?", V + "Mietvertrag_Buero_Gewerbepark14.pdf", U),
    ("Wann läuft der Leasingvertrag für den Transporter aus?", V + "Leasingvertrag_Transporter.pdf", W),
    ("Wie viele Kilometer darf der Chef mit seinem Stromer jährlich abspulen?", V + "Leasing_2.pdf", U),
    ("Wie rasch müssen wir im Winter bei den Mehrparteienhäusern auftauchen, wenn alles kalt ist?", V + "Wartungsvertrag_Heimstatt_Traun.pdf", U),
    ("Brightquill licence agreement non-renewal notice 60 days", V + "Software_Licence_Agreement.pdf", W),
    ("Wie hoch ist der Bruttolohn im Arbeitsvertrag von Lukas Reisinger?", "Personal/Arbeitsvertrag_Reisinger_Lukas.pdf", W),
    ("Wie oft darf die Halbtagskraft vom Sekretariat ihren Job von daheim erledigen?", "Personal/doc00655.pdf", U),
    ("Betriebshaftpflicht Versicherungssumme Tätigkeitsschäden Selbstbehalt", "Versicherungen/Polizze_Betriebshaftpflicht.pdf", W),
    ("Wie hoch ist derzeit unsere Eigenbeteiligung, wenn eines der Autos einen Blechschaden hat?", "Versicherungen/doc03401.pdf", U),
    ("Versicherungssumme Waren und Vorräte Einbruchdiebstahl Polizze IN-5512-730096", "Versicherungen/Polizze_Lager_Inhalt.pdf", W),
    ("Wie viele Gasbehälter dürfen wir laut Amt höchstens aufbewahren?", "Behörden/Bescheid_Betriebsanlage.pdf", U),
    ("Wann soll im Wirtshaus die Entlüftung der Kochstelle montiert werden?", K + "Gasthof_Kreuzmayr/A-2024-058.pdf", U),
    ("Protokoll 7. Baubesprechung Druckprobe Trinkwasserleitungen Haus B", PB + "Baubesprechung_07_Protokoll.pdf", W),
    ("Bis wann müssen wir in der Kita für Fehler geradestehen?", PK + "Abnahmeprotokoll.pdf", U),

    # --- Gescannte PDFs -----------------------------------------------------
    ("Rechnung Flachheizkörper Typ 22 Thermostatventil-Set Ortner & Pichl", POST + "scan_20240312_0007.pdf", W),
    ("Was haben wir im Frühjahr für Blätter und Kartuschen im Schreibwarenladen ausgegeben?", POST + "scan_20240419_0002.pdf", U),
    ("Rechnung Edelstahlrohr 35 x 1,5 mm Absperrkugelhahn DN 32", POST + "scan_20240503_0011.pdf", W),
    ("Was hat die Reparatur am Lieferwagen im Sommer gekostet?", POST + "scan_20240822_0004.pdf", U),
    ("Gutschrift Thermovent Pufferspeicher undichte Schweißnaht", POST + "scan_20241004_0001.pdf", W),
    ("Wie viel mussten wir bei der Elektrizität für 2023 drauflegen?", POST + "scan_20240115_0003.pdf", U),
    ("Schadennummer S-24-018823", POST + "scan_20240207_0009.pdf", W),
    ("Welcher Händler will uns nichts mehr schicken, solange wir säumig sind?", POST + "scan_20240628_0005.pdf", U),
    ("field safety notice circulation pumps capacitor overheat serial numbers", POST + "scan_20241118_0008.pdf", W),
    ("Wann steht bei uns der große E-Check durch den Gutachter wieder an?", POST + "scan_20240529_0010.pdf", U),
    ("Kriegen wir was geliehen, wenn der Hubwagen tagelang kaputt ist?", V + "Wartungsvertrag_Gabelstapler_unterschrieben.pdf", U),
    ("Wann hat unser Azubi ausgelernt?", "Personal/doc00871.pdf", U),
    ("Wohin wechselt der Kollege, der bei uns aufhört?", "Personal/doc00902.pdf", U),
    ("Um wie viel Prozent wird die Autoversicherung 2025 teurer?", "Versicherungen/scan_0044.pdf", U),
    ("Auftragsbestätigung AB-2024-077 Montagetermin Backofen", K + "Baeckerei_Holzinger/scan_auftrag.pdf", W),
    ("Wer hat sich beklagt, dass die Kühlung nass macht und Krach verursacht?", K + "Zahnarztpraxis_Aigner/doc01127.pdf", U),
    ("Regiebericht Kernbohrungen Stahlbetondecke Haus C", PB + "scan_20240716_0003.pdf", W),
    ("Was kostet uns jeder Tag Verspätung in der Kita?", PK + "Auftragsschreiben_Gemeinde.pdf", U),
    ("Lieferschein 771204 Rückstand Zirkulationspumpe", POST + "fax_0001.pdf", W),
    ("Wie tief dürfen wir bei der Hausbank ins Minus gehen?", POST + "scan_20230922_0001.pdf", U),
    ("Garantieurkunde Schraubenkompressor 4.000 Betriebsstunden", "Scans/Alt/kopie_alt_17.pdf", W),
    ("Wie lange hängen wir noch am Provider für unsere Datenleitung?", POST + "scan_20241202_0003.pdf", U),

    # --- Handyfotos ---------------------------------------------------------
    ("Welcher unserer Wagen wurde beim Rasen geblitzt und was kostet das?", HANDY + "IMG_4471.jpg", U),
    ("Lieferschein LS-88213", HANDY + "IMG_4502.jpg", W),
    ("Wann kommt der Kaminkehrer zu uns?", HANDY + "IMG_4688.jpg", U),
    ("Fassadensanierung Gerüst Parkplätze 1 bis 4 gesperrt", HANDY + "IMG_5013.jpg", W),
    ("Welcher Monteur hat heuer den Schein für den Umgang mit Kühlgasen gemacht?", HANDY + "IMG_5120.jpg", U),
    ("Wie kommen Laster zu uns, solange vorne gebaggert wird?", HANDY + "IMG_5177.png", U),
    ("An welchem Wochentag kommt künftig die Müllabfuhr?", HANDY + "IMG_5302.jpg", U),
    ("Unfallbericht Poller Stoßstange Rücklicht", HANDY + "Foto 12.03.24, 08 14 22.jpg", W),

    # --- Office-Dateien -----------------------------------------------------
    ("Was wurde mit dem Wirt ausgemacht, wie er seine Schulden abstottern darf?", K + "Gasthof_Kreuzmayr/Dokument1.docx", U),
    ("Wie lange muss nach dem Hantieren mit der Flamme noch jemand dableiben und aufpassen?", O + "Arbeitsanweisungen/Arbeitsanweisung_Heissarbeiten.docx", U),
    ("Dichtheitsprüfung Trinkwasserleitungen Prüfdruck 150 mbar Prüfzeit", O + "Arbeitsanweisungen/AA_07.docx", W),
    ("Angebot Multisplit-Klimaanlage Ordination Dr. Aigner", K + "Zahnarztpraxis_Aigner/Angebot_Klima.docx", W),
    ("Ab wann hat sich die Nutzung der Ofenhitze für den Brotladen bezahlt gemacht?", K + "Baeckerei_Holzinger/Dokument3.docx", U),
    ("Schriftliche Verwarnung Zuspätkommen Haidinger", "Personal/Verwarnung_Entwurf.docx", W),
    ("Was verdient man laut unserer Jobanzeige mindestens?", "Personal/Neu Microsoft Word-Dokument.docx", U),
    ("Ab wann gilt die Zeiterfassung per App am Diensthandy?", O + "Teambesprechung_KW38.docx", W),
    ("Was bekommt man extra, wenn man sieben Tage lang für Notrufe parat stehen muss?", O + "Dokument2.docx", U),
    ("Sektionaltor Halle 3 Antrieb ausgefallen Frist Reparatur", "Korrespondenz/Brief_Hallenpark_Tor.docx", W),
    ("Schadenmeldung Einbruch Baustellencontainer gestohlen Akku-Pressmaschine", "Korrespondenz/Brief1.docx", W),
    ("Dienstwagenordnung Fahrtenbuch Tankkarte PIN", O + "Fuhrpark/DWO_2024-03.docx", W),
    ("What hourly amount does the factory refund us for fixing a faulty machine under guarantee?", "Lieferanten/Thermovent/Warranty_Terms_AeroTherm.docx", U),
    ("Checkliste erster Arbeitstag Sicherheitsschuhe Transponder", O + "Checkliste_neu.docx", W),
    ("Offene Posten Kunden zum 31.10.2024 Mahnstufe", "Buchhaltung/OP-Liste_2024-10.xlsx", W),
    ("Was verlangen wir, wenn wir bei jemandem daheim die Gasheizung durchchecken?", "Kalkulation/Preisliste_2024.xlsx", U),
    ("Stundenaufstellung KW 22 Überstunden Hodžić", "Personal/Stunden_KW22.xlsx", W),
    ("In welchem Fahrzeug liegt laut Inventarliste die Wärmebildkamera?", O + "Inventar_Werkzeug.xlsx", W),
    ("Kostenplan Heizungstausch Kindergarten Deckungsbeitrag Selbstkosten", PK + "Kalkulation_2024-011.xlsx", W),
    ("Wann ist die Firma über Weihnachten geschlossen?", "Personal/Urlaubsplan_2024.xlsx", U),
    ("Lagerbestand Mindestbestand Mehrschichtverbundrohr nachbestellen", "Lager/Tabelle_neu.xlsx", W),
    ("Unterweisung Arbeitssicherheit Leitern Absturzsicherung", O + "Schulung_Arbeitssicherheit.pptx", W),
    ("Wohnanlage Birkenweg Auftragssumme kalkulierte Montagestunden", PB + "Projektvorstellung.pptx", W),
    ("Wie viel Zuschuss vom Staat gibt es, wenn jemand seine Ölheizung rauswirft?", "Marketing/Präsentation1.pptx", U),
    ("AeroTherm commissioning error code E07 flow rate too low", "Lieferanten/Thermovent/Commissioning_Training.pptx", W),

    # --- Textdateien --------------------------------------------------------
    ("Feuerlöscherprüfung November Brandschutz Kienesberger", O + "notizen.txt", W),
    ("Why are the Norwegian goods overdue?", "Lieferanten/Nordfjord/mail_export.txt", U),
    ("Wohin wandert die Backup-Festplatte, damit sie bei Feuer nicht mit verbrennt?", "IT/LIESMICH_Datensicherung.txt", U),
]
