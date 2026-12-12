# docnode

Lokale Dokumentensuche für KMU. Stand: Phase 2 (Klassifizierungsbericht) auf Phase 1 (lokaler
Dienst mit Web-Oberfläche für den Einzelplatz) und der Pipeline aus Phase 0. Umfang und Aufbau
stehen in `docs/architektur.md`, die HTTP-Schnittstelle in `docs/schnittstelle.md`, die
Claude-Anbindung in `docs/claude_anbindung.md`, der Assistent mit Quellenangabe (Stufe 4) in
`docs/assistent.md`, der Machbarkeitstest zur Rechteprüfung für
Windows-Freigaben (Phase 3) in `docs/rechtepruefung.md`.

## Feste Regeln

1. **Quellordner werden nur gelesen, nie verändert.** Dateien nur im Modus `rb` öffnen.
   Index, Modelle und OCR-Zwischendateien liegen außerhalb des Quellordners
   (`pipeline.pruefe_trennung` erzwingt das).
2. **Kein Netzwerkzugriff zur Laufzeit.** Ausnahmen sind nur `docnode modell-laden`
   (`einbettung.lade_modell`) und die Cloud-OCR, wenn sie mit `--ocr-quelle claude`
   ausdrücklich eingeschaltet ist. Alle anderen Befehle rufen zuerst `netzsperre.sperren()` auf,
   und auch bei Cloud-OCR bleibt der Hauptprozess gesperrt: Nur der Hilfsprozess
   `ocr_claude.py` spricht mit der Anthropic-API. Standard ist `lokal`. Keine Telemetrie,
   keine weiteren Cloud-Dienste, kein Schlüssel im Repository oder im Index.
   Verbindungen auf dem eigenen Rechner (Loopback) sind kein Netzwerkzugriff in diesem Sinn:
   Der Dienst lauscht nur auf 127.0.0.1, und die Oberfläche lädt nichts von außen
   (keine CDN-Skripte, keine fremden Schriften).
   Nur im Firmenbetrieb (`docnode dienst --firmenbetrieb`, Phase 3) lauscht der Dienst auf der in
   den Einstellungen eingetragenen Adresse im Firmennetz, mit Anmeldung und TLS. Er nimmt dort
   Anfragen an, baut selbst aber weiter keine Verbindungen auf: Kennwörter prüft nur der
   Hilfsprozess `rechte_leser.py` am Verzeichnis.
   Die Claude-Anbindung (`docnode mcp`) ist kein Netzwerkzugriff von docnode, der Prozess bleibt
   gesperrt. Aber ihre Antworten gehen über Claude an Anthropic. Sie startet deshalb nur mit
   `--an-claude-freigeben`, ist kein Teil des Dienstes und öffnet den Index nur lesend.
   Der Assistent (`--assistent`, `docnode fragen`) ist standardmäßig aus. Mit `lokal` spricht er
   nur mit einem Modellserver auf Loopback. Mit `claude` (nur mit `--an-claude-freigeben`) bleibt
   der Hauptprozess gesperrt: Nur der Hilfsprozess `antwort_claude.py` spricht mit der
   Anthropic-API und bekommt nur Fundstellen aus Dokumenten, deren bestätigte Stufe in
   `--cloud-stufen` steht.
   Dritte Ausnahme (entschieden 12.12.2026): `docnode rechte-abgleich` liest Windows-Rechte vom
   Dateiserver (SMB) und Konten aus dem Verzeichnis (LDAPS). Auch hier bleibt der Hauptprozess
   gesperrt. Nur der Hilfsprozess `rechte_leser.py` baut Verbindungen auf, und er sperrt sich selbst
   auf die in den Einstellungen eingetragenen Server und Ports. Das Kennwort des Dienstkontos
   steht nie in den Einstellungen, im Repository oder im Index.
3. **Python, jede Stufe als eigenes Modul mit Tests.** Neue Funktion heißt neuer Test.
4. **Die Module reden nur über die Typen in `src/docnode/typen.py` miteinander.**
   SQL steht ausschließlich in `speicher.py`.
5. **Sprache:** Bezeichner, Kommentare, Ausgaben und Dokumentation auf Deutsch.
6. **Der Testsatz ist die Messlatte.** Nach jeder Änderung an Text, OCR, Abschnitten oder
   Suche die Auswertung laufen lassen und die Trefferquote mit `docs/messung_*.md` vergleichen.
   Zahlen aus dem synthetischen Korpus immer als solche kennzeichnen.

## Befehle

