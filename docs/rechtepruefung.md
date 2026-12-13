# Rechteprüfung für Windows-Freigaben (Machbarkeitstest für Phase 3)

Frage: Kann docnode als Linux-Dienst Treffer nach den vorhandenen Windows-Dateirechten filtern,
wenn die Dateien auf SMB-Freigaben liegen und die Gruppen aus Active Directory oder Entra ID kommen?

## Ergebnis in Kürze

**Ja, der Weg trägt, und er braucht keinen Windows-Server für docnode.**

1. Ein Abgleich liest je Datei und Ordner die Windows-Zugriffsliste über SMB, die Rechte der
   Freigabe und je Konto die Gruppen aus dem Verzeichnis. Alles landet im Index.
2. Bei jeder Abfrage rechnet `rechte.AclPruefung` aus diesen Daten, ob der Benutzer die Datei
   lesen darf. Dafür ist keine Verbindung zum Dateiserver nötig. Die Prüfung hängt an derselben
   Stelle wie bisher (`Auskunft` mit `Benutzer` und `Rechtepruefung`), die Aufrufer ändern sich nicht.
3. Gegen eine Samba-Domäne stimmt die Vorhersage in **90 von 90** Fällen mit dem überein, was der
   Server tut, wenn sich das Konto anmeldet und die Datei öffnet (5 Konten, 18 Dateien, darunter
   Verweigerungseinträge, Vererbung, verschachtelte Gruppen, Freigaberechte, gesperrtes Konto).
   Zahlen in `docs/messung_rechtetest.md`.
4. Im Zweifel zeigt die Prüfung nichts: fehlende, kaputte oder zu alte Rechte, unbekannte oder
   gesperrte Konten und unbekannte Eintragsarten führen zu „kein Treffer“.

Offen sind Punkte, die sich nur an einer echten Windows-Domäne klären lassen (Abschnitt
„Tests bei dir“). Die beiden Grundsatzfragen sind entschieden (Abschnitt „Entscheidungen“).

## Was getestet ist und was nur aus Dokumentation stammt

| Punkt | Stand |
| --- | --- |
| Zugriffslisten über SMB von Linux aus lesen (reines Python, ohne eingehängte Freigabe) | **getestet** gegen Samba 4.19 |
| Binärformat zerlegen, Zugriffsprüfung nachrechnen | **getestet**, 90 von 90 gegen den Server, dazu 16 Einzeltests |
| Vererbte Einträge stehen fertig an der Datei | **getestet** gegen Samba (Dateien über SMB angelegt), für Windows aus Dokumentation |
| Verweigerungseinträge, Reihenfolge der Einträge, leere und fehlende Zugriffsliste, Besitzer | **getestet** gegen Samba |
| Verschachtelte Gruppen über `tokenGroups` (LDAP) | **getestet** gegen Samba als Domänencontroller |
| Gesperrtes Konto bekommt nichts | **getestet** |
| Freigaberechte begrenzen Dateirechte | **getestet**: Samba setzt sie durch, die Vorhersage stimmt |
| Freigaberechte aus der Ferne lesen (`NetrShareGetInfo`, Stufe 502) | Aufruf **gebaut, aber nicht bestätigt**: Samba als Domänencontroller liefert dort nichts. Im Test lokal mit `sharesec` gelesen |
| Verschobene Datei behält weite Rechte im verschlossenen Ordner | **getestet** gegen Samba, für Windows widersprüchlich dokumentiert |
| Veraltete Rechte, Dauer des Abgleichs, Nachprüfung am Server | **gemessen** (Loopback, ohne Netzlaufzeit) |
| Anbindung an `Auskunft` und `docnode mcp` | **getestet** (zwei Konten sehen verschiedene Treffer) |
| Echter Windows-Dateiserver, echtes Active Directory | **nicht getestet**, keine Domäne verfügbar |
| Eingehängte Freigabe (`mount -t cifs` mit `cifsacl`, Attribut `system.cifs_ntsd`) | **nicht testbar** im Container (Kernel ohne cifs), nur Dokumentation |
| Dienstkonto nur mit Sicherungsrecht (Backup Operators) | in Samba **nicht gelungen**, für Windows nur Dokumentation |
| Lokale Gruppen des Dateiservers, SID-History, mehrere Domänen | **nicht getestet** |
| Entra ID, Azure Files, SharePoint | nur Dokumentation |
| Anmeldung des Benutzers (Kerberos, OIDC) | nur Dokumentation, nicht gebaut |
| Claude-Connectoren und Erreichbarkeit | aus der aktuellen Dokumentation von Anthropic, am 12.12.2026 abgerufen |

