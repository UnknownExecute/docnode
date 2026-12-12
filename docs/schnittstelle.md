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
