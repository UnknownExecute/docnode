# docnode

Lokale Dokumentensuche für KMU. Dieser Stand ist Phase 1: ein lokaler Dienst mit Web-Oberfläche
für den Einzelplatz (Ordner wählen, suchen mit Fundstelle und Vorschau, laufende Aktualisierung).
Darunter liegt die Pipeline aus Phase 0, die auch auf der Kommandozeile läuft und die
Suchqualität misst.

## Oberfläche starten

```bash
uv venv --python 3.12 .venv && . .venv/bin/activate && uv pip install -e ".[modell,dienst]"
docnode modell-laden                       # einmalig, etwa 2,3 GB
docnode dienst --ordner testdaten/korpus   # öffnet http://127.0.0.1:8765 im Browser
```

Weitere Ordner lassen sich in der Oberfläche hinzufügen oder mit mehreren `--ordner` angeben.
Quellordner werden nur gelesen. Der Index liegt unter `index/dienst.db`. Der Dienst lauscht nur
auf dem eigenen Rechner und baut keine Verbindung nach außen auf.

Unter Windows: venv mit `.venv\Scripts\activate` aktivieren. Scans und Fotos brauchen Tesseract
(mit Deutsch) und Ghostscript im Suchpfad. Ohne beides `docnode dienst --ohne-ocr` starten, dann
werden nur Dateien mit vorhandenem Text durchsucht. Ohne Modell geht `--einbetter keiner`
(nur Volltext, eigene Indexdatei mit `--db`).

## Klassifizierungsbericht

In der Oberfläche unter „Bericht“, oder auf der Kommandozeile mit `docnode bericht`: Vorschlag
einer Stufe je Dokument und Ordner (Stufen frei benennbar), erkannte personenbezogene Daten,
Duplikate, Export als HTML, XLSX, CSV oder Markdown. Die Software schlägt nur vor. Gültig ist,
was ein Mensch bestätigt, und jede Bestätigung steht mit Name und Zeit im Bericht. Je Dokument
führt docnode Vertraulichkeit (die bestätigte Stufe), Freigabe und Prüfdatum. Wer diese Angaben
schon in einem anderen Programm führt, liest sie mit `docnode lenkung-import liste.csv --quelle NAME`
aus einer CSV-Datei ein. Aufbau und
Grenzen in `docs/architektur.md` (Phase 2), Messung in `docs/messung_synthetisch_bericht.md`.

## Aus Claude heraus suchen

docnode lässt sich an Claude Desktop oder Claude Code anbinden (MCP). Dann beantwortet Claude
Fragen aus den eigenen Dokumenten und nennt die Fundstelle. Diese Anbindung ist **standardmäßig
aus**: Was Claude als Treffer oder Dokumenttext bekommt, geht an Anthropic und verlässt den Rechner.

```bash
uv pip install -e ".[claude]"
docnode mcp --db index/dienst.db --an-claude-freigeben            # alle Ordner im Index
docnode mcp --db index/dienst.db --an-claude-freigeben --ordner korpus   # nur dieser Ordner
```

Den Befehl startet man nicht selbst, sondern trägt ihn in Claude Desktop ein. Die Anleitung für
Windows, was genau übertragen wird und wie der domänenweite Betrieb später aussieht, steht in
`docs/claude_anbindung.md`. Jede Abfrage wird neben dem Index protokolliert.

## Fragen mit Quellenangabe (Assistent)

Der Assistent beantwortet eine Frage in ganzen Sätzen und nennt Pfad und Seite als Quelle. Er ist
**standardmäßig aus** und braucht ein Sprachmodell. Mit einem lokalen Modellserver (Ollama,
llama.cpp) verlässt nichts den Rechner. Mit Claude gehen Frage und Fundstellen an Anthropic, und
zwar nur aus Dokumenten, deren bestätigte Stufe dafür freigegeben ist.

```bash
docnode dienst --ordner testdaten/korpus --assistent lokal --sprachmodell-name <modell>
docnode fragen "Wie lange ist die Kündigungsfrist der Lagerhalle?" --db index/docnode.db
docnode dienst --ordner /pfad --assistent claude --an-claude-freigeben --cloud-stufen "öffentlich,intern"
```

Antworten kommen nur aus Dokumenten, die der Benutzer lesen darf. Einrichtung, Grenzen und was
bisher nur gegen einen Ersatzserver geprüft ist, steht in `docs/assistent.md`.

## Kommandozeile und Messung

```bash
sudo apt-get install tesseract-ocr tesseract-ocr-deu tesseract-ocr-eng ghostscript
uv venv --python 3.12 .venv && . .venv/bin/activate
uv pip install -e ".[dev,modell]"
docnode modell-laden                 # einmalig, etwa 2,3 GB von huggingface.co und us.aws.cdn.hf.co

docnode indexieren korpus            # eigener Ordner, wird nur gelesen
docnode suchen "Wann läuft der Leasingvertrag aus?"
docnode auswerten --fragen fragen.csv
```

`fragen.csv` hat die Spalten `frage,erwartete_datei` und freiwillig `art`.
Ohne eigenen Bestand: `docnode indexieren testdaten/korpus --db index/synth.db` und
`docnode auswerten --fragen testdaten/fragen.csv --db index/synth.db`.

## Stand der Messung

Alle Zahlen stammen aus dem **synthetischen** Korpus (94 Dokumente, 144 Seiten, 80 Fragen),
gemessen auf 4 Prozessorkernen ohne Grafikkarte. Details in `docs/messung_synthetisch_bge-m3.md`
(mit BGE-M3) und `docs/messung_synthetisch_volltext.md` (nur Volltext).

Richtiges Dokument in den Top 5, Ziel mindestens 80 %:

| Suche | alle Fragen | wortgleich | umschrieben |
| --- | --- | --- | --- |
| Volltext | 51 % | 100 % | 2 % |
| Vektor (BGE-M3) | 88 % | 98 % | 78 % |
| Hybrid | 88 % | 98 % | 78 % |

| Durchsatz | Ergebnis |
| --- | --- |
| OCR (lokal) | 58 Seiten pro Minute (mehrere Dateien gleichzeitig; vorher 23) |
| Einbettung mit BGE-M3 | 85 Seiten bzw. 124 Abschnitte pro Minute |
| Suchanfrage (Hybrid) | rund 130 ms |

Gewicht und Listentiefe der Rangfusion wurden an denselben 80 Fragen eingestellt. Die Werte
müssen am echten Bestand bestätigt werden.

## OCR-Quelle

Standard ist die lokale OCR (Tesseract über OCRmyPDF), dabei verlässt nichts den Rechner.
Wer bei schlechten Scans oder Handschrift bessere Ergebnisse braucht, kann ausdrücklich auf
Claude umstellen:

```bash
uv pip install -e ".[cloud]"
export ANTHROPIC_API_KEY=...          # oder: ant auth login
docnode indexieren korpus --ocr-quelle claude
```

Dann gehen die Seiten ohne Textschicht an die Anthropic-API, und nur diese. Das kostet je Seite.
Der Bericht nennt, wie viele Dateien gesendet wurden. Diese Option ist getestet, aber noch nicht
gegen die echte API gemessen.

Aufbau und Regeln: `docs/architektur.md` und `CLAUDE.md`.