Zu den Quellen: Die Seiten von Anthropic wurden im Volltext gelesen. Die Seiten von Microsoft
waren aus der Arbeitsumgebung nicht abrufbar, die Aussagen dazu stammen aus Suchtreffern und
sind nicht am Volltext gegengeprüft.

## Der Weg

```
Dateiserver (SMB) ──┐
                    ├─ Abgleich (eigener Vorgang, darf ins Firmennetz) ──► Index
Verzeichnis (LDAP) ─┘                                                      │
                                                                           ▼
Benutzer ──► Anmeldung ──► Auskunft ──► AclPruefung (nur Index, kein Netz) ──► Treffer
```

### Einlesen

- Je Datei **und je Ordner** die Sicherheitsbeschreibung (Besitzer und Zugriffsliste) über SMB
  lesen: Öffnen nur mit dem Recht „Rechte lesen“, Abfrage, Schließen, als eine verbundene Anfrage.
  Gespeichert wird das unveränderte Binärformat von Windows (`speicher.setze_pfadrechte`).
- Gleiche Beschreibungen stehen nur einmal im Index. Bei 5.051 Pfaden mit geerbten Rechten waren
  es 3 verschiedene.
- Je Freigabe die Rechte der Freigabe (`speicher.setze_freigaberechte`).
- Vererbung muss docnode nicht nachrechnen: Windows schreibt geerbte Einträge beim Setzen an jedes
  Kind. An der Datei steht die fertige Liste, geerbte Einträge sind nur markiert.
- Das Dienstkonto braucht Leserecht auf alles, was es einlesen soll. Wer den Inhalt lesen darf,
  darf auch die Rechte lesen. Ein Konto mit weniger Rechten sieht die Datei nicht und indexiert sie nicht.

### Gruppen auflösen

- Je Konto eine LDAP-Abfrage nach `tokenGroups`. Das Attribut liefert die SIDs aller
  Sicherheitsgruppen, auch der verschachtelten und der Primärgruppe (getestet: clara ist in
  Leitung, Leitung ist in Personal, beide SIDs kommen zurück).
- Dazu kommen SIDs, die jedes angemeldete Konto trägt, aber nicht im Verzeichnis stehen:
  Jeder (S-1-1-0), Authentifizierte Benutzer (S-1-5-11), Netzwerk (S-1-5-2).
- **Lücke:** Lokale Gruppen des Dateiservers kennt das Verzeichnis nicht. Auf einem Windows-Server,
  der Mitglied der Domäne ist, enthält die lokale Gruppe „Benutzer“ (S-1-5-32-545) üblicherweise
  alle Domänen-Benutzer, und genau diese Gruppe steht oft in den Standardrechten eines Laufwerks.
  Der Prototyp kann solche SIDs fest zuordnen (`zusatz_sids`). Sauber wäre, die lokalen Gruppen des
  Dateiservers mit abzugleichen. Ohne das zeigt docnode zu wenig, nie zu viel.
- Gesperrte und unbekannte Konten bekommen keine SID und sehen nichts.

### Prüfen bei jeder Abfrage

`acl.darf` rechnet die Zugriffsprüfung von Windows nach: Einträge in gespeicherter Reihenfolge,
ein Verweigern beendet mit Nein, sobald es das verlangte Recht trifft, Erlauben sammelt Rechte,
am Ende offene Rechte heißen Nein. Verlangt wird „Daten lesen“.

`AclPruefung.darf_lesen` verlangt:

1. Die Freigabe erlaubt dem Benutzer das Lesen.
2. Die Zugriffsliste der Datei erlaubt es.
3. In der Einstellung `streng` (Standard): Jeder Ordner zwischen Freigabe und Datei erlaubt das Auflisten.

