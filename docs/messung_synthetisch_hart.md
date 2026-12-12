# Auswertung docnode: härterer Bestand

Index: 461 Dateien, 809 Seiten, 1512 Abschnitte, Einbetter: bge-m3. Fragen: 240.

**Datengrundlage: synthetischer Korpus, härterer Bestand (461 Dokumente, 240 Fragen).**

## Trefferquote (richtiges Dokument unter den ersten N)

| Suche | Top 1 | Top 5 | Top 10 | Antwortzeit Median |
| --- | --- | --- | --- | --- |
| volltext | 42% | 51% | 55% | 1 ms |
| vektor | 57% | 78% | 85% | 129 ms |
| hybrid | 67% | 85% | 90% | 124 ms |

Ziel der Phase 0: mindestens 80% in den Top 5 (hybrid: 85%, erreicht).

## Top 5 nach Art der Frage

| Art | Fragen | volltext | vektor | hybrid |
| --- | --- | --- | --- | --- |
| fremdsprache | 18 | 0% | 94% | 94% |
| lang | 30 | 0% | 77% | 77% |
| nummer | 24 | 100% | 29% | 92% |
| serie | 48 | 92% | 96% | 96% |
| tippfehler | 24 | 79% | 96% | 96% |
| umschrieben | 60 | 0% | 62% | 62% |
| wortgleich | 36 | 100% | 94% | 100% |

## Durchsatz

| Schritt | Menge | Dauer | Pro Minute |
| --- | --- | --- | --- |
| OCR (nur Seiten ohne Textschicht; lokal, 4 Kerne) | 209 Seiten im letzten Lauf | 216.9 s | 58 Seiten |
| Text lesen (PDF/Office) | 809 Seiten | 3.2 s | 15.117 Seiten |
| Einbettung (bge-m3) | 1512 Abschnitte, 809 Seiten | 667.3 s | 73 Seiten, 136 Abschnitte |
| Gesamter letzter Lauf | 809 Seiten, 461 Dateien | 888.8 s | 55 Seiten |

Gemessen auf 4 Prozessorkernen (x86_64), ohne Grafikkarte.

## Nicht in den Top 5 (hybrid): 36 von 240

