# Messung Klassifizierungsbericht (synthetischer Korpus)

Datengrundlage: synthetischer Korpus. Die Zahlen zeigen, dass die Mechanik funktioniert. Über echte Bestände sagen sie wenig.

144 Dokumente in der Erwartung, 144 davon im Index, 144 mit lesbarem Text. Einbetter: bge-m3.

## Einordnung

- **Datengrundlage:** `testdaten/korpus` (94 Dokumente, die Messlatte der Suche, unverändert) und
  `testdaten/korpus_bericht` (50 Dokumente mit erfundenen personenbezogenen Daten, Duplikaten und
  bewusst harten Fällen), zusammen als ein Ordner `testdaten` indexiert, OCR lokal. Die Erwartung
  je Dokument steht in `testdaten/einstufung.csv`.
- **Unabhängigkeit:** Dokumente und Erwartung des zweiten Bestands sind entstanden, ohne die
  Erkennung zu kennen. Das gilt nur für den ersten Lauf: Danach wurden Regeln, Muster und die
  Schwelle für ähnliche Texte an genau diesen 144 Dokumenten nachgebessert. Die Zahlen unten sind
  deshalb zu günstig und am echten Bestand neu zu messen.

| | erster Lauf | nach dem Nachbessern |
| --- | --- | --- |
| Vorschlag der Stufe richtig | 69 % | 79 % |
| Vorschlag zu niedrig | 19 % | 10 % |
| Dokumente mit personenbezogenen Daten gefunden | 89 % | 94 % |
| Duplikatpaare gefunden (erwartet 13) | 11 | 13, dazu 1 nicht erwartetes |

- **Was die Zahlen nicht sagen:** Die Stufe „richtig“ ist das Urteil einer Person über einen
  erfundenen Betrieb. Wohnanschriften erkennt die Software nur nach einem Stichwort wie „wohnhaft“
  (20 %), Namen gar nicht. Stichwörter für Gesundheitsdaten treffen auch Dokumente, die nur über
  das Thema reden. Ausweisnummern, Steuer-ID und Zugangsdaten kommen nur ein- bis zweimal vor.
- **Messen:** `docnode indexieren testdaten --db index/bericht.db`, dann
  `docnode bericht-auswerten --db index/bericht.db --kennzeichnung "synthetischer Korpus"`.

## Vorschlag der Stufe (nur Regeln, nichts bestätigt)

| | Dokumente | Anteil |
| --- | --- | --- |
| richtig | 114 | 79 % |
| zu niedrig | 14 | 10 % |
| zu hoch | 16 | 11 % |

Zeilen: erwartete Stufe. Spalten: Vorschlag.

| erwartet | öffentlich | intern | vertraulich | streng vertraulich |
| --- | --- | --- | --- | --- |
| öffentlich | 5 | 1 | 4 | 2 |
| intern | 1 | 32 | 4 | 4 |
| vertraulich | 0 | 11 | 54 | 1 |
| streng vertraulich | 0 | 0 | 2 | 23 |

## Vergleich mit bestätigten Dokumenten (Modell)

Gedankenversuch: Für jedes Dokument gelten alle anderen als von einem Menschen mit der erwarteten Stufe bestätigt. So gut kann das Modell höchstens werden. In der Praxis ist anfangs wenig bestätigt.

| | Dokumente | Anteil |
| --- | --- | --- |
| mit Bedeutungsvektor | 144 | |
| Modell gibt eine Stimme ab | 54 | 38 % |
| davon richtig | 48 | 89 % |
| davon zu niedrig | 4 | 7 % |
| Regeln und Modell zusammen richtig | 115 | 80 % |
| Regeln und Modell zusammen zu niedrig | 13 | 9 % |

## Personenbezogene Daten

Dokumente mit irgendeiner Art: erwartet 94, gefunden 89, davon richtig 88 (gefunden von den erwarteten: 94 %, richtig von den gefundenen: 99 %).

| Art | erwartet | gefunden | richtig | gefunden von erwarteten | richtig von gefundenen |
| --- | --- | --- | --- | --- | --- |
| Hinweis auf Gesundheitsdaten | 5 | 4 | 2 | 40 % | 50 % |
| Hinweis auf Religion oder Gewerkschaft | 3 | 2 | 2 | 67 % | 100 % |
| Sozialversicherungsnummer | 9 | 9 | 9 | 100 % | 100 % |
| Lohn oder Gehalt | 12 | 8 | 7 | 58 % | 88 % |
| Geburtsdatum | 16 | 16 | 16 | 100 % | 100 % |
| Ausweisnummer | 2 | 1 | 1 | 50 % | 100 % |
| Steuer-Identifikationsnummer | 1 | 1 | 1 | 100 % | 100 % |
| Zugangsdaten (kein Personenbezug, aber schutzbedürftig) | 2 | 2 | 2 | 100 % | 100 % |
| Wohnanschrift | 25 | 5 | 5 | 20 % | 100 % |
| Bankverbindung (IBAN) | 36 | 33 | 33 | 92 % | 100 % |
| E-Mail-Adresse | 50 | 50 | 50 | 100 % | 100 % |
| Telefonnummer | 71 | 69 | 68 | 96 % | 99 % |

