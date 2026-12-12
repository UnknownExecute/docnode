"""Posteingang: weitere gescannte Schreiben und Handyfotos von Briefen.

Drei Scans sind absichtlich schlecht (``guete`` "schlecht" bzw. "fax"),
damit die Texterkennung realistisch Fehler macht.
"""
from .basis import EMPF, ORTNER, absender, brief, dok

POST = "Scans/Posteingang/"
HANDY = "Scans/Handy/"
EING = "EINGELANGT|{}|Lindmoser Haustechnik"

# --- Betriebskostenabrechnung (2 Seiten) ------------------------------------
HALLENPARK = absender("Hallenpark Oberweidach Immobilien GmbH", "Hausverwaltung", "Gewerbepark 1, 4633 Oberweidach",
                      "Tel. 07243 555 60 · verwaltung@hallenpark-oberweidach.example")
dok(POST + "scan_20240911_0006.pdf", "scan", "\n".join(HALLENPARK["kopf"] + [""] + EMPF + [
    "", ">> Objekt: Halle 3, Gewerbepark 9", ">> Oberweidach, 06.09.2024", "",
    "# Betriebskostenabrechnung 2023", "",
    "Sehr geehrte Damen und Herren,", "",
    "wir übermitteln Ihnen die Abrechnung der Betriebskosten und öffentlichen Abgaben für das Kalenderjahr 2023. Ihr Anteil errechnet sich nach dem Verhältnis Ihrer Nutzfläche (455 m²) zur gesamten Nutzfläche des Hallenparks (6.180 m²), das sind 7,36 %. Direkt zuordenbare Kosten sind gesondert ausgewiesen.", "",
    "| Kostenart | Gesamt EUR | Ihr Anteil EUR |",
    "| Grundsteuer | 14.620,00 | 1.076,03 |",
    "| Gebäudeversicherung (Feuer, Sturm, Haftpflicht) | 21.340,00 | 1.570,62 |",
    "| Wasser und Kanal laut Subzähler Halle 3 | direkt | 684,20 |",
    "| Abfallentsorgung | 9.870,00 | 726,43 |",
    "| Winterdienst und Grünflächenpflege | 18.450,00 | 1.357,92 |",
    "| Außenbeleuchtung und Allgemeinstrom | 7.260,00 | 534,34 |",
    "| Wartung Tore, Brandmelder, Sprinklerzentrale | 11.900,00 | 875,84 |",
    "| Hausbetreuung | 8.400,00 | 618,24 |",
    "| Verwaltungshonorar | 6.370,00 | 468,82 |",
    "",
    ">> Summe Ihr Anteil netto: 7.912,44 EUR",
    ">> geleistete Akontozahlungen 12 x 610,00 EUR: - 7.320,00 EUR",
    ">> Nachzahlung netto: 592,44 EUR",
    ">> zuzüglich 20 % USt: 118,49 EUR",
    ">> Nachzahlung brutto: 710,93 EUR",
    "===",
    "!! Erläuterungen", "",
    "Der Winterdienst war im Jänner und Februar 2023 an 31 Tagen im Einsatz (Vorjahr: 19 Tage). Daraus erklärt sich der Großteil der Mehrkosten.",
    "Die Prämie der Gebäudeversicherung wurde vom Versicherer zum 01.01.2023 um 9,4 % angehoben.",
    "Die Belege zu dieser Abrechnung liegen nach Terminvereinbarung bis 31.12.2024 in unserem Büro zur Einsicht auf.", "",
    "!! Zahlung und neues Akonto", "",
    "Wir ersuchen Sie, die Nachzahlung von 710,93 EUR bis 30.09.2024 auf das bekannte Mietenkonto zu überweisen.",
    "Aufgrund der Abrechnung erhöhen wir das monatliche Akonto ab 01.10.2024 von 610,00 EUR auf 660,00 EUR netto. Bitte passen Sie Ihren Dauerauftrag entsprechend an.", "",
    "Mit freundlichen Grüßen", "Hallenpark Oberweidach Immobilien GmbH", "i. A. Gudrun Pichlbauer"]),
    stempel=EING.format("11. Sep. 2024"), stempel_pos=(0.56, 0.86), nn=True)

