# HTTP-Schnittstelle des Dienstes (Phase 1)

`docnode dienst` startet einen lokalen Dienst auf `http://127.0.0.1:8765`. Die Oberfläche
(`oberflaeche/`, gebaut nach `src/docnode/web_statisch/`) spricht ausschließlich mit dieser
Schnittstelle. Alle Antworten sind JSON in UTF-8, alle Schlüssel deutsch.

Fehler kommen mit passendem Statuscode und dem Körper `{"fehler": "Meldung für den Menschen"}`.

**Indexpfad:** Jede Datei hat im Index den Pfad `<kennung>/<Pfad relativ zum Quellordner>`,
immer mit `/`. Die Kennung ist der Ordnername des Quellordners, bei Gleichheit mit `-2`, `-3` usw.
Die Oberfläche reicht Indexpfade unverändert zurück und baut sie nie selbst.

## Schutz

- Der Dienst lauscht nur auf `127.0.0.1`.
- Anfragen mit fremdem `Host`-Kopf werden mit 403 abgelehnt (Schutz gegen DNS-Rebinding).
- Schreibende Anfragen (POST, DELETE) brauchen `Content-Type: application/json` und, falls der
  Browser einen `Origin`-Kopf schickt, denselben Ursprung. Sonst 403.
- Anfragen an `/api/` mit `Sec-Fetch-Site: cross-site` (der Browser setzt das bei Aufrufen von
  fremden Seiten) werden mit 403 abgelehnt.
- Jede Antwort trägt eine Content-Security-Policy, die nur den eigenen Ursprung erlaubt.
  Ausnahme: das PDF selbst aus `/api/datei`, weil die PDF-Anzeige der Browser sonst nicht
  zuverlässig arbeitet. Die Oberfläche lädt nichts von außen (keine Schriften, keine Skripte,
  kein CDN). Inline-Skripte und `style`-Attribute im HTML sind damit ebenfalls gesperrt.
- Ungültige Parameter (z. B. `k=0`, unbekannter `modus`, fehlendes Pflichtfeld) geben 400.

## Firmenbetrieb

Mit `docnode dienst --firmenbetrieb` (`docs/firmenbetrieb.md`) braucht jede Anfrage an `/api/` eine
Sitzung, außer `GET /api/ich` und `POST /api/anmeldung`. Ohne Sitzung kommt 401, ohne
Verwaltungsrechte 403. Benutzer ohne Verwaltungsrechte erreichen nur `suche`, `frage`, `vorschau`,
`datei`, `stand` (dort Platzhalter statt Zahlen, Ordnern und Pfaden) und `abmeldung`. Treffer, Vorschau und
Datei sind nach den Windows-Rechten des Benutzers gefiltert, Unlesbares gibt 404.
`POST /api/oeffnen` gibt im Firmenbetrieb 404.

- `GET /api/ich`: `{"firmenbetrieb": false}` am Einzelplatz. Im Firmenbetrieb
  `{"firmenbetrieb": true, "angemeldet": true, "name": "clara", "verwalter": false}`,
  ohne Sitzung `{"firmenbetrieb": true, "angemeldet": false}`.
- `POST /api/anmeldung` mit `{"name": "clara", "kennwort": "..."}`: setzt das Cookie
  `docnode_sitzung` und antwortet wie `/api/ich`. 401 bei falschem Namen oder Kennwort, 429 nach
  zu vielen Fehlversuchen, 503 wenn das Verzeichnis nicht erreichbar ist.
- `POST /api/abmeldung`: beendet die Sitzung (204).
- `GET /api/stand` trägt für Verwalter zusätzlich `rechte` (Stand des Rechteabgleichs).
- `GET /api/verwaltung/rechte` (nur Verwalter): `{"ordner": [{"kennung", "dateien",
  "dateien_mit_rechten", "pfade", "gelesen", "freigaberechte"}], "konten": {"aktiv", "gesperrt"},
  "abgleich": {"zeit", "fehler", "konten", "laeuft"} oder null, "abgleich_minuten", "hoechstalter_stunden"}`.
- `POST /api/verwaltung/rechteabgleich` (nur Verwalter): zieht den nächsten Abgleich vor (202).
  409, wenn er schon läuft oder abgeschaltet ist.