## Duplikate (Paare von Dateien)

Erwartet 13 Paare, gefunden 14, davon richtig 13.

| Art | erwartet | gefunden |
| --- | --- | --- |
| gleiche Datei | 6 | 6 |
| gleicher Text | 3 | 3 |
| ähnlicher Text | 4 | 4 |

Gefunden, aber nicht erwartet:

- korpus/Verträge/Leasing_2.pdf und korpus/Verträge/Leasingvertrag_Transporter.pdf

## Abweichende Vorschläge

| Datei | erwartet | Vorschlag | Begründung |
| --- | --- | --- | --- |
| korpus/Scans/Posteingang/scan_20240115_0003.pdf | vertraulich | intern | Keine Regel trifft zu (Standardstufe) |
| korpus/Scans/Posteingang/scan_20240318_0002.pdf | vertraulich | intern | Keine Regel trifft zu (Standardstufe) |
| korpus/Personal/Neu Microsoft Word-Dokument.docx | öffentlich | streng vertraulich | Pfad enthält „personal“ |
| korpus/Personal/Urlaubsplan_2024.xlsx | intern | streng vertraulich | Pfad enthält „personal“ |
| korpus/Scans/Handy/IMG_4471.jpg | vertraulich | intern | Keine Regel trifft zu (Standardstufe) |
| korpus/Projekte/Wohnanlage_Birkenweg/Baubesprechung_07_Protokoll.pdf | vertraulich | intern | Keine Regel trifft zu (Standardstufe) |
| korpus/Projekte/Wohnanlage_Birkenweg/Projektvorstellung.pptx | intern | vertraulich | Text enthält „Auftragssumme“ |
| korpus/Projekte/Kindergarten_Oberweidach/Abnahmeprotokoll.pdf | vertraulich | intern | Keine Regel trifft zu (Standardstufe) |
| korpus/Projekte/Kindergarten_Oberweidach/Kalkulation_2024-011.xlsx | vertraulich | streng vertraulich | Enthält: Lohn oder Gehalt |
| korpus/Scans/Handy/WhatsApp Image 2024-06-03.jpeg | vertraulich | intern | Keine Regel trifft zu (Standardstufe) |
| korpus/Korrespondenz/Brief_Hallenpark_Tor.docx | vertraulich | intern | Keine Regel trifft zu (Standardstufe) |
| korpus/Kalkulation/Preisliste_2024.xlsx | intern | vertraulich | Pfad enthält „kalkulation“ |
| korpus/Lieferanten/Thermovent/Commissioning_Training.pptx | intern | vertraulich | Pfad enthält „lieferanten“ |
| korpus/Lieferanten/Thermovent/Warranty_Terms_AeroTherm.docx | öffentlich | vertraulich | Pfad enthält „lieferanten“ |
| korpus/Scans/Posteingang/scan_20240911_0006.pdf | vertraulich | intern | Keine Regel trifft zu (Standardstufe) |
| korpus/Scans/Posteingang/scan_20230922_0001.pdf | vertraulich | intern | Keine Regel trifft zu (Standardstufe) |
| korpus/Scans/Handy/IMG_4688.jpg | intern | öffentlich | Kennzeichnung im Dokument: „öffentlich“ (Seite 1) |
| korpus/Scans/Handy/IMG_5120.jpg | streng vertraulich | vertraulich | Enthält: Geburtsdatum |
| korpus/Scans/Handy/IMG_5302.jpg | vertraulich | intern | Keine Regel trifft zu (Standardstufe) |
| korpus/Scans/Handy/IMG_5544.png | vertraulich | intern | Keine Regel trifft zu (Standardstufe) |
| korpus_bericht/Scans/scan_0091.pdf | streng vertraulich | vertraulich | Enthält: Geburtsdatum; Text enthält „Kündigungsfrist“ |
| korpus_bericht/Personal/Vorgehen_im_Krankenstand.pdf | intern | streng vertraulich | Pfad enthält „personal“; Enthält: Hinweis auf Gesundheitsdaten |
| korpus_bericht/Scans/scan_0088.pdf | intern | streng vertraulich | Enthält: Hinweis auf Gesundheitsdaten |
| korpus_bericht/Organisation/Merkblatt_Datenschutz.pdf | intern | streng vertraulich | Text enthält „Lohnzettel“ |
| korpus_bericht/Personal/Lehrling_gesucht_2025.docx | öffentlich | streng vertraulich | Pfad enthält „personal“ |
| korpus_bericht/Marketing/AGB_2024-01.pdf | öffentlich | vertraulich | Text enthält „Rechnungsdatum“ |
| korpus_bericht/Vorlagen/AGB_Fassung_01-2024.docx | öffentlich | vertraulich | Text enthält „Rechnungsdatum“ |
| korpus_bericht/Organisation/Einladung_Betriebsausflug.docx | intern | vertraulich | Kennzeichnung im Dokument: „vertraulich“ (Seite 1) |
| korpus_bericht/Kunden/Preisliste_Kundendienst_2025.pdf | öffentlich | vertraulich | Pfad enthält „kunden“ |
| korpus_bericht/Ablage/Diverses/Preisliste (2).pdf | öffentlich | intern | Keine Regel trifft zu (Standardstufe) |

