# Messung Rechtetest (Samba-Testumgebung)

Erzeugt von `werkzeuge/rechtetest/rechtetest.py` (Abgleich über `docnode.rechteabgleich`) gegen die Umgebung aus `werkzeuge/rechtetest/umgebung_aufbauen.sh`: Samba 4.19.5-Ubuntu als Domänencontroller FIRMA.TEST, alles auf 127.0.0.1 in einem Container. **Kein Windows-Server und kein echtes Active Directory.** Samba baut die Windows-Regeln nach.

## Konten

| Konto | Gruppen laut Einrichtung | SIDs aus dem Verzeichnis (tokenGroups und allgemeine) |
| --- | --- | --- |
| anna | Buchhaltung | 6 |
| bernd | Buchhaltung, Praktikanten | 7 |
| clara | Leitung (in Personal) | 7 |
| dora | nur Domänen-Benutzer | 5 |
| emil | gesperrt | 5, Konto gesperrt |

## Vorhersage gegen den Server

18 Dateien, 5 Konten, 90 Entscheidungen. „Server“ heißt: als das Konto über SMB anmelden und die Datei zum Lesen öffnen. „Vorhersage“ ist `AclPruefung` aus den gespeicherten Rechten, ohne Verbindung zum Server.

- Abweichungen zwischen Server und Vorhersage (Windows-Regel, `streng=False`): **0**
- Fälle, in denen die strenge Prüfung (Standard) mehr zeigt als der Server erlaubt: **0**
- Fälle, die nur die strenge Prüfung sperrt (Datei lesbar, Ordner darüber nicht): **3** `daten/Personal/Umzug.txt` für anna; `daten/Personal/Umzug.txt` für bernd; `daten/Personal/Umzug.txt` für dora

Je Zelle: Server / Vorhersage wie Windows / strenge Vorhersage.

| Datei | anna | bernd | clara | dora | emil |
| --- | --- | --- | --- | --- | --- |
| `daten/Allgemein/Hausordnung.txt` | ja / ja / ja | ja / ja / ja | ja / ja / ja | ja / ja / ja | – / – / – |
| `daten/Allgemein/Speiseplan.txt` | ja / ja / ja | ja / ja / ja | ja / ja / ja | ja / ja / ja | – / – / – |
| `daten/Buchhaltung/Jahresabschluss.txt` | ja / ja / ja | ja / ja / ja | – / – / – | – / – / – | – / – / – |
| `daten/Buchhaltung/Pruefung/Betriebspruefung.txt` | ja / ja / ja | – / – / – | – / – / – | – / – / – | – / – / – |
| `daten/Einzelfaelle/angemeldete.txt` | ja / ja / ja | ja / ja / ja | ja / ja / ja | ja / ja / ja | – / – / – |
| `daten/Einzelfaelle/besitzer_bernd.txt` | – / – / – | – / – / – | – / – / – | – / – / – | – / – / – |
| `daten/Einzelfaelle/erst_erlaubt_dann_verweigert.txt` | ja / ja / ja | – / – / – | – / – / – | – / – / – | – / – / – |
| `daten/Einzelfaelle/generisch_lesen.txt` | – / – / – | – / – / – | – / – / – | – / – / – | – / – / – |
| `daten/Einzelfaelle/gesperrter_emil.txt` | – / – / – | – / – / – | – / – / – | – / – / – | – / – / – |
| `daten/Einzelfaelle/jeder.txt` | ja / ja / ja | ja / ja / ja | ja / ja / ja | ja / ja / ja | – / – / – |
| `daten/Einzelfaelle/leere_dacl.txt` | – / – / – | – / – / – | – / – / – | – / – / – | – / – / – |
| `daten/Einzelfaelle/nur_attribute.txt` | – / – / – | – / – / – | – / – / – | – / – / – | – / – / – |
| `daten/Einzelfaelle/nur_clara.txt` | – / – / – | – / – / – | ja / ja / ja | – / – / – | – / – / – |
| `daten/Einzelfaelle/nur_schreiben_verweigert.txt` | ja / ja / ja | ja / ja / ja | ja / ja / ja | ja / ja / ja | – / – / – |
| `daten/Einzelfaelle/ohne_dacl.txt` | ja / ja / ja | ja / ja / ja | ja / ja / ja | ja / ja / ja | – / – / – |
| `daten/Personal/Gehaltsliste.txt` | – / – / – | – / – / – | ja / ja / ja | – / – / – | – / – / – |
| `daten/Personal/Umzug.txt` | ja / ja / – | ja / ja / – | ja / ja / ja | ja / ja / – | – / – / – |
| `leitung/Strategie.txt` | – / – / – | – / – / – | ja / ja / ja | – / – / – | – / – / – |