- Darf man beim Lackieren das Handy dabeihaben? [umschrieben] -> Organisation/Hausordnung_Standort_Bahnhofstrasse.docx (nicht in Top 10)
- Wo ist das scharfe Zeug zum Putzen von Niro-Nähten weggesperrt? [umschrieben] -> Werkstatt/Gefahrstoffverzeichnis.xlsx (Rang 6)
- Welche Dübel müssen wir aus dem Regal nehmen, weil sie brechen können? [umschrieben] -> Scans/scan_0051.pdf (nicht in Top 10)
- Welche offenen Punkte hat der englische Techniker bei der Inbetriebnahme der Plasmaanlage notiert? [fremdsprache] -> Scans/scan_0057.pdf (nicht in Top 10)
- Was haben wir mit dem säumigen Holzbetrieb übers Abstottern ausgemacht? [umschrieben] -> Buchhaltung/Mahnwesen/scan_0149.pdf (nicht in Top 10)
- Wo ist der Wirtshauszettel vom Mittagessen mit den Leuten von der Wohnbaugesellschaft? [umschrieben] -> Buchhaltung/Ablage/IMG_2291.jpg (nicht in Top 10)
- Geht sich das im Herbst mit dem Geld am Bankkonto aus oder rutschen wir ins Minus? [umschrieben] -> Bank/Mappe2.xlsx (Rang 7)
- Wie viel mussten wir dem Glaser für die Scheiben vom Weinbauern im Voraus überweisen? [umschrieben] -> Buchhaltung/Eingangsrechnungen/2024/Glas_Lackner_AZ-24-0212.pdf (Rang 6)
- Wer schuldet uns aktuell am längsten Geld? [umschrieben] -> Buchhaltung/Offene_Posten/OP_Debitoren_2024-09-30.xlsx (nicht in Top 10)
- Wo sind die Folien für den Termin mit unserem Kundenbetreuer vom Geldinstitut? [umschrieben] -> Bank/Unbenannt.pptx (nicht in Top 10)
- Welcher Strafaufschlag droht, wenn wir beim Girokonto tiefer ins Minus rutschen als das Limit? [lang] -> Bank/Kredite/Kreditzusage_Volksbank_2024-02-06.pdf (Rang 6)
- Auf welchem Kontoauszug ist die Auslandsüberweisung in Pfund an Brightforge abgebucht? [serie] -> Bank/Kontoauszuege/2024/Kontoauszug_2024_04.pdf (Rang 6)
- Kontoauszug mit der Rückbuchung der Strom-Lastschrift von Energie Murfeld [serie] -> Bank/Kontoauszuege/2024/Kontoauszug_2024_02.pdf (Rang 8)
- 12 E 2317/24k [nummer] -> Personal/Lohn/scan_0455.pdf (nicht in Top 10)
- Wie viele Miese darf ich mir höchstens erlauben? [lang] -> Personal/Betriebsvereinbarungen/BV_Gleitzeit_2023.pdf (nicht in Top 10)
- Wie lange fällt die Kollegin aus der Pulverei noch aus? [umschrieben] -> Personal/Zeiterfassung/IMG_4533.jpg (nicht in Top 10)
- Welche Noten hat unser Bursch heuer heimgebracht? [umschrieben] -> Personal/Lehrlinge/IMG_4610.jpg (nicht in Top 10)
- Wo beschwert sich jemand, dass es an den Brüstungen schon nach ein paar Monaten braun herunterrinnt? [umschrieben] -> Projekte/P-2024-007_Wohnanlage_Sonnleiten/scan_0101.pdf (Rang 6)
- Was verrechnet uns der Glaser, wenn wir seine Böcke nicht rechtzeitig zurückgeben? [umschrieben] -> Projekte/P-2024-033_Weingut_Tschermonegg/scan_0077.pdf (Rang 6)
- Bis wann müssen wir beim Anbau des Frächters noch für Fehler geradestehen? [umschrieben] -> Projekte/P-2024-015_Kernstock_Lagerhalle/Abnahmeprotokoll_Halle.pdf (nicht in Top 10)
- Wann sind wir beim dritten Block mit dem Anschrauben der Brüstungen dran? [umschrieben] -> Projekte/P-2024-007_Wohnanlage_Sonnleiten/Terminplan_Montage.xlsx (nicht in Top 10)
- Welche Leitung haben wir bei der Reklamesäule vom Kfz-Händler erwischt? [umschrieben] -> Projekte/P-2025-004_Autohaus_Pichlmaier/IMG_4127.jpg (nicht in Top 10)
- Schmelze 482913 [nummer] -> Projekte/P-2024-015_Kernstock_Lagerhalle/scan_0058.pdf (nicht in Top 10)
- Wie lange muss das Gerippe beim Frächter aushalten, wenn drinnen alles brennt? [lang] -> Projekte/P-2024-015_Kernstock_Lagerhalle/LV_Stahltragwerk_ausgepreist.pdf (nicht in Top 10)
- Ab wann gehört der Platz draußen neben dem Beschichtungswerk auch uns zum Abstellen und was zahlen wir dafür? [umschrieben] -> Verträge/Miete/Nachtrag1_Mietvertrag.docx (nicht in Top 10)
- Um welche Zeit kommt die Kommission wegen der neuen Kabine zu uns heraus? [umschrieben] -> Behörden/IMG_4417.jpg (nicht in Top 10)
- versichrungs ubersicht selbstbehalt je sparte [tippfehler] -> Versicherungen/Versicherungsübersicht_2025.xlsx (nicht in Top 10)
- In welchen Abständen muss ein Gutachter kommen und ausmessen, was bei der Lackiererei beim Kamin rauskommt? [lang] -> Behörden/Bescheid_Betriebsanlage_Bahnhofstrasse.pdf (nicht in Top 10)
- Welche Privatkundin droht uns wegen der Verfärbungen mit einem Sachverständigen? [umschrieben] -> Kunden/Hirzberger/scan_0412.pdf (Rang 7)
- Müssen wir den neuen Aufschlag vom Eisenhändler auch für Material zahlen, das schon vorher geordert war? [umschrieben] -> Lieferanten/Stahlhandel_Murtal/scan_0087.pdf (Rang 7)
- Ab welcher Stückzahl sollen wir Flexscheiben fürs Nirosta nachordern? [umschrieben] -> Einkauf/Mindestbestaende_Lager.xlsx (nicht in Top 10)
- Was haben wir mit dem Trägerlieferanten an Rückvergütung ab Jänner ausgemacht? [umschrieben] -> Einkauf/Dokument2.docx (nicht in Top 10)
- Wie teuer ist beim Lokalblatt eine halbseitige Einschaltung im Lehrlingsheft? [umschrieben] -> Marketing/scan_0340.pdf (Rang 7)
- Was verlangen wir, wenn wir den Notabgang am Wirtshaus alle zwölf Monate kontrollieren kommen? [lang] -> Kunden/Kirchenwirt_Paierl/Angebot_AN-2024-203_Aussenstiege.pdf (nicht in Top 10)
- Bis wann müssen wir uns beim Zinkbetrieb rühren, wenn wir etwas zu bemängeln haben? [lang] -> Lieferanten/Verzinkerei_Obersteier/scan_0102.pdf (Rang 7)
- Wie viel Geld ist fürs Bekleben unserer Autos vorgesehen? [lang] -> Marketing/Marketingplan_2025.pdf (Rang 6)

