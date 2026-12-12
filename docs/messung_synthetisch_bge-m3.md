# Auswertung docnode Phase 0

Index: 94 Dateien, 144 Seiten, 211 Abschnitte, Einbetter: bge-m3. Fragen: 80.

**Datengrundlage: synthetischer Korpus (94 Dokumente, 80 Fragen).**

## Trefferquote (richtiges Dokument unter den ersten N)

| Suche | Top 1 | Top 5 | Top 10 | Antwortzeit Median |
| --- | --- | --- | --- | --- |
| volltext | 49% | 51% | 55% | 0 ms |
| vektor | 74% | 88% | 95% | 129 ms |
| hybrid | 65% | 88% | 95% | 134 ms |

Ziel der Phase 0: mindestens 80% in den Top 5 (hybrid: 88%, erreicht).

## Top 5 nach Art der Frage

| Art | Fragen | volltext | vektor | hybrid |
| --- | --- | --- | --- | --- |
| umschrieben | 40 | 2% | 78% | 78% |
| wortgleich | 40 | 100% | 98% | 98% |

## Durchsatz

| Schritt | Menge | Dauer | Pro Minute |
| --- | --- | --- | --- |
| OCR (nur Seiten ohne Textschicht; lokal, 4 Kerne) | 40 Seiten im letzten Lauf | 41.1 s | 58 Seiten |
| Text lesen (PDF/Office) | 144 Seiten | 0.6 s | 13.550 Seiten |
| Einbettung (bge-m3) | 211 Abschnitte, 144 Seiten | 102.0 s | 85 Seiten, 124 Abschnitte |
| Gesamter letzter Lauf | 144 Seiten, 94 Dateien | 144.1 s | 60 Seiten |

Gemessen auf 4 Prozessorkernen (x86_64), ohne Grafikkarte.

## Nicht in den Top 5 (hybrid): 10 von 80

- Wie viele Kilometer darf der Chef mit seinem Stromer jährlich abspulen? [umschrieben] -> Verträge/Leasing_2.pdf (Rang 8)
- Wie rasch müssen wir im Winter bei den Mehrparteienhäusern auftauchen, wenn alles kalt ist? [umschrieben] -> Verträge/Wartungsvertrag_Heimstatt_Traun.pdf (nicht in Top 10)
- Bis wann müssen wir in der Kita für Fehler geradestehen? [umschrieben] -> Projekte/Kindergarten_Oberweidach/Abnahmeprotokoll.pdf (Rang 10)
- Welcher Händler will uns nichts mehr schicken, solange wir säumig sind? [umschrieben] -> Scans/Posteingang/scan_20240628_0005.pdf (Rang 10)
- Was kostet uns jeder Tag Verspätung in der Kita? [umschrieben] -> Projekte/Kindergarten_Oberweidach/Auftragsschreiben_Gemeinde.pdf (nicht in Top 10)
- Lieferschein LS-88213 [wortgleich] -> Scans/Handy/IMG_4502.jpg (nicht in Top 10)
- Welcher Monteur hat heuer den Schein für den Umgang mit Kühlgasen gemacht? [umschrieben] -> Scans/Handy/IMG_5120.jpg (Rang 6)
- Was verdient man laut unserer Jobanzeige mindestens? [umschrieben] -> Personal/Neu Microsoft Word-Dokument.docx (Rang 7)
- Was verlangen wir, wenn wir bei jemandem daheim die Gasheizung durchchecken? [umschrieben] -> Kalkulation/Preisliste_2024.xlsx (Rang 7)
- Wann ist die Firma über Weihnachten geschlossen? [umschrieben] -> Personal/Urlaubsplan_2024.xlsx (nicht in Top 10)

## Anmerkungen zur Messung (von Hand ergänzt, 2026-12-12)

Alle Zahlen stammen aus dem synthetischen Korpus. Die umschriebenen Fragen dort teilen
absichtlich fast kein Wort mit dem Dokument. Ein echter Bestand liegt vermutlich dazwischen.

**Rangfusion vorher und nachher.** Mit der ursprünglichen Fusion (Abschnittsebene, je Teilsuche
80 Abschnitte, beide Listen gleich gewichtet) war die Hybridsuche schlechter als die Vektorsuche
allein:

| Fusion | Top 1 | Top 5 | Top 10 | Top 5 umschrieben | Top 5 wortgleich |
| --- | --- | --- | --- | --- | --- |
| ursprünglich | 57% | 72% | 85% | 45% | 100% |
| jetzt (Dokumentebene, je Teilsuche 10 Dokumente, Vektor doppelt gewichtet) | 65% | 88% | 95% | 78% | 98% |
| zum Vergleich: nur Vektor | 74% | 88% | 95% | 78% | 98% |

Ursache: Die Volltextsuche verknüpft die Wörter mit ODER und liefert fast immer eine volle Liste.
Bei 211 Abschnitten stand damit fast jedes Dokument in beiden Listen, und zwei mittelmäßige
Ränge schlugen den ersten Platz der Vektorsuche.

**Einschränkungen.**

- Gewicht und Listentiefe wurden an denselben 80 Fragen gewählt, mit denen gemessen wird.
  Die 88 % sind deshalb eher zu günstig und müssen am echten Bestand bestätigt werden.
- Auf diesem Korpus bringt die Hybridsuche gegenüber der reinen Vektorsuche keinen Gewinn in den
  Top 5 und kostet beim ersten Platz 9 Punkte (65 % statt 74 %). Der Volltext hilft hier nur bei
  wortgleichen Fragen auf Platz 1 (95 % statt 90 %).
- Einbettung: 83 Seiten bzw. 122 Abschnitte pro Minute auf 4 Kernen ohne Grafikkarte
  (Stapelgröße 8, Abschnitte dateiweise). Dazu kommen einmalig rund 80 Sekunden für den Start
  des Modells. Eine Suchanfrage braucht rund 130 ms, fast alles davon für die Einbettung der Frage.
- OCR: Seit 2026-12-12 laufen mehrere Dateien gleichzeitig. Auf demselben Korpus und Rechner
  (40 Seiten ohne Textschicht in 34 Dateien, 4 Kerne) stieg der Durchsatz von 23 auf 58 Seiten
  pro Minute, der gesamte Lauf mit Einbettung von 41 auf 60 Seiten pro Minute. Der erkannte Text
  ist Zeichen für Zeichen gleich geblieben, die Trefferquoten deshalb auch. Der Faktor 2,5 statt 4
  liegt daran, dass jede Datei gut 1 Sekunde festen Aufwand hat und sich die vier Kerne bei voller
  Last gegenseitig bremsen. Die Scans sind hier sauber und fast alle einseitig; echte Scans
  brauchen je Seite eher länger.
- Die OCR-Quelle `claude` (Cloud) ist in dieser Messung nicht enthalten. Sie ist nur gegen einen
  Ersatzserver getestet.

**Nachtrag 2026-12-12: härterer Bestand.** Ein zweiter, größerer Bestand (461 Dokumente, 240 Fragen,
`docs/messung_synthetisch_hart.md`) hat einen Fehler der Fusion gezeigt: Dokumente, die nur die
Volltextsuche kennt, kamen nie unter die ersten zehn. Nach der Korrektur liegt die Hybridsuche auf diesem
ersten Bestand bei 78 % (Top 1), 89 % (Top 5) und 96 % (Top 10), wortgleich 100 %, umschrieben 78 %.
Die Tabellen oben zeigen den Stand davor.