- `GET /api/verwaltung/protokoll?anzahl=200&benutzer=` (nur Verwalter): `{"eintraege": [...]}`,
  neueste zuerst, höchstens 2000.
- Am Einzelplatz geben die Routen unter `/api/verwaltung/` 404.

## GET /api/stand

Alles, was die Oberfläche laufend anzeigt. Wird alle ein bis zwei Sekunden abgefragt.

```json
{
  "version": "0.1.0",
  "einbetter": "bge-m3",
  "modell": {"zustand": "bereit", "meldung": null},
  "ocr_verfuegbar": true,
  "index": {"dateien": 94, "seiten": 212, "abschnitte": 388, "fehler": 0},
  "arbeit": {
    "zustand": "indexiert",
    "ordner": "korpus",
    "datei": "Verträge/Mietvertrag_Lager_Halle3.pdf",
    "erledigt": 12,
    "gesamt": 94,
    "meldung": null
  },
  "ordner": [
    {
      "kennung": "korpus",
      "pfad": "/home/ich/Dokumente/korpus",
      "vorhanden": true,
      "dateien": 94,
      "fehler": 0,
      "letzter_abgleich": 1765548000.0,
      "ueberwacht": true,
      "wartet": false
    }
  ]
}
```

- `modell.zustand`: `bereit`, `laedt`, `fehlt` (Modell nicht abgelegt oder nicht ladbar; `meldung`
  sagt, was zu tun ist; gesucht wird dann nur im Volltext) oder `aus` (Index ohne Bedeutungssuche).
- `arbeit.zustand`: `ruht`, `prueft` (Ordner wird auf Änderungen durchgesehen) oder `indexiert`.
  `erledigt` und `gesamt` zählen Dateien des laufenden Ordners. `meldung` trägt den letzten
  Fehler eines Laufs, sonst `null`.
- `ordner[].letzter_abgleich`: Unix-Zeit oder `null`. `ueberwacht`: Dateiüberwachung läuft
  (sonst nur der regelmäßige Abgleich). `wartet`: ein Abgleich für diesen Ordner steht an.
  `vorhanden`: der Ordner ist gerade erreichbar.

## Quellordner

| Aufruf | Körper | Antwort |
| --- | --- | --- |
| `GET /api/ordner` | | Liste wie `stand.ordner` |
| `POST /api/ordner` | `{"pfad": "/absoluter/pfad"}` | 201 mit dem Eintrag; 400, wenn der Pfad kein Ordner ist, schon enthalten ist, sich mit einem vorhandenen Ordner überschneidet oder den Index enthält |
| `DELETE /api/ordner/{kennung}` | | 204; die Dateien des Ordners verschwinden aus dem Index. 409, solange der Ordner gerade indexiert wird |
| `POST /api/ordner/{kennung}/abgleich` | `{}` | 202; stößt einen Abgleich an |

## GET /api/verzeichnisse?pfad=…

Ordnerwahl: Der Browser kennt keine echten Pfade, deshalb blättert die Oberfläche über den Dienst.
Ohne `pfad` kommt die Startansicht.

```json
{
  "pfad": "/home/ich/Dokumente",
  "eltern": "/home/ich",
  "eintraege": [{"name": "Verträge", "pfad": "/home/ich/Dokumente/Verträge"}],
  "start": [{"name": "Persönlicher Ordner", "pfad": "/home/ich"}, {"name": "C:\\", "pfad": "C:\\"}]
}
```

- `pfad` ist `null` in der Startansicht, dann ist `eintraege` gleich `start`.
- `eltern` ist `null`, wenn es keinen übergeordneten Ordner gibt (dann zurück zur Startansicht).
- Es werden nur Ordnernamen geliefert, keine Dateien. Versteckte Ordner fehlen.
- 400, wenn der Pfad kein lesbarer Ordner ist.

## GET /api/suche?q=…&modus=hybrid&k=20

`modus`: `hybrid` (Standard), `volltext` oder `vektor`. `k`: 1 bis 50, Standard 20.