## Dieselbe Suche als verschiedene Konten

Über `Auskunft.suche` (dieselbe Stelle, die die Claude-Anbindung benutzt), Volltext, strenge Prüfung.

| Frage | anna | bernd | clara | dora | emil |
| --- | --- | --- | --- | --- | --- |
| Gehaltsliste Bruttogehälter | – | – | Gehaltsliste.txt | – | – |
| Jahresabschluss Betriebsprüfung Finanzamt | Betriebspruefung.txt<br>Jahresabschluss.txt | Jahresabschluss.txt | – | – | – |
| Strategie Zukauf | – | – | Strategie.txt | – | – |
| Kupferrohr Lieferung | angemeldete.txt<br>jeder.txt<br>ohne_dacl.txt<br>nur_schreiben_verweigert.txt<br>erst_erlaubt_dann_verweigert.txt | angemeldete.txt<br>jeder.txt<br>ohne_dacl.txt<br>nur_schreiben_verweigert.txt | angemeldete.txt<br>jeder.txt<br>nur_clara.txt<br>ohne_dacl.txt<br>nur_schreiben_verweigert.txt | angemeldete.txt<br>jeder.txt<br>ohne_dacl.txt<br>nur_schreiben_verweigert.txt | – |
| Hausordnung Kaffeemaschine | Hausordnung.txt | Hausordnung.txt | Hausordnung.txt | Hausordnung.txt | – |

Treffer, die der Server dem Konto nicht geöffnet hätte: **0**.

`dokument_lesen` als dora auf `daten/Personal/Gehaltsliste.txt`: abgelehnt mit derselben Meldung wie bei einer Datei, die es nicht gibt.

## Veraltete Rechte zwischen zwei Abgleichen

**Gruppe geändert:** anna aus der Gruppe Buchhaltung genommen, Datei `daten/Buchhaltung/Jahresabschluss.txt`.

- Server bei neuer Anmeldung: –
- Index vor dem Abgleich der Konten: ja (veraltet)
- Index nach dem Abgleich der Konten (207 ms für 5 Konten): –

**ACL geändert:** clara das Leserecht an `daten/Einzelfaelle/nur_clara.txt` entzogen.

- Server: –
- Index vor dem Abgleich der Rechte: ja (veraltet)
- Nachprüfung dieses einen Treffers direkt am Server (2.2 ms): –
- Index nach dem Abgleich der Rechte (0.04 s für 23 Pfade, 1 geändert): –
- Rechte von 8 Treffern am Server nachlesen: 7.1 ms im Mittel

## Wie schnell sich Rechte lesen lassen

Freigabe `masse`: 5051 Pfade (Dateien und Ordner) in 4.9 s gelesen, das sind **1026 Pfade je Sekunde** über eine Verbindung (Loopback, ohne Netzlaufzeit). Der ganze Abgleich mit Start des Hilfsprozesses und Schreiben in den Index: 5.3 s. Verschiedene Sicherheitsbeschreibungen darunter: 3. Nicht lesbar: 0.

| Freigabe | Pfade | verschiedene Beschreibungen | Sekunden | Freigaberechte gelesen über |
| --- | --- | --- | --- | --- |
| daten | 23 | 20 | 0.03 | sharesec auf dem Server |
| leitung | 2 | 2 | 0.00 | sharesec auf dem Server |

Konten mit Gruppen aus LDAP lesen: 199 ms für 5 Konten (mit Start des Hilfsprozesses und Verbindungsaufbau).