Die Suche filtert vor der Rangfolge (das konnte `suche` schon), `dokument_lesen` prüft noch einmal.
Eine gesperrte Datei sieht von außen aus wie eine, die es nicht gibt.

**Bekannte Grenze:** Gefiltert werden die Kandidaten der Suche (mindestens 60 Abschnitte je Teilsuche).
Wer nur wenig lesen darf, bekommt deshalb unter Umständen weniger Treffer als vorhanden, nie fremde.
Für Phase 3 gehört der Filter in die Abfrage der Speicherschicht, etwa über eine Tabelle „Konto darf
Beschreibung lesen“, die je Konto nur so viele Zeilen hat, wie es verschiedene Zugriffslisten gibt.

## Die Einzelfragen

**Verweigerungseinträge.** Werden beachtet, auch über Gruppen (bernd ist in Buchhaltung und in
Praktikanten, Praktikanten ist das Lesen im Ordner Prüfung verweigert: kein Treffer). Verweigert
ein Eintrag nur das Schreiben, bleibt Lesen erlaubt. Steht ein Erlauben vor dem Verweigern, gewinnt
das Erlauben, wie bei Windows. Alles gegen Samba bestätigt.

**Vererbung.** Kein eigener Code nötig, siehe oben. Einträge, die nur für Kinder gelten, werden am
Ordner selbst übersprungen.

**Freigabe- gegen Dateirechte.** Es gilt das engere von beiden. Im Test lässt die Freigabe `leitung`
nur die Gruppe Leitung hinein, obwohl die Dateirechte alle Domänen-Benutzer erlauben: nur clara
bekommt den Treffer. Fehlen die Freigaberechte im Index, gibt es keine Treffer (abschaltbar mit
`freigabe_pflicht=False`, wenn eine Firma Freigaben grundsätzlich für alle öffnet).

**Verschobene Dateien (wichtigster Fund).** Eine Datei, die in einem offenen Ordner angelegt und dann
in einen verschlossenen Ordner verschoben wird, behält ihre weiten Rechte. Im Test konnte dora
`Personal\Umzug.txt` über den vollen Pfad öffnen, obwohl sie den Ordner Personal nicht auflisten
darf. Im Explorer fällt das nicht auf, weil sie nie in den Ordner kommt. Eine Suche würde die Datei
aber anzeigen. Deshalb prüft docnode standardmäßig streng und verlangt auch lesbare Ordner. Das
zeigt in solchen Fällen weniger als Windows erlauben würde. Ein Klassifizierungsbericht könnte
genau diese Dateien als Befund auflisten.

**Besitzer.** Der Besitzer darf die Rechte ansehen und ändern, aber nicht automatisch lesen. Bestätigt.

**Generische Rechte.** Ein wirksamer Eintrag mit dem unübersetzten Recht „generisch lesen“ erlaubt
bei Samba nichts. docnode hält es ebenso (erlaubt nichts, verweigert aber weit). Windows übersetzt
solche Rechte beim Setzen, der Fall sollte dort gar nicht vorkommen.

**Bedingte Einträge (Dynamic Access Control).** Nicht ausgewertet. Bedingtes Erlauben zählt nicht,
bedingtes Verweigern zählt immer.

## Veraltete Rechte zwischen zwei Abgleichen

Gemessen in der Testumgebung (Loopback, also ohne Netzlaufzeit):

| Vorgang | Zeit |
| --- | --- |
| Rechte von 5.051 Pfaden lesen, eine Verbindung | rund 5 s, rund 1.000 Pfade je Sekunde |
| Gruppen von 5 Konten aus LDAP lesen, mit Verbindungsaufbau | rund 100 ms |
| Rechte von 8 Treffern direkt am Server nachlesen | 7 bis 8 ms |

Beide Arten von Veraltung sind im Test nachgestellt: Nach dem Entfernen aus einer Gruppe und nach
dem Entzug eines Rechts zeigt der Index den alten Stand, bis der Abgleich läuft. Vorschlag für Phase 3:

