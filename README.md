# docnode

Lokale Dokumentensuche für KMU. Dieser Stand ist Phase 0: ein Machbarkeitstest auf der
Kommandozeile, der einen Ordner einliest, Text erkennt, indexiert und die Suchqualität misst.

## Schnellstart

```bash
sudo apt-get install tesseract-ocr tesseract-ocr-deu tesseract-ocr-eng ghostscript
uv venv --python 3.12 .venv && . .venv/bin/activate
uv pip install -e ".[dev,modell]"
docnode modell-laden                 # einmalig, etwa 2,3 GB von huggingface.co

docnode indexieren korpus            # eigener Ordner, wird nur gelesen
docnode suchen "Wann läuft der Leasingvertrag aus?"
docnode auswerten --fragen fragen.csv
```

`fragen.csv` hat die Spalten `frage,erwartete_datei` und freiwillig `art`.
Ohne eigenen Bestand: `docnode indexieren testdaten/korpus --db index/synth.db` und
`docnode auswerten --fragen testdaten/fragen.csv --db index/synth.db`.

## Stand der Messung

Alle Zahlen stammen aus dem **synthetischen** Korpus (94 Dokumente, 144 Seiten, 80 Fragen),
gemessen auf 4 Prozessorkernen ohne Grafikkarte. Details in `docs/messung_synthetisch_volltext.md`.

| Messung | Ergebnis |
| --- | --- |
| Nur Volltext, Top 5, wortgleiche Fragen | 100 % |
| Nur Volltext, Top 5, umschriebene Fragen | 2 % |
| OCR | 21 Seiten pro Minute (praktisch ein Kern) |
| Hybridsuche und Einbettung mit BGE-M3 | noch nicht gemessen |

Aufbau und Regeln: `docs/architektur.md` und `CLAUDE.md`.
