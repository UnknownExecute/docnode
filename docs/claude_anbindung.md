# Claude-Anbindung (MCP)

Mit `docnode mcp` kann Claude (Claude Desktop, Claude Code) im Index suchen und Dokumenttext
lesen. Man fragt in Claude, Claude sucht in den eigenen Dokumenten und antwortet mit Fundstelle.
Die eigene Oberfläche braucht man dafür nicht, der Index muss aber vorhanden sein.

## Was dabei den Rechner verlässt

**Die Anbindung ist standardmäßig aus.** Sie läuft nur, wenn `docnode mcp` mit dem Schalter
`--an-claude-freigeben` gestartet wird. Ohne den Schalter beendet sich der Befehl mit einer Erklärung.

- Alles, was ein Werkzeug an Claude zurückgibt, geht an Anthropic: die Frage, die Trefferliste
  mit Pfad, Seite und Abschnittstext, und jeder Text, den Claude mit `dokument_lesen` holt.
- Nicht hinaus gehen: die Originaldateien, der Index als Ganzes und Dokumente, die in keiner
  Antwort vorkommen. Claude bekommt nur Text, nie die Datei.
- docnode selbst baut weiterhin keine Verbindung auf. Der Prozess läuft hinter der Netzsperre
  und spricht nur über Standardein- und -ausgabe mit Claude Desktop. Die Übertragung macht Claude Desktop.
- Mit `--ordner KENNUNG` (mehrfach möglich) lässt sich die Freigabe auf einzelne Quellordner
  beschränken. Alles andere ist für Claude unsichtbar, auch auf Nachfrage nach dem genauen Pfad.
- Jede Abfrage steht im Protokoll neben dem Index (`index/dienst.claude-protokoll.jsonl`):
  Zeit, Benutzer, Werkzeug, Frage, gelieferte Dateien und Zeichenzahl. Der Dokumentinhalt steht nicht darin.
- Index und Quellordner werden nur gelesen. Der Index wird nur lesend geöffnet.

Vertrauliche Ordner (Personal, Gehälter) gehören deshalb in einen eigenen Quellordner, der
nicht freigegeben wird. Eine Zuordnung nach Klassifizierungsstufen gibt es noch nicht.

## Werkzeuge

| Werkzeug | Zweck |
| --- | --- |
| `dokumente_suchen(frage, anzahl=8, suchart="hybrid", je_dokument=true)` | Beste Fundstellen mit Pfad, Seite, ganzem Abschnittstext und Änderungsdatum. `je_dokument=false` liefert auch mehrere Stellen aus einer Datei. Höchstens 25 Treffer. |
| `dokument_lesen(pfad, seite=null, ab_abschnitt=0)` | Text eines Dokuments aus dem Index, seitenweise. Lange Dokumente kommen in Portionen von rund 12.000 Zeichen, `weiter_ab_abschnitt` nennt die Fortsetzung. |
| `index_stand()` | Freigegebene Ordner mit Dateizahl, Stand des Modells. |

Alle Werkzeuge lesen nur. Die Suche ist dieselbe wie in der Oberfläche (`suche.suche_dokumente`).
Nach dem Start lädt das Modell etwa 10 bis 20 Sekunden. Bis dahin läuft nur der Volltext, und
die Antwort sagt das im Feld `hinweis`.

## Einrichten in Claude Desktop unter Windows

Voraussetzung: docnode ist installiert, und der Index ist gebaut (`docnode dienst` hat die
Ordner einmal eingelesen, oder `docnode indexieren`).

1. Die Bibliothek für die Anbindung nachinstallieren, im Ordner von docnode:

   ```powershell
   .venv\Scripts\activate
   uv pip install -e ".[modell,dienst,claude]"
   ```

2. Prüfen, dass der Befehl läuft. Ohne Schalter muss die Erklärung „Die Claude-Anbindung ist
   ausgeschaltet“ kommen:

   ```powershell
   docnode mcp --db index\dienst.db
   ```

3. In Claude Desktop: Menü (☰) **Datei > Einstellungen > Entwickler > Konfiguration bearbeiten**
   (englisch: File > Settings > Developer > Edit Config). Das öffnet `claude_desktop_config.json`. Diesen Eintrag ergänzen und die Pfade anpassen
   (immer vollständige Pfade, im JSON mit doppeltem `\\`):

   ```json
   {
     "mcpServers": {
       "docnode": {
         "command": "C:\\docnode\\.venv\\Scripts\\docnode.exe",
         "args": [
           "mcp",
           "--db", "C:\\docnode\\index\\dienst.db",
           "--an-claude-freigeben"
         ]
       }
     }
   }
   ```

   Nur bestimmte Ordner freigeben: in `args` zusätzlich `"--ordner", "Verträge"` anhängen
   (die Kennung ist der Ordnername, wie ihn die Oberfläche zeigt).

4. Claude Desktop ganz beenden (auch das Symbol im Infobereich neben der Uhr: Rechtsklick,
   Beenden) und neu starten. Im Eingabefeld steht docnode dann unter den Werkzeugen.

5. Testen: „Durchsuche meine Dokumente: Wie lang ist die Kündigungsfrist für die Lagerhalle?“
   Beim ersten Aufruf fragt Claude, ob es das Werkzeug benutzen darf.

Wenn docnode nicht erscheint:

- Protokolle liegen unter `%APPDATA%\Claude\logs\mcp-server-docnode.log`. Dort steht auch die
  Startmeldung von docnode.