1. **Gruppen bei der Anmeldung und danach alle paar Minuten neu lesen.** Eine Abfrage je Konto, billig.
2. **Rechte regelmäßig abgleichen**, getrennt vom Inhalt. Rechte lesen ist viel billiger als Text und
   OCR. Bei einer Million Dateien wären das mit einer Verbindung grob 17 Minuten, mit mehreren
   Verbindungen weniger. Im echten Netz ist mit geringerem Durchsatz zu rechnen, das muss am Pilot
   gemessen werden.
3. **Treffer vor der Ausgabe am Server nachprüfen** (einstellbar). Die Rechte der höchstens 25 Treffer
   frisch zu lesen kostet Millisekunden und schließt das Fenster für geänderte Zugriffslisten fast ganz.
   Dafür braucht die Abfrage eine Verbindung zum Dateiserver. Ist er nicht erreichbar, gibt es keinen Treffer.
4. **Höchstalter** (`hoechstalter`): Sind die gespeicherten Rechte älter als die Grenze, gibt es keine
   Treffer. Fällt der Abgleich aus, wird die Suche leer statt falsch.

Später möglich: Der Dateiserver meldet Änderungen an Rechten über SMB (`CHANGE_NOTIFY` mit dem Filter
für Sicherheit, laut Dokumentation). Das Änderungsjournal von NTFS verzeichnet Rechteänderungen
ebenfalls, ist aber nur auf dem Windows-Server selbst lesbar und bräuchte dort einen Agenten.
Das Änderungsdatum der Datei hilft nicht: Es ändert sich bei einer Rechteänderung nicht.

## Was unter Linux geht und was Windows braucht

**Geht unter Linux, auch im Docker-Container ohne Sonderrechte (getestet):** Rechte lesen über SMB,
Gruppen lesen über LDAPS, Prüfung. Die Bibliothek spricht SMB 2 und 3 selbst.

**Für den Inhalt gibt es zwei Wege:**

- Die Freigabe auf dem Docker-Host einhängen und in den Container reichen. docnode liest dann wie
  heute aus einem Ordner. Rechte ließen sich laut Dokumentation auch über das Attribut
  `system.cifs_ntsd` der eingehängten Freigabe lesen. Nicht getestet.
- Auch den Inhalt über die SMB-Bibliothek lesen. Dann braucht der Container kein eingehängtes
  Laufwerk. Das wäre ein Umbau von `einlesen.py`, nicht Teil dieses Tests.

**Braucht Zutun auf der Windows-Seite, aber keinen Windows-Server für docnode:**

- Ein Dienstkonto mit Leserecht auf die Freigaben und Leserecht im Verzeichnis.
- Freigaberechte aus der Ferne lesen verlangt laut Dokumentation Verwaltungsrechte auf dem Dateiserver.
  Ausweg: Freigaberechte einmalig von Hand eintragen, sie ändern sich selten.
- Anmeldung der Benutzer über Kerberos braucht ein Dienstkonto mit Dienstnamen (SPN) und eine
  Schlüsseldatei. Über Entra ID oder AD FS geht es mit OIDC ohne das.

**Nur mit einem Agenten auf dem Windows-Server:** das Änderungsjournal von NTFS und Phase 6 (lokale Ordner).

**Ein anderer Weg, bewusst nicht gewählt:** docnode könnte jede Datei im Namen des Benutzers am Server
öffnen (Kerberos-Delegierung). Das wäre immer aktuell, verlangt aber in der Domäne das Recht, jeden
Benutzer darzustellen. Das ist ein großes Zugeständnis und für eine Trefferliste zu langsam. Als
Nachprüfung der wenigen Treffer reicht das Nachlesen der Rechte.

## Entra ID (nur aus Dokumentation)

- **Hybrid** (lokales AD, nach Entra synchronisiert): Die Dateirechte bleiben SIDs aus dem lokalen AD.
  Synchronisierte Gruppen tragen in Entra die lokale SID (`onPremisesSecurityIdentifier`), die
  Mitgliedschaften liefert Microsoft Graph (`transitiveMemberOf`). Das Anmeldetoken enthält höchstens
  200 Gruppen, darüber muss Graph gefragt werden. Am einfachsten bleibt LDAP gegen das lokale AD,
  auch wenn die Anmeldung über Entra läuft.
