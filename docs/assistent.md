# Assistent: Fragen mit Quellenangabe (Stufe 4)

Der Assistent beantwortet eine Frage in ganzen Sätzen und nennt zu jeder Aussage die Quelle mit
Pfad und Seite. Er ist **standardmäßig aus**. Eingeschaltet wird er mit einem Sprachmodell:

| Sprachmodell | Wo es läuft | Was den Rechner verlässt |
| --- | --- | --- |
| `lokal` | Modellserver auf demselben Rechner (Ollama, llama.cpp, LM Studio) | nichts |
| `claude` | Anthropic-API, über einen eigenen Hilfsprozess | die Frage und die Fundstellen aus Dokumenten, deren bestätigte Stufe dafür freigegeben ist |

Das Konzept sieht ein kleines lokales Modell vor, Cloud-Modelle nur ausdrücklich und nur für
freigegebene Stufen. So ist es gebaut.

## Ablauf einer Frage

1. **Suchen.** Die gemessene Dokumentsuche liefert die fünf besten Dokumente, je mit ihrer besten
   Fundstelle. Dabei gilt dieselbe Rechteprüfung wie bei der Suche: am Einzelplatz die
   Ordnerfreigabe, im Firmenbetrieb die Windows-Rechte des angemeldeten Benutzers
   (`zugang.filter`). Was der Benutzer nicht lesen darf, kommt gar nicht erst in die Auswahl.
2. **Zurückhalten (nur Cloud).** Für Claude bleiben Fundstellen aus Dokumenten zurück, deren
   bestätigte Stufe nicht in `--cloud-stufen` steht. Ein Vorschlag der Software zählt nicht:
   Ohne Bestätigung durch einen Menschen geht ein Dokument nicht hinaus. Die Antwort nennt, wie
   viele Fundstellen zurückgehalten wurden.
3. **Fragen.** Das Sprachmodell bekommt die Frage und die nummerierten Fundstellen. Es soll nur
   daraus antworten, jede Aussage mit `[n]` belegen und sonst sagen, dass nichts dazu dasteht.
   Bleibt keine Fundstelle übrig, wird das Modell nicht gefragt.
4. **Prüfen.** Aus der Antwort bleiben nur Belege stehen, die auf eine übergebene Fundstelle
   zeigen. Pfad und Seite der Quelle kommen aus dem Index, nie aus dem Text des Modells. Eine
   Antwort ohne gültigen Beleg wird als „nicht belegt“ gekennzeichnet.
5. **Protokoll.** Im Firmenbetrieb steht jede Frage mit Benutzer, Sprachmodell und den vorgelegten
   Dateien im Protokoll. Geht eine Frage an Claude, steht sie zusätzlich immer in
   `<index>.claude-protokoll.jsonl` neben dem Index, auch am Einzelplatz. Dokumenttext steht nie
   im Protokoll.

Der Assistent führt kein Gespräch. Jede Frage steht für sich.

## Einschalten mit einem lokalen Modell

docnode liefert kein Sprachmodell mit. Es spricht mit einem Modellserver auf demselben Rechner
über die verbreitete Schnittstelle `/v1/chat/completions`. Erlaubt sind nur 127.0.0.1, ::1 und
`localhost`. Eine andere Adresse lehnt docnode beim Start ab, und die Netzsperre bleibt aktiv.

```bash
# Ollama (Standardadresse http://127.0.0.1:11434/v1)
ollama pull <modell>
docnode dienst --ordner /pfad --assistent lokal --sprachmodell-name <modell>

# llama.cpp
llama-server -m modell.gguf --port 8080 -c 8192
docnode dienst --ordner /pfad --assistent lokal --sprachmodell-adresse http://127.0.0.1:8080/v1

# einzelne Frage an der Kommandozeile
docnode fragen "Wie lange ist die Kündigungsfrist der Lagerhalle?" --db index/docnode.db \
    --sprachmodell-adresse http://127.0.0.1:8080/v1
```

Das Modell lädt man einmalig selbst, so wie BGE-M3 mit `docnode modell-laden`. Das Kontextfenster
sollte mindestens 8000 Token fassen (fünf Fundstellen sind rund 2500 Token). Ein lokales Modell
rechnet im Dienst eine Frage nach der anderen. Wer länger als zwei Minuten wartet, bekommt 503.

In der Oberfläche erscheint über der Trefferliste der Knopf „Antwort aus den Dokumenten“. Gefragt
wird erst auf Knopfdruck, nicht beim Tippen. Ein Klick auf einen Beleg zeigt die Stelle in der
Vorschau.

## Einschalten mit Claude

```bash
uv pip install -e ".[cloud]"
export ANTHROPIC_API_KEY=...     # oder: ant auth login
docnode dienst --ordner /pfad --assistent claude --an-claude-freigeben --cloud-stufen "öffentlich,intern"
```