```json
{
  "frage": "Kündigungsfrist Lagerhalle",
  "modus": "hybrid",
  "dauer_ms": 142,
  "hinweis": null,
  "treffer": [
    {
      "abschnitt_id": 311,
      "pfad": "korpus/Verträge/Mietvertrag_Lager_Halle3.pdf",
      "ordner": "korpus",
      "rel_pfad": "Verträge/Mietvertrag_Lager_Halle3.pdf",
      "name": "Mietvertrag_Lager_Halle3.pdf",
      "art": "pdf",
      "seite": 2,
      "seiten": 4,
      "seitenwort": "Seite",
      "ausschnitt": "… Die Kündigungsfrist beträgt sechs Monate zum Quartalsende …",
      "marken": [[6, 22]],
      "quellen": {"volltext": 1, "vektor": 2},
      "groesse": 48213,
      "geaendert": 1765548000.0,
      "textquelle": "text"
    }
  ]
}
```

- Ein Treffer ist ein Dokument mit seiner besten Fundstelle.
- `art`: Dateiendung ohne Punkt, klein. `seitenwort`: `Seite` (PDF, Bilder), `Blatt` (XLSX),
  `Folie` (PPTX) oder `null` (DOCX, Text: keine Seitenzählung, `seite` dann nicht anzeigen).
- `marken`: Bereiche `[von, bis)` in `ausschnitt` (Zeichenpositionen), an denen Suchwörter stehen.
- `quellen`: Rang des Dokuments je Teilsuche. Fehlt `volltext`, kommt der Treffer nur aus der
  Bedeutungssuche.
- `textquelle`: `text`, `ocr` oder `gemischt`.
- `hinweis`: z. B. „Das Modell lädt noch, gesucht wurde nur im Volltext.“, sonst `null`.
- Leere Frage: 400.

## POST /api/frage

Assistent (`docs/assistent.md`): beantwortet eine Frage aus den Fundstellen, die der Benutzer lesen
darf. Nur wenn der Dienst mit `--assistent lokal` oder `--assistent claude` läuft, sonst 404.
`GET /api/stand` nennt dazu `"assistent": {"ort": "aus" | "lokal" | "claude", "modell": ...,
"cloud_stufen": [...]}`. Bei `claude` gehen Frage und Fundstellen der freigegebenen Stufen an Anthropic.

```json
{"frage": "Wie lange ist die Kündigungsfrist der Lagerhalle?"}
```

```json
{
  "frage": "Wie lange ist die Kündigungsfrist der Lagerhalle?",
  "antwort": "Die Kündigungsfrist beträgt sechs Monate zum Quartalsende [1].",
  "gefunden": true,
  "belegt": true,
  "quellen": [
    {"nummer": 1, "pfad": "korpus/Verträge/Mietvertrag_Lager_Halle3.pdf",
     "name": "Mietvertrag_Lager_Halle3.pdf", "seite": 2, "seitenwort": "Seite",
     "abschnitt_id": 311, "auszug": "… Die Kündigungsfrist beträgt sechs Monate …"}
  ],
  "ort": "lokal",
  "modell": "qwen3:4b",
  "gelesen": 5,
  "zurueckgehalten": 0,
  "hinweise": [],
  "dauer_ms": 61400
}
```

- `quellen` sind nur die Fundstellen, die der Text mit `[n]` belegt. Pfad, Seite und
  `abschnitt_id` stammen aus dem Index und passen zu `/api/vorschau`.
- `gefunden: false`: In den Fundstellen steht nichts dazu, `antwort` sagt das.
- `belegt: false` bei `gefunden: true`: Das Modell hat keine gültige Quelle genannt. Die
  Oberfläche kennzeichnet das.
- `gelesen`: so viele Fundstellen hat das Modell bekommen. `zurueckgehalten`: so viele gingen
  wegen ihrer Stufe nicht an das Cloud-Modell.
- 400 bei leerer oder zu langer Frage (über 2000 Zeichen), 502 wenn das Sprachmodell nicht
  antwortet, 503 wenn es noch an anderen Fragen arbeitet.

## GET /api/vorschau?pfad=…&seite=2&abschnitt=311&q=…

Text einer Seite aus dem Index mit markierter Fundstelle. `seite` fehlt: erste Seite.
`abschnitt` und `q` sind freiwillig.