# --- Englischer Rückruf -----------------------------------------------------
dok(POST + "scan_20241118_0008.pdf", "scan", """
>> Nordfjord Pumps AS
>> Sandviksbodene 44, 5035 Bergen, Norway
>> quality@nordfjord-pumps.example

Lindmoser Haustechnik GmbH
Attn. Purchasing / Service Department
Gewerbepark 14
4633 Oberweidach, AUSTRIA

>> Bergen, 12 November 2024
>> Reference: FSN-2024-07

# URGENT FIELD SAFETY NOTICE

!! Circulation pumps NF-Circ 25-60 and NF-Circ 25-80, production weeks 14 to 22 of 2024

Dear Customer,

Our records show that your company purchased circulation pumps of the above series between April and July 2024. During routine quality monitoring we found that a batch of control boards fitted to these pumps may contain a capacitor that does not meet our specification.

!! What is the risk?
Under continuous operation at high water temperatures the capacitor can overheat. In rare cases this has led to smoke and to melting of the terminal box cover. No injuries have been reported.

!! Which pumps are affected?
Pumps with serial numbers from 2414-000001 to 2422-018500. The serial number is printed on the rating plate on the front of the motor housing. The first four digits indicate year and week of production.

!! What you need to do
1. Stop installing affected pumps from your stock immediately.
2. Identify affected pumps that are already installed at your customers' premises.
3. Order free replacement control boards via our web form, quoting reference FSN-2024-07. Replacement takes about ten minutes and does not require draining the system.
4. Return the completed reply form to us by 13 December 2024, even if you no longer hold any affected units.

We will reimburse EUR 45.00 per replaced control board for your labour and travel.

We sincerely apologise for the inconvenience. If you have any questions, please contact our hotline on +47 55 555 0190 (English and German).

Yours faithfully

Dr. Henrik Aasland
Head of Quality Management
""", stempel=EING.format("18. Nov. 2024"), stempel_pos=(0.55, 0.88), nn=True)

# --- Prüfbefund Elektroanlage -----------------------------------------------
dok(POST + "scan_20240529_0010.pdf", "scan", """
>> Ingenieurbüro Danninger
>> Allgemein beeideter und gerichtlich zertifizierter Sachverständiger für Elektrotechnik
>> Lederergasse 15, 4600 Wels

# Prüfbefund über die wiederkehrende Prüfung einer elektrischen Anlage

| Anlagenbetreiber | Lindmoser Haustechnik GmbH |
| Anlage | Büro und Schauraum Gewerbepark 14 sowie Lager und Werkstätte Gewerbepark 9, Halle 3 |
| Prüfdatum | 23.05.2024 |
| Prüfer | Ing. Florian Danninger |
| Befundnummer | PB-2024-0388 |
| Netzform | TN-C-S, 3 x 400/230 V, 50 Hz |

## Umfang der Prüfung
Besichtigung, Erprobung und Messung nach den geltenden elektrotechnischen Bestimmungen: Schutzleiterdurchgängigkeit, Isolationswiderstand, Schleifenimpedanz, Auslösezeit und Auslösestrom aller Fehlerstrom-Schutzschalter, Kontrolle der Verteiler mit Thermografie.

## Ergebnis der Messungen
Alle 14 Fehlerstrom-Schutzschalter lösen innerhalb der zulässigen Zeit aus (höchster Messwert 27 ms bei Nennfehlerstrom). Isolationswiderstände durchwegs über 200 Megaohm. Erdungswiderstand Halle 3: 1,8 Ohm.

## Festgestellte Mängel
| Nr. | Ort | Mangel | Frist |
| 1 | Halle 3, Unterverteiler UV2 | Abdeckung im Klemmenbereich fehlt, Berührungsschutz nicht gegeben | sofort |
| 2 | Halle 3, Werkstatt | Verlängerungskabel am Kompressor als feste Zuleitung verwendet | 4 Wochen |
| 3 | Büro, Teeküche | Steckdose neben der Spüle ohne Spritzwasserschutz | 4 Wochen |
| 4 | Schauraum | Beschriftung der Stromkreise im Verteiler unvollständig | 3 Monate |

## Beurteilung
Die Anlage befindet sich nach Behebung des Mangels Nr. 1 in einem ordnungsgemäßen und betriebssicheren Zustand. Die Behebung der Mängel ist dem Sachverständigen schriftlich zu bestätigen.

Die nächste wiederkehrende Prüfung ist laut Auflage im Betriebsanlagenbescheid spätestens im Mai 2029 durchzuführen.

Wels, am 27.05.2024

Ing. Florian Danninger
""", schrift="serif", stempel=EING.format("29. Mai 2024"), stempel_pos=(0.56, 0.87), nn=True)

