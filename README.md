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
| OCR | 23 Seiten pro Minute (praktisch ein Kern) |
| Einbettung mit BGE-M3 | 83 Seiten bzw. 122 Abschnitte pro Minute |
| Suchanfrage (Hybrid) | rund 130 ms |

Gewicht und Listentiefe der Rangfusion wurden an denselben 80 Fragen eingestellt. Die Werte
müssen am echten Bestand bestätigt werden.

Aufbau und Regeln: `docs/architektur.md` und `CLAUDE.md`.