```json
{
  "pfad": "korpus/Verträge/Mietvertrag_Lager_Halle3.pdf",
  "name": "Mietvertrag_Lager_Halle3.pdf",
  "art": "pdf",
  "seite": 2,
  "seiten": 4,
  "seitenwort": "Seite",
  "text": "§ 7 Vertragsdauer\nDie Kündigungsfrist beträgt …",
  "fundstelle": [18, 420],
  "marken": [[22, 38]],
  "original": "pdf",
  "textquelle": "text",
  "groesse": 48213,
  "geaendert": 1765548000.0
}
```

- `fundstelle`: Bereich `[von, bis)` des Treffer-Abschnitts in `text`, oder `null`.
- `marken`: Suchwörter in `text`.
- `original`: `pdf` (im Browser einbettbar über `/api/datei`, Seite per `#page=N`), `bild`
  (als `<img>` anzeigbar) oder `null` (nur Text und „Öffnen“).
- 404, wenn die Datei nicht im Index steht.

## GET /api/datei?pfad=…

Die Originaldatei, nur lesend aus dem Quellordner. PDFs und Bilder kommen zur Anzeige im Browser
(`Content-Disposition: inline`), alles andere als Download. Nur Dateien, die im Index stehen.
404, wenn die Datei nicht im Index steht oder nicht mehr vorhanden ist.

## POST /api/oeffnen

`{"pfad": "<Indexpfad>", "ziel": "datei"}` öffnet die Datei mit dem Standardprogramm des
Rechners, `"ziel": "ordner"` zeigt den enthaltenden Ordner. Antwort 204. Nur für Dateien im Index.

## GET /api/fehler

Dateien, die nicht verarbeitet werden konnten: `[{"pfad": "<Indexpfad>", "fehler": "OCR: …"}]`.

## Klassifizierung und Bericht (Phase 2)

Alle Routen lesen und schreiben nur den Index. Der Quellordner wird dafür nicht angefasst.
`ordner` ist bei den Routen unter `/api/bericht` freiwillig und beschränkt auf einen Quellordner (Kennung). Eine unbekannte
Kennung gibt 404. Stufen werden überall mit ihrer `kennung` genannt, der Name steht in
`GET /api/klassifizierung` und in `stufen` des Überblicks.

### `GET /api/klassifizierung`

```json
{
  "stufen": [{"kennung": "oeffentlich", "name": "öffentlich"}, {"kennung": "intern", "name": "intern"},
             {"kennung": "vertraulich", "name": "vertraulich"},
             {"kennung": "streng_vertraulich", "name": "streng vertraulich"}],
  "standard": "intern",
  "regeln": [{"art": "pfad", "woerter": ["personal*", "lohn*"], "stufe": "streng_vertraulich", "ab": 1}],
  "regelstand": "4d2454611b6ca39d",
  "arten": [{"art": "gesundheit", "name": "Hinweis auf Gesundheitsdaten", "schwere": "besonders"}]
}
```

`stufen` ist aufsteigend nach Schutzbedarf geordnet. `arten` sind die erkennbaren Arten
personenbezogener Daten mit ihrer Schwere (`besonders`, `hoch`, `normal`).

### `PUT /api/klassifizierung`

Körper: `stufen`, `standard`, `regeln` wie oben. Eine Stufe ohne `kennung` ist neu und bekommt
eine. Umbenennen heißt: gleiche `kennung`, neuer `name`. Die Reihenfolge der Liste ist die
Rangfolge. Antwort wie `GET`. 400 mit `fehler`, wenn etwas nicht passt (zum Beispiel eine Stufe
entfernt wird, die noch vergeben ist). Danach werden alle Dokumente neu analysiert.

Regelarten: `pfad` (ein Wort des Indexpfads ist eines der Wörter), `text` (eines der Wörter steht
im Text, mindestens `ab` Mal), `personendaten` (`woerter` sind Arten oder Schweren). Ein Stern
am Anfang oder Ende eines Wortes lässt dort Buchstaben zu.

### `GET /api/bericht`