# --- Schlechte Scans --------------------------------------------------------
dok(POST + "fax_0001.pdf", "scan", "\n".join(ORTNER["kopf"][:3] + [
    "", "Lindmoser Haustechnik GmbH", "Gewerbepark 14, 4633 Oberweidach", "",
    "# LIEFERSCHEIN 771204", "",
    "Datum: 03.06.2024      Kundennummer: K-20917      Tour: 4 / Fahrer Gruber",
    "Kommission: Lager", "",
    "| Pos. | Artikel | bestellt | geliefert |",
    "| 1 | Speicher-Wassererwärmer 150 l, wandhängend | 4 | 4 |",
    "| 2 | Sicherheitsgruppe 3/4 Zoll, 6 bar | 4 | 4 |",
    "| 3 | Zirkulationspumpe Trinkwasser, Messing | 6 | 4 |",
    "| 4 | Spülkasten Unterputz, Betätigung von vorne | 10 | 10 |",
    "| 5 | WC-Sitz weiß mit Absenkautomatik | 10 | 10 |",
    "",
    "!! Rückstand: 2 Stk Zirkulationspumpe, lieferbar voraussichtlich KW 24",
    "",
    "Ware vollständig und unbeschädigt übernommen bis auf den angeführten Rückstand.",
    "",
    "Übernommen am 03.06.2024 um 10:20 Uhr, Unterschrift: Kaltenböck"]),
    guete="fax", pt=12, nn=True)

BANK = absender("Sparbank Traunfeld AG", "Kommerzkundenabteilung", "Hauptplatz 7, 4630 Traunfeld",
                "Ihr Betreuer: Prok. Manfred Humer · Tel. 07240 555 200")
dok(POST + "scan_20230922_0001.pdf", "scan", brief(
    BANK, EMPF + ["z. Hd. Herrn Gerhard Lindmoser"], "Traunfeld, 19.09.2023",
    "Verlängerung Ihres Kontokorrentkredites, Konto AT61 9999 0000 0481 2200",
    ["Sehr geehrter Herr Lindmoser,",
     "wir freuen uns, Ihnen nach Prüfung der Bilanz 2022 die Verlängerung Ihres Betriebsmittelrahmens zu folgenden Bedingungen zusagen zu können:",
     "Kreditrahmen: 150.000,00 EUR (bisher 120.000,00 EUR)",
     "Laufzeit: bis 30.09.2025",
     "Sollzinssatz: 3-Monats-Euribor zuzüglich 2,25 Prozentpunkte, Anpassung vierteljährlich",
     "Bereitstellungsprovision: 0,25 % pro Quartal vom nicht ausgenützten Rahmen",
     "Überziehungsprovision bei Überschreitung des Rahmens: 4,5 % p. a. zusätzlich",
     "Kontoführungsentgelt: 38,00 EUR pro Quartal",
     "Besicherung: Globalzession der Kundenforderungen (bestehend) sowie persönliche Bürgschaft von Herrn Gerhard Lindmoser bis 50.000,00 EUR",
     "Wir ersuchen Sie, uns weiterhin bis 30.06. jedes Jahres den Jahresabschluss und vierteljährlich eine Saldenliste zu übermitteln.",
     "Bitte senden Sie uns die beiliegende Zweitschrift bis 29.09.2023 firmenmäßig unterfertigt zurück. Die Zusage erlischt, wenn sie nicht fristgerecht angenommen wird."],
    "Mit freundlichen Grüßen\nSparbank Traunfeld AG\nProk. Manfred Humer          Mag. Tanja Reiter"),
    guete="schlecht", staerke=0.7, pt=10.5, nn=True, stempel="EINGELANGT|22. Sep. 2023", stempel_pos=(0.6, 0.9))

