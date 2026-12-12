# Messung Klassifizierungsbericht (synthetischer Korpus, frischer Bestand)

Datengrundlage: synthetischer Korpus, frischer Bestand. Die Zahlen zeigen, dass die Mechanik funktioniert. Über echte Bestände sagen sie wenig.

65 Dokumente in der Erwartung, 65 davon im Index, 65 mit lesbarem Text. Einbetter: bge-m3.

## Einordnung

- **Datengrundlage:** `testdaten/korpus_frisch`, 65 erfundene Dokumente eines anderen Betriebs
  (Tischlerei mit Planungsbüro in Bayern, Zweigstelle in Tirol; deutsche und österreichische
  Schreibweisen, 8 Dokumente nur als Bild). Erwartung in `testdaten/einstufung_frisch.csv`,
  Erzeuger in `werkzeuge/korpus_frisch/`. Duplikate enthält dieser Bestand nicht.
- **Unabhängigkeit:** Dokumente und Erwartung hat ein eigener Agent geschrieben, der vom Projekt
  nichts lesen durfte, weder die Erkennung noch die Tests noch die anderen Testdaten. Die Erkennung
  von Namen und Wohnanschriften wurde nur an den alten 144 Dokumenten entwickelt und dann einmal
  an diesem Bestand gemessen: Das ist die Spalte „erster Lauf“ und die ehrlichste Zahl, die es
  bisher gibt. Danach wurden die Fehler dieses Laufs angesehen und allgemeine Ursachen behoben
  (Zeilenumbruch nach „Str.“, Tabellen mit getrennten Spalten für Vor- und Nachname, Formulare mit
  Feldnamen, Abrechnungen ohne Währungszeichen, Steuer-ID in Spalten). Die letzte Spalte ist
  deshalb wieder zu günstig. Eine Einschränkung auch für den ersten Lauf: Vor der Messung lag eine
  kurze Zusammenfassung des Agenten vor, die einige harte Fälle nannte (zum Beispiel Anschriften
  ohne Straßenwort wie „Dorf 18“). Die Dokumente selbst waren bis zum ersten Lauf ungelesen.

| | vorher (Stand main) | erster Lauf, unabhängig | nach dem Nachbessern an diesen Dokumenten |
| --- | --- | --- | --- |
| Vorschlag der Stufe richtig | 72 % | 74 % | 75 % |
| Vorschlag zu niedrig | 8 % | 6 % | 5 % |
| Vorschlag zu hoch | 20 % | 20 % | 20 % |
| Namen: Dokumente gefunden (erwartet 45) | 0 % | 96 % | 100 % |
| Namen: richtig von den gefundenen | | 98 % | 98 % |
| Wohnanschriften: Dokumente gefunden (erwartet 24) | 12 % | 71 % | 96 % |
| Wohnanschriften: richtig von den gefundenen | 75 % | 94 % | 100 % |
| Dokumente mit personenbezogenen Daten gefunden | 83 % | 100 % | 100 % |

- **Was die Zahlen nicht sagen:** Gezählt wird je Dokument, ob eine Art vorkommt, nicht jeder
  einzelne Name. Die Vornamenliste ist deutsch und österreichisch geprägt. Seltene oder
  fremdsprachige Vornamen ohne Anrede bleiben unerkannt, und der erfundene Bestand hat davon wenig.
  Ob eine Anschrift privat ist, schließt die Software daraus, wer davor steht. Bei Freiberuflern
  und Einzelunternehmen ist das Auslegung. Der Vorschlag der Stufe hat sich kaum bewegt: Fast alle
  Abweichungen sind „zu hoch“ und kommen von Ordnerregeln (alles unter Personal oder
  Geschäftsführung) und von Dokumenten, die nur über ein Thema reden (Leitfaden Krankmeldung).
  Das ist die sichere Richtung, kostet aber Arbeit beim Bestätigen.
- **Messen:** `docnode indexieren testdaten --db index/bericht.db`, dann
  `docnode bericht-auswerten --db index/bericht.db --erwartung testdaten/einstufung_frisch.csv
  --kennzeichnung "synthetischer Korpus, frischer Bestand"`.