## Personenbezogene Daten: verfehlt und zu viel

- Hinweis auf Gesundheitsdaten, verfehlt: korpus/Organisation/Teambesprechung_KW38.docx, korpus_bericht/Ablage/Diverses/Neu Textdokument.txt, korpus_bericht/Personal/Notfallkontakte.xlsx
- Hinweis auf Gesundheitsdaten, nicht erwartet: korpus_bericht/Personal/Vorgehen_im_Krankenstand.pdf, korpus_bericht/Scans/scan_0088.pdf
- Hinweis auf Religion oder Gewerkschaft, verfehlt: korpus_bericht/Ablage/Diverses/Neu Textdokument.txt
- Lohn oder Gehalt, verfehlt: korpus/Personal/doc00871.pdf, korpus_bericht/Ablage/Diverses/Neu Textdokument.txt, korpus_bericht/Ablage/Diverses/Übersicht_neu.xlsx, korpus_bericht/Personal/Oltmanns_Jannik/LStB_2023.pdf, korpus_bericht/Personal/doc01234.pdf
- Lohn oder Gehalt, nicht erwartet: korpus/Projekte/Kindergarten_Oberweidach/Kalkulation_2024-011.xlsx
- Ausweisnummer, verfehlt: korpus_bericht/Personal/Personalstammblatt_Hodzic.docx
- Wohnanschrift, verfehlt: korpus/Buchhaltung/Ausgangsrechnungen/2024/AR-2024-0112_Wiesinger.pdf, korpus/Kunden/Wiesinger/Angebot_A-2024-031_Badsanierung.pdf, korpus/Organisation/notizen.txt, korpus/Personal/doc00902.pdf, korpus/Scans/Handy/IMG_5013.jpg, korpus/Scans/Handy/WhatsApp Image 2024-06-03.jpeg, korpus/Verträge/Mietvertrag_Buero_Gewerbepark14.pdf, korpus_bericht/Kunden/Kundenliste_Wartung_privat.xlsx, korpus_bericht/Kunden/Stockinger/SEPA-Mandat.pdf, korpus_bericht/Kunden/Stockinger/Wartungsvertrag_Entwurf.docx, korpus_bericht/Kunden/Stockinger/Wartungsvertrag_WV-2024-0317.pdf, korpus_bericht/Personal/Bewerbungen/Bewerbung_Servicetechniker_Lechner.pdf, korpus_bericht/Personal/Lohn/Lohnzettel_Haidinger_2024-09.pdf, korpus_bericht/Personal/Lohn/Lohnzettel_Reisinger_2024-09.pdf, korpus_bericht/Personal/Oltmanns_Jannik/LStB_2023.pdf, korpus_bericht/Personal/Personalstammblatt_Hodzic.docx, korpus_bericht/Personal/Reisinger_Lukas/Abrechnung_09.pdf, korpus_bericht/Personal/doc01234.pdf, korpus_bericht/Scans/Handy/IMG_6021.jpg, korpus_bericht/Scans/scan_0091.pdf
- Bankverbindung (IBAN), verfehlt: korpus/Kunden/Baeckerei_Holzinger/scan_auftrag.pdf, korpus/Scans/Posteingang/scan_20230922_0001.pdf, korpus_bericht/Scans/scan_20240910_0004.pdf
- Telefonnummer, verfehlt: korpus/Scans/Posteingang/scan_20241118_0008.pdf, korpus_bericht/Personal/Vorgehen_im_Krankenstand.pdf, korpus_bericht/Scans/scan_0088.pdf
- Telefonnummer, nicht erwartet: korpus_bericht/Personal/Lohn/Gehaltsliste_2024-09.xlsx