dok("Scans/Alt/kopie_alt_17.pdf", "scan", """
>> Druckluft Aichinger GmbH
>> Kompressoren · Aufbereitung · Service
>> Industriestraße 9, 4050 Traun

# Garantieurkunde

Gerät: Schraubenkompressor SK 8, 7,5 kW, 10 bar, mit Kältetrockner und Druckbehälter 270 l
Seriennummer: AI-22-70931
Käufer: Lindmoser Haustechnik GmbH, Gewerbepark 14, 4633 Oberweidach
Aufstellungsort: Halle 3, Werkstatt
Datum der Inbetriebnahme: 14.11.2022

!! Garantieumfang
Wir gewähren auf den oben genannten Schraubenkompressor eine Garantie von 24 Monaten ab Inbetriebnahme oder 4.000 Betriebsstunden, je nachdem, was zuerst eintritt. Auf die Verdichterstufe gewähren wir 60 Monate oder 10.000 Betriebsstunden.

!! Voraussetzungen
Die Garantie gilt nur, wenn die Wartungen laut Wartungsplan (alle 2.000 Betriebsstunden, mindestens einmal jährlich) durch unseren Werkskundendienst durchgeführt und im Serviceheft bestätigt werden und ausschließlich Original-Öl und Original-Filter verwendet werden.

!! Ausgeschlossen
Verschleißteile wie Keilriemen, Filter, Ölabscheider und Ventile sowie Schäden durch unzureichende Belüftung des Aufstellungsraumes (Raumtemperatur über 40 Grad).

Die erste Druckbehälterprüfung ist drei Jahre nach Inbetriebnahme fällig.

Traun, am 14.11.2022

Druckluft Aichinger GmbH, Kundendienst
""", guete="schlecht", staerke=0.7, pt=11.5, schrift="serif", nn=True)

# --- Telekom ----------------------------------------------------------------
TRAUNNETZ = absender("Traunnetz Telekom GmbH", "Geschäftskundenservice", "Kabelweg 2, 4600 Wels",
                     "Tel. 0800 555 870 · business@traunnetz.example")
dok(POST + "scan_20241202_0003.pdf", "scan", brief(
    TRAUNNETZ, EMPF, "Wels, 28.11.2024", "Auftragsbestätigung: Vertragsverlängerung Glasfaser Business 500",
    ["Sehr geehrte Frau Achleitner,",
     "vielen Dank für Ihr Telefonat mit unserem Mitarbeiter Herrn Buchegger am 26.11.2024. Wir bestätigen die Verlängerung und Umstellung Ihres Anschlusses am Standort Gewerbepark 14 wie folgt:",
     "Tarif neu: Glasfaser Business 500 (500 Mbit/s Download, 100 Mbit/s Upload)",
     "Tarif bisher: Glasfaser Business 150",
     "Monatliches Entgelt: 79,90 EUR netto (bisher 94,90 EUR)",
     "Feste IP-Adresse: weiterhin inkludiert",
     "Telefonie: vier Sprachkanäle, Rufnummernblock 07243 555 01-0 bis -99 bleibt unverändert",
     "Mindestvertragsdauer: 24 Monate ab 01.12.2024, somit bis 30.11.2026",
     "Kündigungsfrist danach: drei Monate zum Monatsende",
     "Entstörzeit: nächster Werktag, optional vier Stunden um 19,00 EUR pro Monat (nicht bestellt)",
     "Die Umstellung der Bandbreite erfolgt automatisch in der Nacht auf den 03.12.2024. Dabei kommt es zu einer Unterbrechung von etwa 15 Minuten zwischen 2:00 und 4:00 Uhr. Ein Tausch des Modems ist nicht erforderlich.",
     "Die Anbindung der Halle 3 über die Richtfunkstrecke ist von der Umstellung nicht betroffen."],
    "Mit freundlichen Grüßen\nIhr Traunnetz Geschäftskundenservice", zeichen=["Kundennummer: 30-118-4472"]),
    stempel=EING.format("2. Dez. 2024"), stempel_pos=(0.56, 0.88), nn=True)

# --- Handyfotos von Briefen -------------------------------------------------
dok(HANDY + "IMG_4688.jpg", "foto", """
>> Ing. Rupert Moshammer
>> Öffentlich zugelassener Rauchfangkehrermeister
>> Kehrgebiet Traunfeld 3
>> Tel. 07243 555 18

Lindmoser Haustechnik GmbH
Gewerbepark 14
4633 Oberweidach

>> Oberweidach, 01.10.2024

# Terminankündigung

Sehr geehrte Damen und Herren,

die jährliche Überprüfung Ihrer Feuerungsanlage (Gas-Brennwertgerät 35 kW im Heizraum, Fang Nr. 2) samt Abgasmessung führen wir durch am

!! Donnerstag, 17. Oktober 2024, zwischen 8:00 und 10:00 Uhr.

Bitte sorgen Sie dafür, dass der Heizraum und die Putztür am Dachboden zugänglich sind und das Prüfbuch bereitliegt.

Kosten laut Tarifordnung: 68,40 EUR inkl. USt, zahlbar bar oder mit Karte beim Termin.

Sollte der Termin nicht passen, rufen Sie uns bitte spätestens zwei Tage vorher an.

Mit freundlichen Grüßen
Ing. Rupert Moshammer
""", nn=True)

