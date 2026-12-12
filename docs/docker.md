# docnode als Container (Firmenbetrieb)

Das Paket unter `paket/` startet `docnode dienst --firmenbetrieb` in einem Container.
Was der Firmenbetrieb tut, steht in `docs/firmenbetrieb.md`.

**Stand der Prüfung:** Das Abbild wurde ohne Modell gebaut (`MIT_MODELL=0`) und als Container
gegen die Samba-Testdomäne geprüft: Start mit TLS, Zustandsprüfung, Anmeldung, Treffer nach
Rechten, Neustart mit erhaltenem Index. Der Bau mit BGE-M3 und PyTorch, `docker compose` selbst
und der Betrieb auf Windows-Servern oder einem NAS sind nicht getestet.

## Was wohin gehört

| Im Container | Inhalt | Art |
| --- | --- | --- |
| `/daten` | die eingehängte Freigabe mit den Dokumenten | nur lesend |
| `/einstellungen` | `docnode.toml`, Zertifikat, Schlüssel, Kennwortdatei | nur lesend |
| `/index` | Index und Protokoll | Volume, bleibt erhalten |
| `/modelle` | BGE-M3 | Volume, bleibt erhalten |

Der Dienst läuft als Benutzer `docnode` (Nummer 10001) ohne Sonderrechte, das Dateisystem des
Containers ist nur lesbar. Schlüssel und Kennwort stehen nie im Abbild.

## Einrichten

1. **Freigabe einhängen**, nur lesend und lesbar für die Benutzernummer 10001, zum Beispiel:

   ```bash
   mount -t cifs //fs1.firma.local/Daten /mnt/daten -o ro,uid=10001,gid=10001,credentials=/root/.docnode-smb
   ```

   Kann der Dienst den Ordner nicht lesen, bleibt der Index leer. Die Verwaltung zeigt dann
   „Keine Dateien im Index“.
2. **Einstellungen anlegen:** `paket/docnode.beispiel.toml` nach `paket/einstellungen/docnode.toml`
   kopieren und anpassen. Daneben `docnode.pem`, `docnode.key` und `kennwort.txt` (Kennwort des
   Dienstkontos) ablegen, lesbar für Nummer 10001. Der Ordner steht in `.gitignore`.
   Im Container muss `adresse = "0.0.0.0"` stehen. Die Kennung der Freigabe ist der Ordnername
   im Container, also `daten`.
3. **Bauen:** `cd paket && docker compose build`
4. **Modell einmalig laden** (der einzige Schritt, der ins Internet geht):

   ```bash
   docker compose run --rm docnode modell-laden --ziel /modelle/bge-m3
   ```

5. **Starten:** `docker compose up -d`, dann `https://docnode.firma.local:8443` öffnen.

Mehrere Freigaben: jede unter eigenem Namen einhängen (`/mnt/leitung:/leitung:ro`) und den Befehl
in `docker-compose.yml` überschreiben, mit je einem `--ordner` und je einem `[[freigabe]]`.

## Netz

Der Container braucht nur den Dateiserver (445) und das Verzeichnis (636) und nimmt Anfragen auf
8443 an. docnode sperrt sich selbst darauf (`netzsperre`). Wer das zusätzlich von außen
erzwingen will, sperrt dem Container in der Firewall alles andere.

## Aktualisieren und sichern

- Neue Version: Repository aktualisieren, `docker compose build`, `docker compose up -d`. Index und Modell bleiben.
- Sichern: das Volume `docnode-index` (Index, Einstufungen, Lenkung, Protokoll) und `paket/einstellungen/`.
  Der Index enthält Texte aus den Dokumenten und ist so vertraulich wie die Dokumente selbst.
- Zustand: `docker compose ps` zeigt `healthy`, solange der Dienst antwortet (`docnode.lebenszeichen`).