## Vorschlag der Stufe (nur Regeln, nichts bestätigt)

| | Dokumente | Anteil |
| --- | --- | --- |
| richtig | 49 | 75 % |
| zu niedrig | 3 | 5 % |
| zu hoch | 13 | 20 % |

Zeilen: erwartete Stufe. Spalten: Vorschlag.

| erwartet | öffentlich | intern | vertraulich | streng vertraulich |
| --- | --- | --- | --- | --- |
| öffentlich | 5 | 1 | 1 | 2 |
| intern | 0 | 8 | 4 | 4 |
| vertraulich | 0 | 2 | 18 | 1 |
| streng vertraulich | 0 | 1 | 0 | 18 |

## Vergleich mit bestätigten Dokumenten (Modell)

Gedankenversuch: Für jedes Dokument gelten alle anderen als von einem Menschen mit der erwarteten Stufe bestätigt. So gut kann das Modell höchstens werden. In der Praxis ist anfangs wenig bestätigt.

| | Dokumente | Anteil |
| --- | --- | --- |
| mit Bedeutungsvektor | 65 | |
| Modell gibt eine Stimme ab | 21 | 32 % |
| davon richtig | 13 | 62 % |
| davon zu niedrig | 3 | 14 % |
| Regeln und Modell zusammen richtig | 46 | 71 % |
| Regeln und Modell zusammen zu niedrig | 3 | 5 % |

## Personenbezogene Daten

Dokumente mit irgendeiner Art: erwartet 53, gefunden 55, davon richtig 53 (gefunden von den erwarteten: 100 %, richtig von den gefundenen: 96 %).

| Art | erwartet | gefunden | richtig | gefunden von erwarteten | richtig von gefundenen |
| --- | --- | --- | --- | --- | --- |
| Hinweis auf Gesundheitsdaten | 4 | 6 | 3 | 75 % | 50 % |
| Hinweis auf Religion oder Gewerkschaft | 3 | 3 | 2 | 67 % | 67 % |
| Sozialversicherungsnummer | 6 | 6 | 6 | 100 % | 100 % |
| Lohn oder Gehalt | 7 | 7 | 6 | 86 % | 86 % |
| Geburtsdatum | 10 | 10 | 10 | 100 % | 100 % |
| Ausweisnummer | 2 | 1 | 1 | 50 % | 100 % |
| Steuer-Identifikationsnummer | 3 | 3 | 3 | 100 % | 100 % |
| Zugangsdaten (kein Personenbezug, aber schutzbedürftig) | 1 | 1 | 1 | 100 % | 100 % |
| Wohnanschrift | 24 | 23 | 23 | 96 % | 100 % |
| Bankverbindung (IBAN) | 12 | 12 | 12 | 100 % | 100 % |
| E-Mail-Adresse | 27 | 27 | 27 | 100 % | 100 % |
| Telefonnummer | 34 | 34 | 32 | 94 % | 94 % |
| Name einer Person | 45 | 46 | 45 | 100 % | 98 % |

## Duplikate (Paare von Dateien)

Erwartet 0 Paare, gefunden 0, davon richtig 0.

| Art | erwartet | gefunden |
| --- | --- | --- |
| gleiche Datei | 0 | 0 |
| gleicher Text | 0 | 0 |
| ähnlicher Text | 0 | 0 |

## Abweichende Vorschläge