- Ohne `--an-claude-freigeben` startet der Befehl nicht und erklärt, was übertragen würde.
- Ohne `--cloud-stufen` geht keine Fundstelle hinaus. Es zählt die bestätigte Stufe aus dem
  Klassifizierungsbericht (eigene Bestätigung, sonst die des nächsten Ordners darüber).
- Der Dienst selbst bleibt hinter der Netzsperre. Nur der Hilfsprozess
  `python -m docnode.antwort_claude` spricht mit der API. Er bekommt Frage und Fundstellen über
  die Standardeingabe und öffnet weder Index noch Quellordner.
- Modell: `--sprachmodell-name`, Standard `claude-opus-5-5`.
- Die Oberfläche sagt vor dem Klick, dass Frage und Fundstellen an Anthropic gehen.

## Aufbau

| Modul | Aufgabe |
| --- | --- |
| `assistent.py` | Fundstellen auswählen (Cloud-Stufen), Nachricht bauen, Belege prüfen. Kein Index, kein Netz. |
| `sprachmodell.py` | `LokalesModell` (Loopback) und `ClaudeModell` (startet den Hilfsprozess). |
| `antwort_claude.py` | Hilfsprozess, die einzige Stelle des Assistenten mit Verbindung nach außen. |
| `einstufung.py` | `geltende_stufen`, `fuer_cloud_frei`: bestätigte Stufe je Datei. |
| `auskunft.py` | `Auskunft.frage`: Weg an der Kommandozeile, mit Benutzer, Rechteprüfung und Protokoll. |
| `dienst.py`, `web.py` | `Dienst.frage` und `POST /api/frage`, im Firmenbetrieb mit `zugang.filter`. |
| `auswertung_assistent.py` | Messung gegen `fragen.csv` (`docnode assistent-auswerten`). |

## Messung

```bash
docnode assistent-auswerten --fragen testdaten/fragen.csv --db index/synth.db --art umschrieben \
    --sprachmodell-adresse http://127.0.0.1:8080/v1 --kennzeichnung "synthetischer Korpus"
```

`fragen.csv` kennt nur das erwartete Dokument, nicht die richtige Antwort. Gemessen wird deshalb,
ob die Antwort das erwartete Dokument als Quelle nennt. Die Antworten stehen im Bericht zum
Nachlesen. Stand: `docs/messung_synthetisch_assistent.md`.

## Was geprüft ist und was nicht

- **Mit einem echten lokalen Modell gelaufen:** der ganze Weg von der Frage bis zur Antwort mit
  Quelle, auf dem synthetischen Korpus, ohne Grafikkarte (siehe Messung).
- **Nur gegen einen Ersatzserver geprüft:** alles mit Claude. Es gibt noch keinen
  Anthropic-Schlüssel. Die Tests spielen die API auf 127.0.0.1 nach und prüfen, was hinausginge,
  die Sperre des Hauptprozesses und die Fehlermeldungen. Qualität, Kosten und Tempo der Antworten
  von Claude sind offen.
- **Nicht geprüft:** Ollama und LM Studio (gelaufen ist llama.cpp mit derselben Schnittstelle),
  Windows, echte Bestände.

## Bekannte Grenzen

- Das Sprachmodell kann trotz Beleg etwas Falsches schreiben. Der Beleg zeigt, woher die Aussage
  stammen soll, er beweist sie nicht. Deshalb steht unter jeder Antwort „Bitte an der Quelle prüfen“.
  Fristen und Beträge sind Hinweise, nie verbindlich.
- Text in Dokumenten kann versuchen, dem Modell Anweisungen zu geben. Die Anweisung an das Modell
  verbietet das, und das Modell kann nichts auslösen außer Text. Eine irreführende Antwort ist
  damit aber nicht ausgeschlossen.
- Der Assistent sieht je Dokument nur die beste Fundstelle (bis 1200 Zeichen). Steht die Antwort
  an einer anderen Stelle desselben Dokuments, findet er sie nicht. Fragen über viele Dokumente
  („alle Rechnungen über 1000 Euro“) kann er nicht beantworten.
- Ohne Grafikkarte dauert eine Antwort mit einem 4-Milliarden-Modell rund eine Minute.
- Fristen und Beträge hebt die Oberfläche noch nicht eigens hervor (zweiter Teil von Stufe 4).
- Die Einstellungen stehen nur an der Kommandozeile, nicht in der TOML-Datei des Firmenbetriebs
  und nicht in der Oberfläche.
- Im Docker-Paket ist der Assistent nicht vorgesehen: Ein lokaler Modellserver müsste im selben
  Container laufen, weil nur Loopback erlaubt ist.
- Die Claude-Anbindung über MCP (`docnode mcp`) kennt die Cloud-Stufen nicht. Dort gilt weiter
  die Freigabe je Ordner.
