# docnode

Lokale Dokumentensuche für KMU. Dieser Stand ist Phase 0: ein Machbarkeitstest auf der
Kommandozeile, der einen Ordner einliest, Text erkennt, indexiert und die Suchqualität misst.

## Schnellstart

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
