"""Rechtetest von Anfang bis Ende gegen die Samba-Testumgebung.

Voraussetzung: `umgebung_aufbauen.sh` ist gelaufen. Dann:

    python werkzeuge/rechtetest/rechtetest.py --bericht docs/messung_rechtetest.md

Ablauf:
1. Die Freigaben `daten` und `leitung` in einen Index einlesen (vom Dateisystem des Servers,
   im Betrieb wäre das die eingehängte Freigabe).
2. Abgleich wie im Betrieb (`docnode.rechteabgleich` mit dem Hilfsprozess `rechte_leser`):
   Rechte aller Dateien und Ordner über SMB, Konten mit Gruppen über LDAP, alles in den Index.
3. Vorhersage der `AclPruefung` für jedes Konto und jede Datei mit dem vergleichen, was der
   Server wirklich tut, wenn sich das Konto anmeldet und die Datei zum Lesen öffnet.
4. Dieselbe Suche als verschiedene Konten über `Auskunft` stellen.
5. Veraltete Rechte: Gruppe und ACL ändern, vor und nach dem Abgleich prüfen.
6. Messen, wie schnell sich Rechte lesen lassen.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from smbprotocol.exceptions import SMBException  # noqa: E402

from docnode import quellen, rechteabgleich, smb_rechte  # noqa: E402
from docnode.auskunft import Auskunft, KeinZugriff  # noqa: E402
from docnode.pipeline import indexiere  # noqa: E402
from docnode.rechte import AclPruefung, verzeichnis_benutzer  # noqa: E402
from docnode.speicher import Bereich, Speicher  # noqa: E402
from docnode.typen import Abgleichsauftrag, Freigabequelle, Verzeichnisquelle  # noqa: E402

SERVER = "127.0.0.1"
KENNWORT = "Test!Pass123"
DIENSTKONTO = "dienst"
WURZEL = Path("/srv/rechtetest")
FREIGABEN = ("daten", "leitung")
KONTEN = ("anna", "bernd", "clara", "dora", "emil")
ROLLEN = {"anna": "Buchhaltung", "bernd": "Buchhaltung, Praktikanten",
          "clara": "Leitung (in Personal)", "dora": "nur Domänen-Benutzer", "emil": "gesperrt"}
SAMBA_TOOL = ["/usr/bin/python3.12", "/usr/bin/samba-tool"]


def samba_tool(*argumente: str) -> None:
    subprocess.run([*SAMBA_TOOL, *argumente], check=True, capture_output=True)


def freigaberechte_samba_lokal(freigabe: str) -> bytes:
    """Nur für die Testumgebung: liest die Rechte der Freigabe auf dem Samba-Rechner selbst
    (`sharesec`) und wandelt sie ins Binärformat. Samba als Domänencontroller gibt sie über
    srvsvc nicht heraus, der Abgleich meldet dort „Freigaberechte nicht lesbar“."""
    sddl = subprocess.run(["sharesec", freigabe, "--viewsddl"], check=True, capture_output=True,
                          text=True).stdout.strip()
    programm = ("import sys; from samba.dcerpc import security; from samba.ndr import ndr_pack; "
                "sys.stdout.buffer.write(ndr_pack(security.descriptor.from_sddl(sys.argv[1], "
                "security.dom_sid('S-1-5-21-0-0-0'))))")
    return subprocess.run(["/usr/bin/python3.12", "-c", programm, sddl], check=True,
                          capture_output=True).stdout


def auftrag(freigaben=FREIGABEN, konten: bool = True) -> Abgleichsauftrag:
    return Abgleichsauftrag(
        konto=DIENSTKONTO, domaene="firma.test",
        freigaben=tuple(Freigabequelle(f, SERVER, f) for f in freigaben),
        verzeichnis=Verzeichnisquelle(SERVER, "DC=firma,DC=test", zertifikat_pruefen=False,
                                      konten=KONTEN) if konten else None)


def gleiche_rechte_ab(speicher: Speicher, freigaben=FREIGABEN) -> dict:
    """Der Abgleich von docnode (Hilfsprozess `rechte_leser`), ohne Konten. Die Freigaberechte
    kommen in der Testumgebung von `sharesec`."""
    ergebnis = rechteabgleich.gleiche_ab(speicher, auftrag(freigaben, konten=False), KENNWORT)
    unerwartet = [f for f in ergebnis.fehler if "Freigaberechte nicht lesbar" not in f]
    assert not unerwartet, unerwartet
    for freigabe in freigaben:
        speicher.setze_freigaberechte(freigabe, freigaberechte_samba_lokal(freigabe), time.time())
        ergebnis.freigaben[freigabe]["freigaberechte_ueber"] = "sharesec auf dem Server"
        ergebnis.freigaben[freigabe]["fehler"] = ergebnis.freigaben[freigabe]["nicht_lesbar"]
    return ergebnis.freigaben


def gleiche_konten_ab(speicher: Speicher) -> float:
    beginn = time.perf_counter()
    ergebnis = rechteabgleich.gleiche_ab(speicher, auftrag((), konten=True), KENNWORT)
    assert ergebnis.in_ordnung, ergebnis.fehler
    return time.perf_counter() - beginn


def server_sagt(konto: str, dateien: list[str]) -> dict[str, bool]:
    """Meldet sich als das Konto an und versucht, jede Datei zum Lesen zu öffnen."""
    ergebnis = dict.fromkeys(dateien, False)
    for freigabe in FREIGABEN:
        eigene = [d for d in dateien if d.startswith(freigabe + "/")]
        try:
            verbindung = smb_rechte.Freigabe(SERVER, freigabe, konto, KENNWORT)
        except SMBException:
            continue  # Anmeldung oder Freigabe verweigert
        with verbindung:
            for datei in eigene:
                ergebnis[datei] = verbindung.darf_oeffnen(datei.split("/", 1)[1])
    return ergebnis


def vorhersage(speicher: Speicher, konto: str, dateien: list[str], streng: bool) -> dict[str, bool]:
    pruefung = AclPruefung(speicher, streng=streng)
    benutzer = verzeichnis_benutzer(speicher, konto)
    return {d: pruefung.darf_lesen(benutzer, d) for d in dateien}


def ja(wert: bool) -> str:
    return "ja" if wert else "–"


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--bericht", default=None, help="Bericht als Markdown in diese Datei schreiben")
    args = p.parse_args()
    aus: list[str] = []
    sag = aus.append

    arbeit = Path(tempfile.mkdtemp(prefix="rechtetest_"))
    db = arbeit / "index.db"
    speicher = Speicher(db, einbetter_name="keiner", mehrere_threads=True)
    for freigabe in FREIGABEN:
        quellen.fuege_hinzu(speicher, WURZEL / freigabe, db)
        indexiere(WURZEL / freigabe, Bereich(speicher, freigabe), None, mit_ocr=False)
    dateien = sorted(speicher.alle_dateien())

    # --- 2. Abgleich --------------------------------------------------------
    zahlen = gleiche_rechte_ab(speicher)
    konten_sekunden = gleiche_konten_ab(speicher)

    # --- 3. Vorhersage gegen Server -----------------------------------------
    server = {k: server_sagt(k, dateien) for k in KONTEN}
    wie_windows = {k: vorhersage(speicher, k, dateien, streng=False) for k in KONTEN}
    streng = {k: vorhersage(speicher, k, dateien, streng=True) for k in KONTEN}
    abweichungen = [(k, d) for k in KONTEN for d in dateien if server[k][d] != wie_windows[k][d]]
    zu_viel = [(k, d) for k in KONTEN for d in dateien if streng[k][d] and not server[k][d]]
    nur_streng_zu = [(k, d) for k in KONTEN for d in dateien if wie_windows[k][d] and not streng[k][d]]

    sag("# Messung Rechtetest (Samba-Testumgebung)\n")
    sag("Erzeugt von `werkzeuge/rechtetest/rechtetest.py` (Abgleich über `docnode.rechteabgleich`) gegen die Umgebung aus "
        "`werkzeuge/rechtetest/umgebung_aufbauen.sh`: Samba " + subprocess.run(
            ["samba", "--version"], capture_output=True, text=True).stdout.strip().removeprefix("Version ")
        + " als Domänencontroller FIRMA.TEST, alles auf 127.0.0.1 in einem Container. "
        "**Kein Windows-Server und kein echtes Active Directory.** Samba baut die Windows-Regeln nach.\n")
    sag("## Konten\n")
    sag("| Konto | Gruppen laut Einrichtung | SIDs aus dem Verzeichnis (tokenGroups und allgemeine) |")
    sag("| --- | --- | --- |")
    for k in KONTEN:
        konto = speicher.verzeichniskonto(k)
        sag(f"| {k} | {ROLLEN[k]} | {len(konto.benutzer.gruppen)}"
            f"{'' if konto.aktiv else ', Konto gesperrt'} |")
    sag("")
    sag("## Vorhersage gegen den Server\n")
    sag(f"{len(dateien)} Dateien, {len(KONTEN)} Konten, {len(dateien) * len(KONTEN)} Entscheidungen. "
        "„Server“ heißt: als das Konto über SMB anmelden und die Datei zum Lesen öffnen. "
        "„Vorhersage“ ist `AclPruefung` aus den gespeicherten Rechten, ohne Verbindung zum Server.\n")
    sag(f"- Abweichungen zwischen Server und Vorhersage (Windows-Regel, `streng=False`): "
        f"**{len(abweichungen)}**")
    sag(f"- Fälle, in denen die strenge Prüfung (Standard) mehr zeigt als der Server erlaubt: "
        f"**{len(zu_viel)}**")
    sag(f"- Fälle, die nur die strenge Prüfung sperrt (Datei lesbar, Ordner darüber nicht): "
        f"**{len(nur_streng_zu)}**" + "".join(f" `{d}` für {k};" for k, d in nur_streng_zu).rstrip(";"))
    sag("")
    sag("Je Zelle: Server / Vorhersage wie Windows / strenge Vorhersage.\n")
    sag("| Datei | " + " | ".join(KONTEN) + " |")
    sag("| --- |" + " --- |" * len(KONTEN))
    for d in dateien:
        zellen = []
        for k in KONTEN:
            zelle = f"{ja(server[k][d])} / {ja(wie_windows[k][d])} / {ja(streng[k][d])}"
            zellen.append(f"**{zelle}**" if server[k][d] != wie_windows[k][d] else zelle)
        sag(f"| `{d}` | " + " | ".join(zellen) + " |")
    sag("")

    # --- 4. Suche über die Auskunft ----------------------------------------
    pruef_speicher = Speicher(db, nur_lesen=True, mehrere_threads=True)
    auskunft = Auskunft(db, rechte=AclPruefung(pruef_speicher))
    sag("## Dieselbe Suche als verschiedene Konten\n")
    sag("Über `Auskunft.suche` (dieselbe Stelle, die die Claude-Anbindung benutzt), Volltext, "
        "strenge Prüfung.\n")
    fragen = ["Gehaltsliste Bruttogehälter", "Jahresabschluss Betriebsprüfung Finanzamt",
              "Strategie Zukauf", "Kupferrohr Lieferung", "Hausordnung Kaffeemaschine"]
    sag("| Frage | " + " | ".join(KONTEN) + " |")
    sag("| --- |" + " --- |" * len(KONTEN))
    undicht = 0
    for frage in fragen:
        zellen = []
        for k in KONTEN:
            benutzer = verzeichnis_benutzer(pruef_speicher, k)
            treffer = auskunft.suche(benutzer, frage, anzahl=25, suchart="volltext")["treffer"]
            undicht += sum(not server[k][t["pfad"]] for t in treffer)
            zellen.append("<br>".join(t["name"] for t in treffer) or "–")
        sag(f"| {frage} | " + " | ".join(zellen) + " |")
    sag("")
    sag(f"Treffer, die der Server dem Konto nicht geöffnet hätte: **{undicht}**.\n")
    try:
        auskunft.lies(verzeichnis_benutzer(pruef_speicher, "dora"), "daten/Personal/Gehaltsliste.txt")
        sag("`dokument_lesen` auf eine gesperrte Datei: **geliefert (Fehler!)**\n")
    except KeinZugriff:
        sag("`dokument_lesen` als dora auf `daten/Personal/Gehaltsliste.txt`: abgelehnt mit derselben "
            "Meldung wie bei einer Datei, die es nicht gibt.\n")

    # --- 5. Veraltete Rechte ------------------------------------------------
    sag("## Veraltete Rechte zwischen zwei Abgleichen\n")
    datei = "daten/Buchhaltung/Jahresabschluss.txt"
    samba_tool("group", "removemembers", "Buchhaltung", "anna")
    try:
        s1 = server_sagt("anna", [datei])[datei]
        v1 = vorhersage(speicher, "anna", [datei], True)[datei]
        beginn = time.perf_counter()
        gleiche_konten_ab(speicher)
        dauer = time.perf_counter() - beginn
        v2 = vorhersage(speicher, "anna", [datei], True)[datei]
    finally:
        samba_tool("group", "addmembers", "Buchhaltung", "anna")
    sag("**Gruppe geändert:** anna aus der Gruppe Buchhaltung genommen, Datei "
        f"`{datei}`.\n")
    sag(f"- Server bei neuer Anmeldung: {ja(s1)}")
    sag(f"- Index vor dem Abgleich der Konten: {ja(v1)} (veraltet)")
    sag(f"- Index nach dem Abgleich der Konten ({dauer * 1000:.0f} ms für {len(KONTEN)} Konten): {ja(v2)}\n")

    datei = "daten/Einzelfaelle/nur_clara.txt"
    ziel = str(WURZEL / "daten/Einzelfaelle/nur_clara.txt")
    alt = subprocess.run([*SAMBA_TOOL, "ntacl", "get", "--as-sddl", "--service=daten", ziel], check=True,
                         capture_output=True, text=True).stdout.strip()
    sid_clara = speicher.verzeichniskonto("clara").benutzer.sid
    samba_tool("ntacl", "set", "--service=daten", "O:BAG:DUD:PAI(A;;FA;;;BA)", ziel)  # clara verliert das Recht
    try:
        s1 = server_sagt("clara", [datei])[datei]
        v1 = vorhersage(speicher, "clara", [datei], True)[datei]
        with smb_rechte.Freigabe(SERVER, "daten", DIENSTKONTO, KENNWORT) as verbindung:
            # Nachprüfung eines einzelnen Treffers direkt am Server
            from docnode import acl
            beginn = time.perf_counter()
            frisch = acl.lies(verbindung.beschreibung("Einzelfaelle/nur_clara.txt", False))
            einzeln = time.perf_counter() - beginn
            v_live = acl.darf(frisch, verzeichnis_benutzer(speicher, "clara").sids)
            beginn = time.perf_counter()
            for _ in range(10):
                for d in dateien[:8]:
                    verbindung.beschreibung(d.split("/", 1)[1], False)
            acht = (time.perf_counter() - beginn) / 10
        z = gleiche_rechte_ab(speicher, ("daten",))["daten"]
        v2 = vorhersage(speicher, "clara", [datei], True)[datei]
    finally:
        samba_tool("ntacl", "set", "--service=daten", alt, ziel)
    assert sid_clara in alt
    sag(f"**ACL geändert:** clara das Leserecht an `{datei}` entzogen.\n")
    sag(f"- Server: {ja(s1)}")
    sag(f"- Index vor dem Abgleich der Rechte: {ja(v1)} (veraltet)")
    sag(f"- Nachprüfung dieses einen Treffers direkt am Server ({einzeln * 1000:.1f} ms): {ja(v_live)}")
    sag(f"- Index nach dem Abgleich der Rechte ({z['sekunden']:.2f} s für {z['pfade']} Pfade, "
        f"{z['geaendert']} geändert): {ja(v2)}")
    sag(f"- Rechte von 8 Treffern am Server nachlesen: {acht * 1000:.1f} ms im Mittel\n")
    gleiche_rechte_ab(speicher, ("daten",))

    # --- 6. Durchsatz -------------------------------------------------------
    sag("## Wie schnell sich Rechte lesen lassen\n")
    beginn = time.perf_counter()
    z = gleiche_rechte_ab(speicher, ("masse",))["masse"]
    gesamt = time.perf_counter() - beginn
    sag(f"Freigabe `masse`: {z['pfade']} Pfade (Dateien und Ordner) in {z['sekunden']:.1f} s gelesen, "
        f"das sind **{z['pfade'] / z['sekunden']:.0f} Pfade je Sekunde** über eine Verbindung "
        f"(Loopback, ohne Netzlaufzeit). Der ganze Abgleich mit Start des Hilfsprozesses und Schreiben "
        f"in den Index: {gesamt:.1f} s. Verschiedene Sicherheitsbeschreibungen darunter: "
        f"{z['verschiedene']}. Nicht lesbar: {z['fehler']}.\n")
    sag("| Freigabe | Pfade | verschiedene Beschreibungen | Sekunden | Freigaberechte gelesen über |")
    sag("| --- | --- | --- | --- | --- |")
    for freigabe, z in zahlen.items():
        sag(f"| {freigabe} | {z['pfade']} | {z['verschiedene']} | {z['sekunden']:.2f} | "
            f"{z['freigaberechte_ueber']} |")
    sag("")
    sag(f"Konten mit Gruppen aus LDAP lesen: {konten_sekunden * 1000:.0f} ms für {len(KONTEN)} Konten "
        "(mit Start des Hilfsprozesses und Verbindungsaufbau).\n")

    auskunft.schliessen()
    pruef_speicher.schliessen()
    speicher.schliessen()
    text = "\n".join(aus)
    print(text)
    if args.bericht:
        Path(args.bericht).write_text(text, encoding="utf-8")
    return 1 if abweichungen or zu_viel or undicht else 0


if __name__ == "__main__":
    raise SystemExit(main())
