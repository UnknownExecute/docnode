# Architektur Phase 0

Phase 0 ist ein Machbarkeitstest ohne Oberfläche. Er beantwortet zwei Fragen:
Findet die Hybridsuche das richtige Dokument (Ziel: 80 % in den Top 5), und wie viele
Seiten pro Minute schafft die Verarbeitung ohne Grafikkarte?

## Regeln

- Quellordner werden nur gelesen, nie verändert.
- Kein Netzwerkzugriff zur Laufzeit. Modelle werden einmalig lokal abgelegt. Einzige weitere
  Ausnahme ist die Cloud-OCR, wenn sie ausdrücklich eingeschaltet wird (siehe unten).
- Python, jede Stufe als eigenes Modul mit Tests.

## Weg eines Dokuments

| Schritt | Modul | Was passiert |
| --- | --- | --- |
| 1 Einlesen | `einlesen.py` | Ordner durchlaufen; je Datei Pfad, Größe, Änderungsdatum, SHA-256, Rechte und Besitzer. Versteckte Dateien, Sperrdateien und Verknüpfungen werden übersprungen. |
| 2a Text | `text.py` | Vorhandenen Text lesen: PDF (pypdf, je Seite), DOCX (mit Tabellen, Kopf- und Fußzeile), XLSX (je Blatt), PPTX (je Folie mit Notizen), TXT/MD. |
| 2b OCR | `ocr.py`, `ocr_claude.py` | Nur ohne Textschicht. Quelle `lokal` (Standard): PDFs über OCRmyPDF (`--skip-text`, Deutsch+Englisch, Drehung und Schräglage korrigiert), Bilder direkt über Tesseract. Quelle `claude`: Seiten ohne Text gehen an die Anthropic-API. Mehrere Dateien laufen gleichzeitig. Ausgabe nur in einen temporären Ordner. |
| 3 Abschnitte | `abschnitte.py` | Je Seite Abschnitte bis 1200 Zeichen mit 200 Zeichen Überlappung, geschnitten an Absatz- und Satzgrenzen. |
| 4 Einbettung | `einbettung.py` | BGE-M3, dichte Vektoren mit 1024 Dimensionen, auf dem Prozessor. |
| 5 Index | `speicher.py` | SQLite: Tabellen `dateien` und `abschnitte`, Volltext mit FTS5, Vektoren mit sqlite-vec (Kosinus). |
| 6 Suche | `suche.py` | Volltext (BM25) und Vektorsuche liefern je ihre besten 10 Dokumente, zusammengeführt mit Reciprocal Rank Fusion (k = 60, Vektor doppelt gewichtet). Ausgabe je Dokument die beste Fundstelle mit Seite. |
| Messen | `auswertung.py` | `fragen.csv` lesen, Trefferquote Top 1/5/10 je Suchart, Durchsatz je Schritt. |

`pipeline.py` verbindet die Schritte, `cli.py` ist die Kommandozeile, `typen.py` enthält die
gemeinsamen Datentypen und `netzsperre.py` setzt die Netzwerkregel durch.

## Entscheidungen

- **Eine Datei, ein Index.** SQLite braucht keine Installation. SQL steht nur in `speicher.py`,
  damit der Wechsel auf Postgres mit pgvector später eine Speicherschicht betrifft und nicht die Suche.
- **OCR-Entscheidung je Seite.** Ein PDF geht in die OCR, sobald eine Seite weniger als 30
  sichtbare Zeichen hat. Seiten mit Textschicht behalten ihren Text.
- **Fortsetzbar.** Dateien mit unveränderter Prüfsumme werden übersprungen, fehlende Dateien
  beim nächsten Lauf aus dem Index gelöscht. Fehler an einer Datei werden vermerkt und stoppen nichts.
- **Deutsch im Volltext.** FTS5 hat keine deutsche Stammformbildung. Wörter ab vier Buchstaben
  suchen deshalb als Wortanfang ("rechnung*" findet "Rechnungsnummer"). Zusammengesetzte Wörter,
  in denen der Begriff hinten steht, findet nur die Vektorsuche.