## Anmerkungen zur Messung (von Hand ergänzt, 2026-12-12)

Alle Zahlen stammen aus einem synthetischen Korpus. Die Tabellen oben zeigen den Stand **nach**
der Korrektur der Rangfusion. Der erste, unabhängige Lauf steht hier getrennt davon.

**Warum dieser Bestand.** Die 88 % aus `messung_synthetisch_bge-m3.md` stammen von 94 Dokumenten und
80 Fragen, und Gewicht und Listentiefe der Fusion wurden an genau diesen Fragen eingestellt. Der
neue Bestand (`testdaten_hart/`, anderer erfundener Betrieb) ist fünfmal so groß und absichtlich
schwieriger: Serien fast gleicher Dokumente, 30 Dokumente mit fünf oder mehr Seiten, 209 Seiten ohne
Textschicht, 138 nichtssagende Dateinamen, englische Dokumente und sieben Arten von Fragen statt zwei.
Sechs Autoren (Claude-Agenten) haben je einen Bereich mit 40 Fragen geschrieben, ohne `src/`, `tests/`,
`docs/` und die alten Fragen zu lesen. Ihr Auftrag steht in `werkzeuge/inhalte_hart/LIESMICH.md`.

**Erster unabhängiger Lauf (Suche unverändert, Stand von `main`).**

| Suche | Top 1 | Top 5 | Top 10 |
| --- | --- | --- | --- |
| volltext | 42% | 51% | 55% |
| vektor | 57% | 78% | 85% |
| hybrid | 48% | 79% | 85% |

Die Hybridsuche verfehlte damit das Ziel von 80 % knapp (189 von 240) und lag 9 Punkte unter der
Zahl aus dem ersten Bestand. Nach Art der Frage (hybrid, Top 5): wortgleich 100 %, serie 98 %,
tippfehler 96 %, fremdsprache 83 %, lang 80 %, umschrieben 60 %, **nummer 33 %**.