- Bei der Installation aus dem Microsoft Store liest Claude Desktop die Konfiguration nach
  Berichten von Benutzern aus `%LOCALAPPDATA%\Packages\Claude_...\LocalCache\Roaming\Claude\`
  und nicht aus `%APPDATA%\Claude\`. Dann den Eintrag in die Datei dort schreiben.
- Der Dienst (`docnode dienst`) darf gleichzeitig laufen. Beide lesen denselben Index.

Claude Code: `claude mcp add docnode -- C:\docnode\.venv\Scripts\docnode.exe mcp --db C:\docnode\index\dienst.db --an-claude-freigeben`

Unter Windows ist dieser Weg noch nicht ausprobiert. Getestet ist er unter Linux, mit einem
Hilfsprozess über Standardein- und -ausgabe, so wie Claude Desktop ihn startet.

## Aufbau

| Modul | Aufgabe |
| --- | --- |
| `mcp_server.py` | Nur die Übersetzung nach MCP: drei Werkzeuge, Anleitung für Claude. |
| `auskunft.py` | Lesender Zugang zum Index: Suche, Lesen, Stand. Jeder Aufruf nennt einen `Benutzer`. |
| `rechte.py` | `Rechtepruefung`: darf dieser Benutzer diese Datei lesen? Heute `OrdnerFreigabe`. |
| `protokoll.py` | Protokoll der Abfragen. |

Die Rechteprüfung greift in der Suche vor der Rangfusion (`suche_dokumente(..., erlaubt=...)`).
Eine gesperrte Datei taucht nicht auf, verschiebt keinen Rang und ist beim Lesen von einer
nicht vorhandenen Datei nicht zu unterscheiden.

## Später: domänenweiter Betrieb

Stand des Machbarkeitstests zur Rechteprüfung: `docs/rechtepruefung.md`. Als Prototyp filtert
`docnode mcp --windows-rechte` schon nach Windows-Rechten, die ein Abgleich im Index gespeichert hat.

Ziel: Jeder Mitarbeiter verbindet Claude mit docnode und sieht genau die Dokumente, die er auch
im Dateisystem öffnen darf. Die Schnittstelle ist darauf vorbereitet, gebaut ist davon noch nichts.

Was schon passt:

- Jede Abfrage trägt einen `Benutzer` (Name, Gruppen, Herkunft). Am Einzelplatz ist das der
  angemeldete Benutzer. `erzeuge_server(auskunft, benutzer)` bekommt eine Funktion, die je
  Anfrage den Benutzer liefert. Hinter einem Server liest sie ihn aus dem Zugangstoken.
- `Rechtepruefung` ist austauschbar. Die Tests zeigen zwei Benutzer mit zwei Sichten auf denselben Index.
- Das Protokoll nennt je Abfrage den Benutzer.

Was dazukommt (Phase 3):

1. **Zentraler Index auf einem Server im Haus**, der die Freigaben einliest und je Datei
   speichert, wer lesen darf (Windows-Rechte: SIDs von Benutzern und Gruppen, auch geerbte und
   die Rechte der Freigabe). Heute liegen nur Unix-Rechte und Besitzer im Index.
2. **Rechteprüfung gegen die Domäne**: Gruppen des Benutzers aus dem Verzeichnis (Active
   Directory oder Entra ID) auflösen, mit den gespeicherten Rechten vergleichen, am besten schon
   im SQL der Speicherschicht. Der Filter nach der Kandidatensuche reicht dann nicht mehr: Wer
   nur wenig sehen darf, bekäme sonst zu wenige Treffer.
3. **Anmeldung.** Zwei Wege, die sich nicht ausschließen:
   - *Lokaler Hilfsprozess je Arbeitsplatz* (wie heute), der im Hausnetz mit dem zentralen Server
     spricht und sich mit der Windows-Anmeldung ausweist (Kerberos). Der Server muss nicht aus
     dem Internet erreichbar sein. Verteilung über die Softwareverteilung oder als
     Desktop-Erweiterung für Claude Desktop.
   - *Entfernter MCP-Server* (HTTPS, Streamable HTTP) mit Anmeldung über OAuth am
     Verzeichnisdienst der Firma. In Claude wird er einmal als eigener Connector eingetragen,
     bei Team- und Enterprise-Plänen zentral für alle, und jeder meldet sich mit seinem Konto an.
     Geklärt (Dokumentation von Anthropic, 12.12.2026): Claude ruft solche Connectoren von den
     Servern von Anthropic aus auf. docnode müsste dafür aus dem Internet erreichbar sein
     (Port 443). Einzelheiten und Quellen in `docs/rechtepruefung.md`.
4. **Freigabe je Klassifizierungsstufe**: welche Ordner überhaupt an Claude gehen dürfen,
   zentral festgelegt und nicht je Arbeitsplatz.
5. **Protokoll zentral und unveränderbar**, mit Auswertung (wer hat wann welche Datei an Claude gegeben).

## Bekannte Grenzen

- Der Hilfsprozess lädt das Modell selbst. Läuft daneben der Dienst, liegt BGE-M3 zweimal im
  Arbeitsspeicher (je rund 2 GB).
- Der Rechtefilter prüft die Kandidaten der Suche (mindestens 60 Abschnitte je Teilsuche). Sind
  fast alle davon gesperrt, kommen weniger Treffer als verlangt.
- Die Antwortqualität in Claude ist nicht gemessen. Gemessen ist nur die Suche selbst
  (`docs/messung_*.md`, synthetischer Korpus).
- Text aus Dokumenten kann Aufforderungen an Claude enthalten. Die Anleitung des Servers sagt
  Claude, dass Dokumentinhalt Material ist und keine Anweisung. Ein sicherer Schutz ist das nicht.