- **Dateiname zählt mit.** Der Pfad steht mit halbem Gewicht im Volltextindex.
- **Stapelweise mit paralleler OCR.** Die Pipeline nimmt je 32 Dateien: Text lesen, dann OCR für
  alle Dateien des Stapels gleichzeitig, dann Einbettung und Index. Die Kerne werden verteilt:
  Ein einseitiger Scan bekommt einen Kern, ein PDF mit vielen leeren Seiten entsprechend mehr
  (OCRmyPDF `--jobs`). OCR und Einbettung laufen nacheinander, damit sie sich die Kerne nicht streitig machen.
- **OCR-Quelle einstellbar, Cloud nur auf Verlangen.** Standard ist `lokal`. Mit
  `--ocr-quelle claude` (in der Pipeline `ocr_quelle="claude"`) liest Claude die Seiten ohne
  Textschicht. Das ist bei schlechten Scans und Handschrift besser, kostet je Seite und die Seiten
  verlassen das Haus. Deshalb ist die Trennung hart: Der Hauptprozess bleibt auch dann vom Netz
  gesperrt. Er startet je Datei den Hilfsprozess `python -m docnode.ocr_claude`, der genau diese
  Datei liest, nur die Seiten ohne Text sendet (je Anfrage höchstens 10) und den Text zurückgibt.
  Seiten mit Textschicht, der Index und alle anderen Dateien gehen nie hinaus. Je Datei steht in
  `dateien.ocr_quelle`, woher der OCR-Text stammt, und der Bericht nennt die Zahl der gesendeten
  Dateien. Zugangsdaten kommen aus `ANTHROPIC_API_KEY` oder `ant auth login`, das Modell aus
  `--claude-modell` (Standard `claude-opus-5-5`). Die Zuordnung zu Klassifizierungsstufen
  (welche Ordner überhaupt in die Cloud dürfen) fehlt noch und gehört zu einer späteren Phase.
- **pypdf statt PyMuPDF.** PyMuPDF wäre schneller, steht aber unter AGPL. Für ein
  Verkaufsprodukt ist pypdf (BSD) die sichere Wahl.
- **Rechte werden gespeichert, aber noch nicht geprüft.** Phase 0 legt Unix-Rechte und Besitzer
  ab. Die Auflösung von Windows-Rechten und Gruppen ist eine eigene offene Frage für Phase 3.

## Bekannte Grenzen

- Kein altes Office (`.doc`, `.xls`, `.ppt`), keine E-Mails, keine kennwortgeschützten PDFs.
  Der Lauf zählt übersprungene Endungen.
- XLSX-Formeln liefern nur den gespeicherten Wert.
- Die lokale OCR ist durch die Rechenzeit begrenzt (rund 3 Kernsekunden je Seite, davon etwa
  1 Sekunde für Drehung und Schräglage). Mehr Tempo bringt nur mehr Kerne oder der Verzicht
  auf diese Korrekturen.
- Die Cloud-OCR ist gegen einen Ersatzserver getestet, aber noch nicht gegen die echte
  Anthropic-API gelaufen (kein Schlüssel vorhanden). Trefferquote, Kosten und Tempo sind offen.
  Fehlen die Zugangsdaten, wird das je Datei als Fehler vermerkt und nichts gesendet.
- Die Vektorsuche in sqlite-vec vergleicht mit allen Vektoren. Das reicht für einige
  hunderttausend Abschnitte und ist bei größeren Beständen neu zu bewerten.
- Der Index liegt im Klartext vor. Verschlüsselung gehört zu Phase 3.

## Testdaten

`testdaten/korpus` ist ein synthetischer Bestand eines erfundenen Haustechnikbetriebs:
94 Dokumente (28 Text-PDFs, 24 Scans ohne Textschicht, 10 Fotos, 16 DOCX, 8 XLSX, 5 PPTX, 3 TXT),
erzeugt von `werkzeuge/korpus_erzeugen.py`. `testdaten/fragen.csv` enthält 80 Fragen, je zur
Hälfte `wortgleich` und `umschrieben` (kein Inhaltswort der Frage kommt im Zieldokument vor).
Zahlen daraus zeigen, dass die Pipeline funktioniert. Über echte Bestände sagen sie wenig:
Die Texte sind sauberer und die Scans gleichmäßiger als in der Praxis.

Für den eigenen Bestand: Dokumente nach `./korpus`, Fragen nach `./fragen.csv`
(Spalten `frage,erwartete_datei`, freiwillig `art`), dann `docnode indexieren` und `docnode auswerten`.