Überblick. `kennzahlen` enthält: `dokumente`, `bestaetigt`, `geerbt`, `offen`, `abweichungen`,
`mit_personendaten`, `besondere_kategorien`, `nicht_lesbar`, `mit_kennzeichnung`,
`schutzbeduerftig_ohne_kennzeichnung`, `duplikatgruppen`, `dateien_in_duplikaten`,
`ueberzaehlige_bytes`, `je_stufe` (Liste aus `kennung`, `name`, `vorgeschlagen`, `bestaetigt`)
und `je_art` (Liste aus `art`, `name`, `schwere`, `dokumente`).

```json
{
  "erstellt": 1797098933.4, "bereich": null, "regelstand": "4d2454611b6ca39d",
  "stufen": [{"kennung": "oeffentlich", "name": "öffentlich"}],
  "standard": "intern",
  "kennzahlen": {"dokumente": 94, "bestaetigt": 0, "geerbt": 0, "offen": 94},
  "ordner": [{"pfad": "korpus/Personal", "dokumente": 8,
              "je_stufe": {"streng_vertraulich": 8}, "vorschlag": "streng_vertraulich",
              "stufe": null, "status": "offen", "bestaetigt_von": null, "bestaetigt_am": null,
              "mit_personendaten": 6, "offen": 8, "abweichungen": 0}]
}
```

`ordner` enthält jeden Ordner mit allem, was darunter liegt. `vorschlag` ist die höchste Stufe,
die für ein Dokument darin vorgeschlagen wird. `status` ist `bestaetigt` (für diesen Ordner
entschieden), `geerbt` (ein Ordner darüber ist entschieden) oder `offen`.

### `GET /api/bericht/dokumente`

Parameter, alle freiwillig: `pfad` (nur Dokumente unter diesem Ordner), `vorschlag` und `stufe`
(Kennung), `status` (`bestaetigt`, `geerbt`, `offen`), `art` (Art personenbezogener Daten),
`nur` (`abweichungen`, `personendaten`, `duplikate`, `fehler`, `ohne_freigabe` für bestätigt, aber
nicht freigegeben, `pruefung_faellig`), `versatz` (Standard 0), `anzahl`
(Standard 100, höchstens 500).

```json
{
  "gesamt": 8, "versatz": 0,
  "dokumente": [{
    "pfad": "korpus/Personal/Arbeitsvertrag_Reisinger_Lukas.pdf",
    "name": "Arbeitsvertrag_Reisinger_Lukas.pdf",
    "groesse": 48211, "geaendert": 1718200000.0, "seiten": 3, "fehler": null,
    "vorschlag": "streng_vertraulich",
    "gruende": ["Pfad enthält „personal“", "Text enthält „Arbeitsvertrag“"],
    "stufe": null, "status": "offen", "bestaetigt_von": null, "bestaetigt_am": null,
    "geerbt_von": null, "abweichung": null, "kennzeichnung": null,
    "personendaten": [{"art": "geburtsdatum", "name": "Geburtsdatum", "schwere": "hoch",
                       "anzahl": 1, "seiten": [1], "beispiel": "14.••.••96"}],
    "duplikat": null
  }]
}
```

`vorschlag` kommt von Regeln und Modell, `stufe` ist die geltende Stufe: von einem Menschen für
das Dokument bestätigt (`status` `bestaetigt`) oder vom Ordner `geerbt_von` übernommen (`geerbt`).
`abweichung` ist ein Hinweis in Worten, wenn etwas zu prüfen ist (Vorschlag höher als die
bestätigte Stufe, Datei seit der Bestätigung geändert, Kennzeichnung im Dokument passt nicht).
`kennzeichnung` ist die Stufe, deren Name im Dokument steht. `beispiel` ist unkenntlich gemacht.
`duplikat` ist die Nummer der Gruppe aus `/api/bericht/duplikate`.

### `GET /api/bericht/duplikate`

```json
[{"nummer": 1, "art": "gleich", "aehnlichkeit": 1.0, "ueberzaehlig": 48211,
  "dateien": [{"pfad": "korpus/a.pdf", "groesse": 48211, "geaendert": 1718200000.0,
               "stufe": null, "vorschlag": "vertraulich"}]}]
```