```bash
uv venv --python 3.12 .venv && . .venv/bin/activate
uv pip install -e ".[dev]"            # ohne Modell
uv pip install -e ".[dev,modell]"     # mit BGE-M3 (zieht PyTorch nach); dev enthält die Dienst-Pakete
uv pip install -e ".[dev,cloud]"      # mit Anthropic-Bibliothek für --ocr-quelle claude
# dev enthält auch die Bibliothek mcp für die Claude-Anbindung (allein: ".[claude]")
# Systempakete: tesseract-ocr tesseract-ocr-deu tesseract-ocr-eng ghostscript

pytest -q                             # alle Tests (OCR-Tests überspringen sich ohne Tesseract)

docnode modell-laden                  # einmalig, braucht huggingface.co
docnode indexieren korpus             # Standard: --db index/docnode.db --einbetter bge-m3
docnode indexieren korpus --ocr-quelle claude   # Cloud-OCR, braucht ANTHROPIC_API_KEY oder `ant auth login`
docnode suchen "Kündigungsfrist Lagerhalle"
docnode auswerten --fragen fragen.csv --bericht docs/messung.md

# Dienst mit Web-Oberfläche (Standard: --db index/dienst.db --port 8765, nur 127.0.0.1)
docnode dienst --ordner testdaten/korpus
# Firmenbetrieb (Phase 3): Anmeldung, Treffer nach Windows-Rechten, Anleitung in docs/firmenbetrieb.md
DOCNODE_DIENSTKONTO_KENNWORT=... docnode dienst --ordner /mnt/daten --firmenbetrieb docnode.toml
cd paket && docker compose up -d       # Firmenbetrieb als Container, Anleitung in docs/docker.md
cd oberflaeche && npm ci && npm run build   # Oberfläche neu bauen (Ausgabe: src/docnode/web_statisch/)
cd oberflaeche && npm test                  # Tests der Oberfläche

# Claude-Anbindung (MCP über stdin/stdout, standardmäßig aus; Anleitung in docs/claude_anbindung.md)
docnode mcp --db index/dienst.db --an-claude-freigeben [--ordner KENNUNG]

# Assistent mit Quellenangabe (standardmäßig aus; Anleitung in docs/assistent.md)
docnode dienst --ordner testdaten/korpus --assistent lokal --sprachmodell-adresse http://127.0.0.1:8080/v1
docnode fragen "Wie lange ist die Kündigungsfrist?" --db index/docnode.db --sprachmodell-name <modell>
docnode dienst --ordner /pfad --assistent claude --an-claude-freigeben --cloud-stufen "öffentlich,intern"
docnode assistent-auswerten --fragen testdaten/fragen.csv --db index/synth.db --art umschrieben \
    --sprachmodell-adresse http://127.0.0.1:8080/v1 --kennzeichnung "synthetischer Korpus"

# Klassifizierungsbericht (liest und schreibt nur den Index)
docnode bericht --db index/docnode.db --ausgabe bericht.html    # auch .xlsx, .csv, .md
docnode einstufen Personal "streng vertraulich" --als-ordner    # Entscheidung eines Menschen
docnode klassifizierung [--laden schema.json]                   # Stufen und Regeln als JSON
docnode lenken Personal --als-ordner --freigeben --pruefdatum 31.12.2027   # Freigabe und Prüfdatum
docnode lenkung-import liste.csv --quelle "Name der Quelle" [--nur-pruefen]  # aus anderem Programm

# Rechteabgleich (Phase 3): Windows-Rechte und Konten in den Index, Anleitung in docs/rechtepruefung.md
uv pip install -e ".[dev,domaene]"    # Bibliotheken für SMB und LDAP
DOCNODE_DIENSTKONTO_KENNWORT=... docnode rechte-abgleich --db index/dienst.db --einstellungen rechte.toml
docnode mcp --db index/dienst.db --an-claude-freigeben --windows-rechte   # Treffer nach diesen Rechten

# Synthetischer Korpus (liegt fertig unter testdaten/)
python werkzeuge/korpus_erzeugen.py && python werkzeuge/korpus_pruefen.py
docnode indexieren testdaten/korpus --db index/synth.db
docnode auswerten --fragen testdaten/fragen.csv --db index/synth.db --kennzeichnung "synthetischer Korpus"
# Messung des Berichts: beide Bestände als ein Ordner, Erwartung in testdaten/einstufung.csv
docnode indexieren testdaten --db index/bericht.db
docnode bericht-auswerten --db index/bericht.db --kennzeichnung "synthetischer Korpus"
```

## Hinweise

- `--einbetter keiner` baut nur den Volltextindex, `--einbetter hash` ist ein Ersatz ohne
  Modell für Tests. Beide sagen nichts über die Bedeutungssuche.
- Ein Index merkt sich seinen Einbetter. Für einen anderen Einbetter eine neue Indexdatei nehmen.
- Tesseract-Prozesse laufen mit `OMP_THREAD_LIMIT=1`, sonst blockieren sie sich gegenseitig.
- Der Dienst hält mehrere Quellordner in einem Index. Indexpfade beginnen mit der Kennung des
  Ordners (`korpus/Verträge/x.pdf`). `pipeline.indexiere` bekommt dafür `speicher.Bereich`.
- Nach Änderungen an `oberflaeche/` neu bauen und `src/docnode/web_statisch/` mit einchecken.
- Die OCR verarbeitet mehrere Dateien gleichzeitig (`ocr.ocr_parallel`, `--ocr-jobs` begrenzt die Kerne).
  Der Durchsatz der OCR ist deshalb die vergangene Zeit (`ocr_wand_sekunden`), nicht die Summe je Datei.
