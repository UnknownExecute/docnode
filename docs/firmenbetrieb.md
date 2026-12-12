# Firmenbetrieb: docnode als Dienst für mehrere Benutzer (Phase 3)

`docnode dienst --firmenbetrieb docnode.toml` startet denselben Dienst wie am Einzelplatz, aber mit
Anmeldung. Jeder Benutzer meldet sich mit seinem Windows-Konto an und findet nur, was er nach den
Windows-Rechten im Index lesen darf. Die Rechte holt der Dienst selbst in einem festen Takt.

**Stand der Prüfung:** Alles hier ist gegen eine Samba-Testdomäne getestet (Anmeldung über HTTP als
fünf Konten, Suche, Vorschau, Datei). Gegen echtes Windows und Active Directory ist nichts getestet.

## Starten

```bash
uv pip install -e ".[dienst,domaene]"
export DOCNODE_DIENSTKONTO_KENNWORT=...     # oder kennwort_datei in den Einstellungen
docnode dienst --db index/dienst.db --ordner /mnt/daten --firmenbetrieb docnode.toml
```

Die Einstellungen sind dieselbe Datei wie für `docnode rechte-abgleich` (`docs/rechtepruefung.md`,
Abschnitt „Rechteabgleich einrichten“), ergänzt um den Abschnitt `[server]`. Der Abschnitt
`[verzeichnis]` ist hier Pflicht, weil die Anmeldung darüber läuft.

```toml
[server]
adresse = "0.0.0.0"              # Standard 127.0.0.1: nur der eigene Rechner
port = 8443
tls_zertifikat = "docnode.pem"   # Pfade relativ zu dieser Datei
tls_schluessel = "docnode.key"
# ohne_tls = true                # nur wenn ein Proxy davor verschlüsselt
rechner_namen = ["docnode.firma.local"]   # Namen, unter denen die Benutzer den Dienst aufrufen
verwalter = ["dominik"]          # Konten, die docnode verwalten dürfen
# verwalter_gruppen = ["S-1-5-21-...-512"]   # oder Gruppen als SID
abgleich_minuten = 15            # Takt des Rechteabgleichs, 0 schaltet ihn ab
hoechstalter_stunden = 24        # ältere Rechte zählen nicht mehr: dann gibt es keine Treffer
sitzung_stunden = 10
```

Ohne `verwalter` oder `verwalter_gruppen` startet der Dienst nicht. Lauscht er nicht nur auf dem
eigenen Rechner, verlangt er ein Zertifikat oder ausdrücklich `ohne_tls = true`, weil sonst
Kennwörter unverschlüsselt durchs Netz gingen.

Als Container: `docs/docker.md`.

## Anmeldung

- Der Benutzer gibt Kontoname und Kennwort ein. Geprüft wird durch eine Anmeldung am Verzeichnis
  über LDAPS. Das macht der Hilfsprozess `rechte_leser.py` (Auftrag `anmeldung`), der Dienst selbst
  bleibt hinter der Netzsperre. Das Kennwort geht über die Umgebung an den Hilfsprozess und wird
  nirgends gespeichert oder protokolliert.
- Bei Erfolg liest der Hilfsprozess SID und Gruppen des Kontos (tokenGroups) und der Dienst merkt
  sie im Index. Gesperrte Konten werden abgelehnt.
- Die Sitzung ist ein zufälliger Wert im Cookie `docnode_sitzung` (HttpOnly, SameSite=Strict, mit
  TLS auch Secure). Sitzungen liegen nur im Arbeitsspeicher: Nach einem Neustart melden sich alle neu an.
- Bei jeder Anfrage wird das Konto neu aus dem Index gelesen. Hat der Rechteabgleich es inzwischen
  als gesperrt eingetragen, endet die Sitzung.
- Nach 5 Fehlversuchen für einen Namen gibt es 5 Minuten Pause. Die Meldung verrät nicht, ob es
  das Konto gibt.
- Einmalanmeldung (Kerberos, OIDC) gibt es noch nicht.

## Wer darf was

| | Benutzer | Verwalter |
| --- | --- | --- |
| Suche, Vorschau, Datei ansehen | nur nach den eigenen Windows-Rechten (strenge Prüfung) | ebenso nur nach den eigenen Windows-Rechten |
| Assistent (`/api/frage`, nur wenn eingeschaltet) | Antwort nur aus Fundstellen, die er nach den eigenen Windows-Rechten lesen darf | ebenso |
| Stand | Platzhalter ohne Zahlen, Ordner und Pfade | vollständig, mit Stand des Rechteabgleichs |
| Ordner, Fehlerliste, Bericht, Einstufung, Lenkung, Klassifizierung | nein (403) | ja |
| Datei auf dem Server öffnen (`/api/oeffnen`) | abgeschaltet (404) | abgeschaltet (404) |

Achtung: Der Bericht zeigt Verwaltern Pfade, Einstufungen und Befunde aller Dateien, auch solcher,
die sie nach Windows-Rechten nicht öffnen dürfen. Den Inhalt sehen sie darüber nicht. Verwalter
sollten deshalb Personen sein, die das wissen dürfen.

Eine Datei, die ein Benutzer nicht lesen darf, verhält sich wie eine, die es nicht gibt (404).

## Rechteabgleich im Dienst

Der Dienst startet den Abgleich beim Start und dann alle `abgleich_minuten`. Es ist derselbe Abgleich
wie `docnode rechte-abgleich`, mit demselben Hilfsprozess. Schlägt er fehl, bleibt der alte Stand,
und nach `hoechstalter_stunden` gibt es für die betroffene Freigabe keine Treffer mehr. Verwalter
sehen Zeitpunkt und Fehler des letzten Laufs in `/api/stand` unter `rechte`.

## Protokoll

Neben dem Index liegt `<index>.protokoll.jsonl`, eine Zeile je Vorgang: Anmeldung (auch abgelehnte),
Abmeldung, Suche (Frage und Trefferpfade), Vorschau, Datei. Kennwörter und Inhalte stehen nicht darin.
Verwalter sehen die jüngsten Einträge in der Oberfläche unter „Verwaltung“.

Das Protokoll zeigt, wer wonach gesucht hat. Vor dem Einsatz mit den Zuständigen klären
(Datenschutz, gegebenenfalls Betriebsrat), wer es einsehen darf und wie lange es aufbewahrt wird.
docnode löscht alte Einträge nicht von selbst.

## Verwaltung in der Oberfläche

Verwalter haben im Firmenbetrieb den Bereich „Verwaltung“:

- **Windows-Rechte:** je Quellordner, wie viele Dateien im Index stehen, für wie viele Rechte
  gespeichert sind und von wann sie stammen, mit einem Hinweis in Worten, wenn deshalb niemand
  etwas findet (keine Rechte gelesen, Freigaberechte fehlen, Rechte zu alt). Dazu Fehler des
  letzten Abgleichs, Zahl der Konten und ein Knopf, der den Abgleich sofort startet.
- **Protokoll:** die jüngsten 200 Einträge, nach Benutzer filterbar.

## Grenzen

- Nur gegen Samba getestet. Offene Punkte für echtes Windows stehen in `docs/rechtepruefung.md`.
- Die Rechte gelten mit dem Alter des letzten Abgleichs, nicht sekundengenau.
- Der Inhalt kommt weiter aus dem Ordner, den der Dienst einliest. Die Freigabe muss dafür auf dem
  Rechner eingehängt sein, auf dem docnode läuft.
- Die Claude-Anbindung (`docnode mcp`) ist weiter ein eigener Prozess je Benutzer und kein Teil des Dienstes.