**Befund.** Wer nur eine Rechnungs-, Auftrags- oder Polizzennummer eintippte, bekam das Dokument in
zwei von drei Fällen nicht, obwohl die Volltextsuche es in allen 24 Fällen in den Top 5 hatte (23-mal
auf Platz 1). Ursache war die Fusion: Mit doppeltem Gewicht für die Vektorsuche hatte ein Dokument, das nur
die Volltextsuche kennt, weniger Punkte als jedes der zehn Vektortreffer. Es konnte also nie unter die
ersten zehn kommen. 18 der 51 Fehler des ersten Laufs waren solche weggeworfenen Volltexttreffer. Im ersten
Bestand fiel das nicht auf, weil dort keine Frage nur aus einer Nummer besteht.

**Korrektur (danach gemessen, nicht mehr unabhängig).** Die Volltextsuche fragt jetzt zusätzlich mit UND.
Ein Dokument, in dem ein Abschnitt alle Suchwörter enthält, zählt mit Gewicht 3 (Vektor: 2). Treffer auf
nur einzelne Wörter zählen in der Fusion nicht mehr, sie füllen die Liste nur hinten auf.

| Bestand | Fusion | Top 1 | Top 5 | Top 10 |
| --- | --- | --- | --- | --- |
| härterer Bestand (240 Fragen) | erster Lauf | 48% | 79% | 85% |
| härterer Bestand (240 Fragen) | nach Korrektur | 67% | 85% | 90% |
| erster Bestand (80 Fragen) | vorher | 65% | 88% | 95% |
| erster Bestand (80 Fragen) | nach Korrektur | 78% | 89% | 96% |

Die Gewichte wurden am härteren Bestand gewählt, der erste Bestand diente als Gegenprobe: Dort ist kein
Wert schlechter geworden, der erste Platz stieg von 65 % auf 78 %. Das Ergebnis hängt kaum am genauen Gewicht:
Zwischen 2,5 und 4 für vollständige Treffer ändert sich auf beiden Beständen keine Zahl. Entscheidend ist,
dass Treffer auf einzelne Wörter nicht mehr mitzählen. Schon mit einem Zehntel Gewicht fällt der erste
Platz im härteren Bestand von 67 % auf 59 %.

**Einordnung.**

- Belastbar ist jetzt: rund 85 % in den Top 5 bei 240 Fragen, mit einer statistischen Unsicherheit von
  etwa ±5 Punkten. Die 85 % sind nach einer Korrektur an denselben Fragen gemessen und deshalb eher
  günstig, die 79 % des ersten Laufs sind die untere, unabhängige Zahl.
- Die verbleibende Schwäche sind umschriebene Fragen in Alltagssprache: 62 % in den Top 5 (erster
  Bestand: 78 %), bei langen Dokumenten 77 %. 23 der 36 verbliebenen Fehler sind umschriebene Fragen.
  Hier findet die Volltextsuche nichts, und die Vektorsuche allein entscheidet. Mehr Dokumente heißt mehr
  ähnliche Kandidaten. Bei 461 Dokumenten steht das richtige in 93 % der Fälle unter den ersten 50 der
  Vektorsuche. Ein Nachsortieren dieser Kandidaten (Reranker) wäre der nächste Hebel, ist aber nicht gebaut.
- Nach Dateityp (hybrid, Top 5, nach Korrektur): Fotos 10 von 15, Tabellen 23 von 29, PDF 128 von 149
  (Textschicht und Scans zusammen), Word 32 von 35.
- Zwei Nummernfragen bleiben offen. „Schmelze 482913“ scheitert, weil das Wort im englischen Zeugnis nicht
  steht („Heat No.“) und damit nicht alle Suchwörter treffen.
- Ob eine Frage versehentlich von einem zweiten Dokument aus einem anderen Bereich ebenso gut beantwortet
  wird, wurde nicht von Hand geprüft. Solche Fälle würden die Quote zu niedrig erscheinen lassen.
- Durchsatz bei fünffacher Menge: 55 Seiten pro Minute gesamt, 15 Minuten für 461 Dateien auf 4 Kernen.
  Die Antwortzeit bleibt bei rund 130 ms.
- Ein echter Bestand ist weiterhin nicht gemessen.