| Datei | erwartet | Vorschlag | Begründung |
| --- | --- | --- | --- |
| korpus_frisch/Einkauf/Lieferantenliste.xlsx | intern | vertraulich | Pfad enthält „lieferantenliste“ |
| korpus_frisch/Einkauf/Quotation_Q-88213_Nordic_Fittings.pdf | vertraulich | intern | Keine Regel trifft zu (Standardstufe) |
| korpus_frisch/Einkauf/Rahmenvereinbarung_Holz_Reiter_2027.docx | vertraulich | intern | Keine Regel trifft zu (Standardstufe) |
| korpus_frisch/Geschaeftsfuehrung/Info_Tariferhoehung_2027.pdf | intern | streng vertraulich | Text enthält „Arbeitsvertrag“ |
| korpus_frisch/Geschaeftsfuehrung/Notiz_Schulung_Datenschutz.txt | intern | streng vertraulich | Text enthält „Krankmeldungen“; Enthält: Hinweis auf Gesundheitsdaten, Hinweis auf Religion oder Gewerkschaft |
| korpus_frisch/Geschaeftsfuehrung/Protokoll_Teambesprechung_KW41.docx | intern | vertraulich | Pfad enthält „geschaeftsfuehrung“ |
| korpus_frisch/Geschaeftsfuehrung/Telefonliste_intern.pdf | intern | vertraulich | Pfad enthält „geschaeftsfuehrung“ |
| korpus_frisch/Geschaeftsfuehrung/Unterweisung_Arbeitssicherheit_2026.pptx | intern | vertraulich | Pfad enthält „geschaeftsfuehrung“ |
| korpus_frisch/Personal/Datenschutzhinweise_Bewerber.pdf | öffentlich | streng vertraulich | Pfad enthält „personal“; Text enthält „Lebenslauf“ |
| korpus_frisch/Personal/Leitfaden_Krankmeldung.docx | intern | streng vertraulich | Pfad enthält „personal“; Enthält: Hinweis auf Gesundheitsdaten |
| korpus_frisch/Personal/Stellenanzeige_Tischlergeselle.pdf | öffentlich | streng vertraulich | Pfad enthält „personal“; Text enthält „Lebenslauf“ |
| korpus_frisch/Personal/Urlaubsplan_2027.xlsx | intern | streng vertraulich | Pfad enthält „personal“ |
| korpus_frisch/Scans/Eingangsrechnung_scan.pdf | vertraulich | streng vertraulich | Enthält: Lohn oder Gehalt |
| korpus_frisch/Tirol/Fuehrerscheinkontrolle_2026.xlsx | streng vertraulich | intern | Keine Regel trifft zu (Standardstufe) |
| korpus_frisch/Tirol/Oeffnungszeiten_Anfahrt_Kufstein.docx | öffentlich | intern | Keine Regel trifft zu (Standardstufe) |
| korpus_frisch/Vorlagen/AGB_2026.pdf | öffentlich | vertraulich | Text enthält „Auftragsbestätigung“ |

## Personenbezogene Daten: verfehlt und zu viel

- Hinweis auf Gesundheitsdaten, verfehlt: korpus_frisch/Personal/Notfallkontakte.docx
- Hinweis auf Gesundheitsdaten, nicht erwartet: korpus_frisch/Geschaeftsfuehrung/Notiz_Schulung_Datenschutz.txt, korpus_frisch/Personal/Arbeitsvertrag_Maier.pdf, korpus_frisch/Personal/Leitfaden_Krankmeldung.docx
- Hinweis auf Religion oder Gewerkschaft, verfehlt: korpus_frisch/Geschaeftsfuehrung/Notiz_Freistellung_Seminare.txt
- Hinweis auf Religion oder Gewerkschaft, nicht erwartet: korpus_frisch/Geschaeftsfuehrung/Notiz_Schulung_Datenschutz.txt
- Lohn oder Gehalt, verfehlt: korpus_frisch/Personal/Gehaltsliste_2026.xlsx
- Lohn oder Gehalt, nicht erwartet: korpus_frisch/Scans/Eingangsrechnung_scan.pdf
- Ausweisnummer, verfehlt: korpus_frisch/Tirol/Fuehrerscheinkontrolle_2026.xlsx
- Wohnanschrift, verfehlt: korpus_frisch/Scans/IMG_4471.jpg
- Telefonnummer, verfehlt: korpus_frisch/Einkauf/Quotation_Q-88213_Nordic_Fittings.pdf, korpus_frisch/Personal/Datenschutzhinweise_Bewerber.pdf
- Telefonnummer, nicht erwartet: korpus_frisch/Buchhaltung/Bankverbindungen_Lieferanten.xlsx, korpus_frisch/Tirol/Lohnzettel_2026-10_Egger.pdf
- Name einer Person, nicht erwartet: korpus_frisch/Werkstatt/Maschinenwartungsplan_2026.xlsx