dok(HANDY + "IMG_5013.jpg", "foto", """
Dr. Helga Stadlbauer
Am Sonnenhang 3
4633 Oberweidach

An alle Mieter des Hauses Gewerbepark 14

>> Oberweidach, 12.08.2024

!! Fassadensanierung im Herbst 2024

Sehr geehrte Mieterinnen und Mieter,

die Fassade unseres Hauses wird heuer saniert und neu gestrichen. Die Arbeiten führt die Firma Malerei Wöckinger durch.

Zeitraum: Montag, 02.09. bis Freitag, 18.10.2024

Das Gerüst wird ab 02.09. an der Straßenseite aufgestellt, ab 23.09. an der Hofseite. Während dieser Zeit sind die Parkplätze 1 bis 4 im Hof gesperrt. Als Ersatz stehen vier Plätze am Schotterparkplatz neben der Trafostation zur Verfügung.

Bitte halten Sie die Fenster tagsüber geschlossen, solange vor Ihrem Geschoß gearbeitet wird, und entfernen Sie Blumenkästen und Markisen bis 30.08.

Das Firmenschild der Firma Lindmoser muss für etwa zwei Wochen abgenommen werden. Ich ersuche Herrn Lindmoser, die Demontage bis 06.09. selbst zu veranlassen.

Für die Unannehmlichkeiten bitte ich um Verständnis.

Mit freundlichen Grüßen
Dr. Helga Stadlbauer
""", schrift="serif", nn=True)

dok(HANDY + "IMG_5120.jpg", "foto", """
>> Technikum Traunfeld
>> Bildungszentrum für Gebäudetechnik
>> Zertifizierungsstelle für Personen

# ZERTIFIKAT

Nr. K1-2024-0388

Hiermit wird bestätigt, dass

!! Herr Admir Hodžić
geboren am 09.02.1991

die theoretische und praktische Prüfung für Tätigkeiten an ortsfesten Kälteanlagen, Klimaanlagen und Wärmepumpen, die fluorierte Treibhausgase enthalten, erfolgreich abgelegt hat.

!! Kategorie I

Der Inhaber ist berechtigt zu: Dichtheitskontrolle, Rückgewinnung, Installation, Instandhaltung und Stilllegung von Anlagen jeder Füllmenge.

Kursdauer: 40 Unterrichtseinheiten, 18. bis 22. März 2024
Tag der Prüfung: 22.03.2024
Das Zertifikat gilt unbefristet und wird in allen Mitgliedstaaten der Europäischen Union anerkannt.

Traunfeld, am 25.03.2024

DI Herwig Kogler, Leiter der Zertifizierungsstelle
""", nn=True, pt=13)

dok(HANDY + "IMG_5177.png", "foto", """
>> Marktgemeinde Oberweidach
>> Bauamt
>> Marktplatz 1, 4633 Oberweidach

An alle Betriebe im Gewerbepark

>> Oberweidach, 23.09.2024

!! Kanalbauarbeiten: Sperre der Zufahrt Gewerbepark

Sehr geehrte Damen und Herren,

im Zuge der Erneuerung des Schmutzwasserkanals muss die Zufahrt zum Gewerbepark von der Welser Straße her von

!! Montag, 07.10. bis Freitag, 25.10.2024

für den gesamten Verkehr gesperrt werden.

Die Umleitung erfolgt über die Mühlbachstraße und den Feldweg hinter dem Bauhof. Diese Strecke ist für Lkw bis 18 t freigegeben, die Durchfahrtsbreite beträgt 3,20 m. Sattelzüge können den Gewerbepark in diesem Zeitraum nicht anfahren; bitte verständigen Sie Ihre Speditionen rechtzeitig.

Die Müllabfuhr kommt in diesen drei Wochen bereits um 6:00 Uhr.

Auskünfte erteilt Bauhofleiter Hubert Starlinger, Tel. 07243 555 10-20.

Mit freundlichen Grüßen
Der Bürgermeister: Leopold Hinterberger
""", nn=True)