- **Nur Entra, Dateien in SharePoint oder OneDrive:** eigenes Rechtemodell über Graph, keine
  Windows-Zugriffslisten. Das wäre ein zweiter Leser für Rechte, die Prüfung an `Auskunft` bliebe gleich.
- **Azure Files:** kennt Windows-Zugriffslisten für Hybrid-Konten, für reine Cloud-Konten laut
  Dokumentation nur als Vorschau mit Einschränkungen.

## Anmeldung: Wer ist der Benutzer?

Die Rechteprüfung ist nur so gut wie die Anmeldung. Im Prototyp nennt der Aufrufer das Konto
(`--als-benutzer`, nur zum Testen). Das ist keine Sicherheitsgrenze: Wer `docnode mcp` lokal startet,
kann auch die Indexdatei lesen. **Rechte lassen sich nur durchsetzen, wenn der Index auf einem Server
liegt, an den die Benutzer nicht herankommen, und der Server die Anmeldung prüft.** Das ist der
Servermodus aus Phase 3 und noch nicht gebaut.

## Claude domänenweit: Von wo werden entfernte Connectoren aufgerufen?

Aus der Dokumentation von Anthropic (abgerufen am 12.12.2026):

- **Eigene Connectoren in claude.ai, Claude Desktop und der Handy-App werden von Anthropics Servern
  aus aufgerufen**, nicht vom Gerät des Benutzers: „Claude connects to your remote MCP server from
  Anthropic's cloud infrastructure, rather than from your local device.“ Der Server muss aus dem
  Internet erreichbar sein, nur Port 443.
  [Quelle](https://support.claude.com/en/articles/11175166-getting-started-with-custom-connectors-using-remote-mcp)
- Anthropic veröffentlicht seine Adressbereiche, warnt aber davor, sie als einzigen Schutz zu nehmen,
  weil alle Kunden sie teilen. [Quelle](https://platform.claude.com/docs/en/api/ip-addresses)
- Dasselbe gilt für den MCP-Connector der API: „The server must be publicly exposed through HTTP“.
  [Quelle](https://platform.claude.com/docs/en/agents-and-tools/mcp-connector)
- **Anmeldung je Benutzer ist vorgesehen** (OAuth, auch gegen Entra ID). Der Server sieht dann, wer fragt.
  [Quelle](https://claude.com/docs/connectors/building/authentication)
- **Lokal laufen** Desktop-Erweiterungen und Claude Code. Erweiterungen kann eine Organisation ab dem
  Team-Tarif zentral verteilen. Sie gibt es nur in der Desktop-App, nicht im Browser und nicht am Handy.
  [Quelle](https://claude.com/docs/connectors/custom/desktop-extensions-admin)
- **MCP-Tunnel** verbinden Claude über eine nur ausgehende Verbindung mit Servern im privaten Netz.
  Sie sind eine Vorschau ohne Zusagen, Zugang auf Antrag.
  [Quelle](https://platform.claude.com/docs/en/agents-and-tools/mcp-tunnels/overview)

Daraus folgen drei Wege für „domänenweit verbinden“:

| Weg | docnode aus dem Internet erreichbar? | Geht in | Bewertung |
| --- | --- | --- | --- |
| Desktop-Erweiterung auf jedem Rechner, spricht im Firmennetz mit dem docnode-Server | nein | Claude Desktop | passt zum Versprechen „bleibt im Haus“, zentral verteilbar |
| Entfernter Connector mit OAuth | ja, Port 443 | Web, Desktop, Handy | docnode hängt am Internet, braucht Härtung und Anmeldung über Entra oder AD FS |
| MCP-Tunnel | nein, nur ausgehend | laut Dokumentation Enterprise, Vorschau | beobachten, noch nicht darauf bauen |

In allen drei Fällen gehen die Treffertexte an Anthropic, wie heute bei der lokalen Anbindung.

## Entscheidungen

Von Dominik am 12.12.2026 entschieden:

1. **Der Rechteabgleich darf mit Dateiserver und Verzeichnis im Firmennetz sprechen**, als
   getrennter Hilfsprozess wie bei der Cloud-OCR. Der Hauptprozess bleibt gesperrt. Gebaut als
   `docnode rechte-abgleich` (Abschnitt „Rechteabgleich einrichten“).
2. **Die strenge Prüfung bleibt Standard.** Verschobene Dateien in verschlossenen Ordnern erscheinen
   nicht in der Suche, auch wenn Windows den Zugriff über den vollen Pfad erlauben würde.

## Rechteabgleich einrichten

`docnode rechte-abgleich` liest die Rechte der eingetragenen Freigaben und die Konten der Domäne und
schreibt sie in den Index. Der Befehl selbst bleibt hinter der Netzsperre. Er startet den Hilfsprozess
`rechte_leser.py`, der als einziger Verbindungen aufbaut und sich vorher selbst sperrt: Erreichbar
bleiben nur die eingetragenen Server auf ihren Ports (SMB 445, LDAPS 636). Der Hilfsprozess liest nur.

```bash
uv pip install -e ".[dienst,domaene]"
export DOCNODE_DIENSTKONTO_KENNWORT=...        # oder kennwort_datei in den Einstellungen
docnode rechte-abgleich --db index/dienst.db --einstellungen rechte.toml
docnode rechte-abgleich --db index/dienst.db --einstellungen rechte.toml --alle-minuten 15
```

Einstellungen (`rechte.toml`, gehört nicht ins Repository):

```toml
konto = "docnode-leser"          # Dienstkonto mit Leserecht auf Freigaben und Verzeichnis
domaene = "firma.local"
# kennwort_datei = "kennwort.txt"  # statt der Umgebungsvariable, Pfad relativ zu dieser Datei

[verzeichnis]
server = "dc1.firma.local"       # LDAPS, Port 636
basis = "DC=firma,DC=local"
# ca_datei = "firmen-ca.pem"     # falls der Server ein Zertifikat der Firmen-CA hat
# konten = ["anna", "bernd"]     # leer oder weggelassen: alle Benutzerkonten
# zusatz_sids = ["S-1-5-32-545"] # SIDs, die jedes Konto zusätzlich trägt (lokale Gruppen des Dateiservers)

[[freigabe]]
kennung = "Daten"                # Kennung des Quellordners im Index
server = "fs1.firma.local"
freigabe = "Daten"
freigaberechte = "lesen"         # vom Server lesen (braucht dort Verwaltungsrechte) oder "jeder"
```

Regeln des Abgleichs:

- Das Kennwort steht nie in den Einstellungen und nie im Index. Es geht nur über die Umgebung an den Hilfsprozess.
- Eine Freigabe wird nur übernommen, wenn sie vollständig gelesen wurde, und dann in einem Zug.
  Bricht der Lauf ab, bleibt der alte Stand mit altem Zeitstempel. Der Befehl endet dann mit 1.
- Pfade, die es nicht mehr gibt, verlieren ihre Rechte. Konten, die das Verzeichnis nicht mehr
  kennt, gelten als gesperrt (nur wenn alle Konten gelesen wurden).
- Ohne Freigaberechte gibt es für die Freigabe keine Treffer. `freigaberechte = "jeder"` trägt von
  Hand ein, dass die Freigabe allen offensteht und nur die Dateirechte zählen.
- Die Kennung muss zum Quellordner im Index passen (`korpus/...` im Index heißt Kennung `korpus`).
  Der Inhalt kommt weiter aus dem Ordner, den der Dienst einliest (die eingehängte Freigabe).

Der Abgleich läuft auch als Teil des Dienstes, zusammen mit der Anmeldung der Benutzer
(`docnode dienst --firmenbetrieb`, siehe `docs/firmenbetrieb.md`). Noch nicht gebaut ist die
Nachprüfung der Treffer am Server. Die Anmeldung am Dateiserver läuft über NTLM oder
Kerberos, je nachdem, was die Umgebung hergibt. Gegen Samba ist NTLM getestet.

## Tests bei dir

Diese Punkte lassen sich nur an einem echten Windows-Dateiserver in einer Domäne klären. Dafür gibt es
`werkzeuge/rechtetest/zeige_rechte.py`. Es liest nur und legt nichts an.

```bash
uv pip install -e ".[dev,domaene]"
python werkzeuge/rechtetest/zeige_rechte.py --server DATEISERVER --freigabe FREIGABE \
    --dienstkonto KONTO --ldap DOMÄNENCONTROLLER --basis "DC=firma,DC=local" \
    --upn-endung firma.local --konto BENUTZER1 --konto BENUTZER2
```

1. **Stimmt die Rechnung?** Die Ausgabe für zwei Konten mit unterschiedlichen Rechten mit dem
   vergleichen, was die beiden im Explorer öffnen können. Dabei einen Ordner mit Verweigerungseintrag
   und einen mit unterbrochener Vererbung einschließen.
2. **Stimmen die Gruppen?** Die ausgegebenen SIDs mit `whoami /groups` des Benutzers vergleichen.
   Fehlen lokale Gruppen des Dateiservers (etwa S-1-5-32-545), mit `--zusatz-sid` ergänzen und notieren.
3. **Freigaberechte:** Meldet das Werkzeug „Freigaberechte nicht lesbar“, braucht das Dienstkonto
   dafür Verwaltungsrechte, oder die Freigaberechte werden von Hand eingetragen.
4. **Verschieben:** Eine Datei aus einem offenen Ordner in einen verschlossenen verschieben (gleiches
   Laufwerk) und das Werkzeug erneut laufen lassen. Erwartet: „wie Windows“ ja, „streng“ nein.
5. **Durchsatz:** Die Zeile „… Pfade in … s gelesen“ notieren, einmal über das Firmennetz.

## Testumgebung nachbauen

```bash
# In einem Wegwerf-Container als root (überschreibt die Samba-Einrichtung des Rechners):
apt-get install -y samba samba-ad-dc winbind smbclient ldap-utils attr
werkzeuge/rechtetest/umgebung_aufbauen.sh
uv pip install -e ".[dev,domaene]"
python werkzeuge/rechtetest/rechtetest.py --bericht docs/messung_rechtetest.md
pytest -q tests/test_rechtetest_samba.py     # derselbe Lauf als Test, überspringt sich ohne Umgebung
```

Das Skript setzt die Zugriffslisten mit `samba-tool ntacl set --service=FREIGABE`. Ohne die Angabe
der Freigabe schreibt `samba-tool` zusätzlich Unix-Rechte an die Ordner. Liegt die Umgebung auf
einem Dateisystem mit POSIX-ACLs, sperrt Linux dann den Weg durch den Ordner Personal, und der
Server verweigert `Personal\Umzug.txt`, obwohl die Windows-Zugriffsliste der Datei das Lesen erlaubt
(3 Abweichungen, alle in die sichere Richtung: der Server zeigt weniger als vorhergesagt).

Mit Claude ausprobieren (nach einem Rechteabgleich):

```bash
docnode mcp --db INDEX --an-claude-freigeben --windows-rechte --als-benutzer anna
```

## Dateien

| Datei | Inhalt |
| --- | --- |
| `src/docnode/acl.py` | Sicherheitsbeschreibung zerlegen, Zugriffsprüfung |
| `src/docnode/rechte.py` | `AclPruefung`, `AlleRegeln`, `verzeichnis_benutzer` |
| `src/docnode/speicher.py` | Tabellen für Rechte, Freigaberechte und Konten |
| `src/docnode/rechteabgleich.py` | Abgleich im Hauptprozess: Einstellungen, Start des Hilfsprozesses, Übernahme in den Index |
| `src/docnode/rechte_leser.py` | Hilfsprozess, der einzige Teil mit Verbindung ins Firmennetz |
| `src/docnode/smb_rechte.py` | Rechte über SMB lesen (nur im Hilfsprozess) |
| `src/docnode/verzeichnis_ldap.py` | Konten und Gruppen über LDAPS lesen (nur im Hilfsprozess) |
| `werkzeuge/rechtetest/umgebung_aufbauen.sh` | Samba-Domäne mit Konten, Gruppen, Freigaben und Zugriffslisten |
| `werkzeuge/rechtetest/rechtetest.py` | Gesamttest über den Abgleich von docnode, schreibt `docs/messung_rechtetest.md` |
| `werkzeuge/rechtetest/zeige_rechte.py` | Gegentest an einem echten Server |