- Cloud-OCR: Die Tests in `tests/test_ocr_claude.py` laufen ohne Schlüssel gegen einen Ersatzserver
  auf 127.0.0.1. Welche Dateien an die API gingen, steht in `dateien.ocr_quelle`.
- Claude-Anbindung: `mcp_server.py` übersetzt nur nach MCP. Jede Abfrage geht mit einem `Benutzer`
  durch `auskunft.py`, die `Rechtepruefung` (`rechte.py`) und das Protokoll. Neue Wege von außen
  an den Index (HTTP mit Anmeldung, weitere Werkzeuge) gehen ebenfalls über `Auskunft`, nie direkt
  an `Speicher`. Auf der Standardausgabe von `docnode mcp` darf nur das Protokoll stehen.
- Assistent (Stufe 4): `assistent.py` kennt weder Index noch Netz. Die Fundstellen holt der Aufrufer
  und filtert sie vorher nach den Rechten des Benutzers (`Auskunft.frage`, `Dienst.frage` mit
  `zugang.filter`). Quellen der Antwort kommen aus dem Index, nie aus dem Text des Modells. Ein
  Cloud-Modell bekommt nur, was `einstufung.fuer_cloud_frei` durchlässt (bestätigte Stufe, im
  Zweifel nein). Die Tests in `tests/test_assistent.py` laufen ohne Modell und ohne Schlüssel
  gegen Ersatzserver auf 127.0.0.1. Nach Änderungen an Anweisung, Auswahl der Fundstellen oder
  Belegprüfung `docnode assistent-auswerten` mit einem lokalen Modell laufen lassen und mit
  `docs/messung_synthetisch_assistent.md` vergleichen. Mit Claude ist nichts davon echt gelaufen.
- Bericht (Phase 2): Die Software schlägt nur vor (`befunde`, abgeleitet), gültig ist, was ein
  Mensch bestätigt (`einstufungen`, wird nur angefügt). Nach Änderungen an `personendaten.py`,
  `klassifizierung.py` oder `duplikate.py` `ANALYSE_VERSION` erhöhen, `docnode bericht-auswerten`
  laufen lassen und mit `docs/messung_synthetisch_bericht.md` vergleichen. `testdaten/korpus`
  bleibt die Messlatte der Suche und wird dafür nicht verändert. Der Bericht trägt keine
  Klartextwerte personenbezogener Daten und landet nie im Quellordner.
- Lenkung: Je Dokument Vertraulichkeit (= bestätigte Stufe), Freigabe und Prüfdatum. Freigabe und
  Prüfdatum stehen in `lenkung` (nur anfügen, `lenkung.py`). Angaben aus einem anderen Programm
  kommen nur über `lenkung.importiere` herein und tragen dessen Namen als `herkunft`. Eine feste
  Anbindung an ein bestimmtes Programm gibt es bewusst nicht.
- Rechteprüfung (Phase 3): `acl.py` rechnet Windows-Zugriffslisten nach, `rechte.AclPruefung` filtert
  damit aus dem Index, im Zweifel immer Nein. Die strenge Prüfung (auch die Ordner über der Datei
  müssen lesbar sein) ist der Standard und bleibt es. Rechte und Konten schreibt `rechteabgleich.py`
  in den Index. Mit dem Netz spricht nur der Hilfsprozess `rechte_leser.py` (mit `smb_rechte.py` und
  `verzeichnis_ldap.py`). Diese drei Module nie aus dem Hauptprozess heraus Verbindungen aufbauen lassen.
  Eine Freigabe wird nur vollständig übernommen, sonst bleibt der alte Stand.
  Nach Änderungen an `acl.py`, `rechte.py` oder am Abgleich den Gesamttest gegen Samba laufen lassen
  (`docs/rechtepruefung.md`, Abschnitt Testumgebung). Zahlen daraus immer als „gegen Samba“
  kennzeichnen, nicht als Windows. Gegen echtes Windows ist nichts davon getestet.
- Firmenbetrieb (Phase 3): `anmeldung.Zugang` hält Sitzungen und Rollen, `web.py` prüft sie vor jeder
  `/api/`-Route. Neue Routen sind für Benutzer ohne Verwaltungsrechte gesperrt, bis sie in
  `web._FUER_BENUTZER` stehen, und müssen dann nach `zugang.filter` oder `zugang.darf_lesen` gehen.
  Kennwörter nie speichern oder protokollieren. Nach Änderungen daran `tests/test_firmenbetrieb.py`
  und den Test gegen Samba (`tests/test_rechtetest_samba.py`) laufen lassen.
- Docker-Paket (`paket/`): Das Abbild enthält nur `pyproject.toml` und `src/` (`.dockerignore`), nie
  Einstellungen, Schlüssel, Modell oder Index. Der Container läuft als Nummer 10001 mit nur lesbarem
  Dateisystem. Nach Änderungen an `paket/` das Abbild bauen und einmal starten.
- Eigener Testbestand (`./korpus`, `./fragen.csv`), `modelle/` und `index/` stehen in `.gitignore`.