dok(HANDY + "IMG_5302.jpg", "foto", """
>> Entsorgung Traunfeld GmbH
>> Recyclinghof und Containerdienst
>> Deponiestraße 1, 4630 Traunfeld

Lindmoser Haustechnik GmbH
Gewerbepark 14, 4633 Oberweidach

>> Traunfeld, 02.12.2024
>> Kundennummer: G-11083

!! Neue Abholtermine und Preise ab 1. Jänner 2025

Sehr geehrte Kundin, sehr geehrter Kunde,

wegen der Neuordnung unserer Touren ändern sich für Ihren Standort ab 01.01.2025 die Abholtage:

| Fraktion | Behälter | Abholung neu | Preis je Entleerung netto |
| Restabfall | 1.100 l | 14-tägig, Dienstag (gerade KW) | 18,40 EUR |
| Altpapier und Karton | 1.100 l | erster Mittwoch im Monat | 6,90 EUR |
| Kunststoffverpackungen | 240 l | 14-tägig, Dienstag (ungerade KW) | kostenlos |
| Altmetall | Mulde 7 m³ | auf Abruf | Vergütung nach Tagespreis |

Bisher wurde der Restabfall am Donnerstag abgeholt. Bitte stellen Sie die Behälter am Abholtag bis 6:00 Uhr an die Grundstücksgrenze.

Die Preise erhöhen sich gegenüber 2024 um durchschnittlich 4,2 %.

Mit freundlichen Grüßen
Entsorgung Traunfeld GmbH, Disposition
""", nn=True, pt=12)

dok(HANDY + "Foto 12.03.24, 08 14 22.jpg", "foto", """
UNFALLBERICHT (intern)

Datum / Uhrzeit:   11.03.2024, ca. 16:40 Uhr
Ort:               Parkplatz Baumarkt Hagleitner, Wels
Fahrzeug:          TF-219 HS, Kastenwagen Kundendienst
Lenker:            Lukas Reisinger
Beteiligte Dritte: keine

HERGANG
Beim Rückwärtsausparken habe ich einen niedrigen Poller
aus Beton übersehen und bin mit der rechten hinteren Ecke
dagegen gefahren. Die Rückfahrkamera war verschmutzt.

SCHADEN AM EIGENEN FAHRZEUG
Stoßstange hinten rechts eingedrückt und gerissen,
Rücklicht rechts gebrochen, Hecktür schließt noch.

SCHADEN AN FREMDEM EIGENTUM
Poller ohne sichtbaren Schaden. Marktleiter informiert,
verzichtet auf Ansprüche (Name: Hr. Obermüller).

GESCHÄTZTE REPARATURKOSTEN
ca. 1.400 EUR laut Autohaus Feichtinger (telefonisch)

Polizei verständigt: nein
Fotos gemacht: ja, 6 Stück, am Diensthandy

Unterschrift Lenker: L. Reisinger
Gemeldet im Büro am: 12.03.2024, 7:10 Uhr (Schöllhuber)
""", schrift="mono", nn=True, pt=12)

dok(HANDY + "IMG_5544.png", "foto", """
>> Brightquill Software Ltd.
>> 14 Harbour Row, Dublin 2, Ireland

Lindmoser Haustechnik GmbH
Gewerbepark 14
4633 Oberweidach, Austria

>> Dublin, 28 October 2024
>> Agreement No. BQ-EU-2024-03381

!! Notice of price adjustment for PlanQuill MEP

Dear Mr Lindmoser,

Thank you for being a PlanQuill customer. In accordance with clause 3 of your agreement we hereby inform you that our list prices will change at your next renewal.

With effect from 1 February 2025 the annual fee per named user increases from EUR 850.00 to EUR 910.00. For your five named users the new annual total is EUR 4,550.00 excluding VAT.

The new price includes the heat load calculation module, which was previously sold separately.

If you do not wish to renew, please send written notice by 3 December 2024. Otherwise your agreement renews automatically for a further twelve months.

Kind regards,
Aoife Brennan
Sales Director EMEA
""", nn=True, schrift="serif")