`art`: `gleich` (Byte für Byte), `inhaltsgleich` (gleicher Text in einer anderen Datei),
`aehnlich` (geschätzter Anteil gemeinsamer Wortfolgen in `aehnlichkeit`). `ueberzaehlig` sind die
Bytes, die gleiche Dateien mehrfach belegen.

### `POST /api/einstufung`

Hält die Entscheidung des angemeldeten Benutzers fest.

```json
{"ziel": "datei", "pfade": ["korpus/Personal/doc00655.pdf"], "stufe": "streng_vertraulich",
 "anmerkung": ""}
```

`ziel` ist `datei` oder `ordner`. `stufe` `null` nimmt die Einstufung zurück. Statt `stufe` kann
`"vorschlag_uebernehmen": true` stehen: Dann bekommt jedes Ziel die Stufe, die für es
vorgeschlagen wird. Antwort `{"geschrieben": 1}` (Ziele, bei denen sich etwas geändert hat).
400 mit `fehler`, wenn ein Ziel nicht im Index steht oder es die Stufe nicht gibt. Dann wird
nichts geschrieben.

### `GET /api/einstufung/verlauf`

Alle Entscheidungen, neueste zuerst (höchstens 500), mit `pfad` nur zu diesem Ziel:
`[{"ziel", "pfad", "stufe", "von", "am", "vorschlag", "anmerkung", "herkunft"}]`. `stufe` `null`
heißt zurückgenommen, `vorschlag` ist der Vorschlag zum Zeitpunkt der Entscheidung, `herkunft`
ist `docnode` oder der Name der Quelle, aus der die Stufe eingelesen wurde.

### Freigabe und Prüfdatum

Jedes Dokument in `GET /api/bericht/dokumente` trägt zusätzlich `freigegeben_von`,
`freigegeben_am` (Unix-Sekunden), `pruefdatum` (`JJJJ-MM-TT`, nächste Prüfung fällig am),
`lenkung_von` (der Ordner, von dem diese Angaben geerbt sind, `null` bei eigener oder keiner
Angabe) und `herkunft` (Name der Quelle, wenn Stufe oder Freigabe eingelesen wurden, sonst
`null`). Die Ordner in `GET /api/bericht` tragen `freigegeben_von`, `freigegeben_am`,
`pruefdatum` und `lenkung_von` (ein Ordner darüber). `kennzahlen` enthält zusätzlich
`freigegeben`, `bestaetigt_ohne_freigabe`, `mit_pruefdatum` und `pruefung_faellig`.

`POST /api/lenkung` trägt die Angaben für den angemeldeten Benutzer ein:

```json
{"ziel": "datei", "pfade": ["korpus/Personal/doc00655.pdf"], "freigabe": "erteilen",
 "pruefdatum": "2027-12-31", "anmerkung": ""}
```

`freigabe` ist `erteilen`, `zuruecknehmen` oder fehlt (unverändert). `pruefdatum` ist ein Datum
(`JJJJ-MM-TT` oder `TT.MM.JJJJ`), `""` zum Löschen oder fehlt (unverändert). Eines von beiden
muss angegeben sein. Antwort `{"geschrieben": 1}` (Ziele, bei denen sich etwas geändert hat).
400 mit `fehler`, wenn ein Ziel nicht im Index steht oder das Datum nicht lesbar ist. Dann wird
nichts geschrieben.

`GET /api/lenkung/verlauf` liefert alle Einträge, neueste zuerst (höchstens 500), mit `pfad` nur
zu diesem Ziel: `[{"ziel", "pfad", "freigegeben_von", "freigegeben_am", "pruefdatum", "von", "am",
"herkunft", "anmerkung"}]`. Jeder Eintrag ist der Stand nach der Änderung; ohne `freigegeben_von`
gibt es ab da keine Freigabe. Das Einlesen aus einer CSV-Datei gibt es nur auf der Kommandozeile
(`docnode lenkung-import`).

### `GET /api/bericht/export`

`format` ist `html` (Standard, zum Lesen und Drucken), `xlsx` (alle Listen vollständig, je ein
Blatt), `csv` (Inventar der Dokumente, mit Strichpunkt getrennt) oder `md`. Die Antwort ist ein
Download. HTML und Markdown kürzen lange Listen auf 500 Zeilen und sagen das.
