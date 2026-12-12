"""Zeigt für ein Konto, welche Dateien einer Freigabe es nach der Rechnung von docnode lesen darf.

Gedacht für den Gegentest an einem echten Windows-Server: Die Ausgabe mit dem vergleichen,
was das Konto im Explorer wirklich öffnen kann (oder mit „Effektiver Zugriff“ in den
erweiterten Sicherheitseinstellungen). Liest nur, schreibt nichts, legt keinen Index an.

    python werkzeuge/rechtetest/zeige_rechte.py --server dateiserver.firma.local --freigabe Daten \\
        --dienstkonto leser --ldap dc1.firma.local --basis "DC=firma,DC=local" \\
        --upn-endung firma.local --konto anna [--unterordner Buchhaltung]

Das Kennwort des Dienstkontos wird abgefragt (oder aus DOCNODE_RECHTETEST_KENNWORT gelesen).
Gegen Windows ist dieses Werkzeug noch nicht gelaufen, nur gegen Samba.
"""

from __future__ import annotations

import argparse
import getpass
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import smb_rechte  # noqa: E402
import verzeichnis_ldap  # noqa: E402

from docnode import acl  # noqa: E402


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--server", required=True)
    p.add_argument("--freigabe", required=True)
    p.add_argument("--dienstkonto", required=True, help="Konto, das Rechte und Verzeichnis lesen darf")
    p.add_argument("--ldap", required=True, help="Domänencontroller für LDAPS (Port 636)")
    p.add_argument("--basis", required=True, help='Suchbasis, z. B. "DC=firma,DC=local"')
    p.add_argument("--upn-endung", required=True, help="Domänenname für die LDAP-Anmeldung")
    p.add_argument("--konto", required=True, action="append", help="Konto, das geprüft wird (mehrfach möglich)")
    p.add_argument("--zusatz-sid", action="append", default=[],
                   help="SID, die jedes Konto zusätzlich trägt, z. B. S-1-5-32-545 (lokale Gruppe Benutzer)")
    p.add_argument("--zertifikat-nicht-pruefen", action="store_true")
    args = p.parse_args()
    kennwort = os.environ.get("DOCNODE_RECHTETEST_KENNWORT") or getpass.getpass("Kennwort des Dienstkontos: ")

    verzeichnis = verzeichnis_ldap.Verzeichnis(
        args.ldap, f"{args.dienstkonto}@{args.upn_endung}", kennwort, args.basis,
        zertifikat_pruefen=not args.zertifikat_nicht_pruefen, zusatz_sids=tuple(args.zusatz_sid))
    konten = {}
    for name in args.konto:
        gefunden = verzeichnis.benutzer(name)
        if gefunden is None:
            print(f"Konto {name} nicht gefunden.", file=sys.stderr)
            return 2
        konten[name] = gefunden
        print(f"{name}: {'aktiv' if gefunden[1] else 'GESPERRT'}, SID {gefunden[0].sid}, "
              f"{len(gefunden[0].gruppen)} Gruppen-SIDs")
        for sid in gefunden[0].gruppen:
            print(f"    {sid}")
    verzeichnis.schliessen()

    with smb_rechte.Freigabe(args.server, args.freigabe, args.dienstkonto, kennwort) as verbindung:
        baum = verbindung.lies_baum()
    try:
        freigabe = acl.lies(smb_rechte.freigaberechte(args.server, args.freigabe, args.dienstkonto,
                                                      kennwort, args.upn_endung))
    except Exception as fehler:  # braucht Verwaltungsrechte auf dem Dateiserver
        freigabe = None
        print(f"Freigaberechte nicht lesbar ({type(fehler).__name__}), geprüft werden nur Dateirechte.")
    print(f"\n{len(baum.rechte)} Pfade in {baum.sekunden:.1f} s gelesen, {len(baum.fehler)} nicht lesbar.")
    print("Spalten je Konto: wie Windows / streng (auch alle Ordner darüber müssen lesbar sein)\n")
    for pfad in sorted(baum.rechte):
        if pfad.endswith("/") or pfad == "":
            continue
        zeile = []
        for name, (benutzer, aktiv) in konten.items():
            sids = benutzer.sids if aktiv else frozenset()
            offen = freigabe is None or acl.darf(freigabe, sids)
            datei = offen and acl.darf(acl.lies(baum.rechte[pfad]), sids)
            teile = pfad.split("/")[:-1]
            ordner = ["".join(t + "/" for t in teile[:n]) for n in range(len(teile) + 1)]
            streng = datei and all(acl.darf(acl.lies(baum.rechte[o]), sids) for o in ordner)
            zeile.append(f"{name}: {'ja' if datei else 'nein':4} / {'ja' if streng else 'nein':4}")
        print(f"{pfad:60} " + "   ".join(zeile))
    for pfad, fehler in baum.fehler.items():
        print(f"nicht lesbar: {pfad} ({fehler})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
