"""Hilfsprozess des Rechteabgleichs. Der einzige Teil von docnode, der mit Dateiserver
und Verzeichnis im Firmennetz spricht (Regel 2).

Aufruf: `python -m docnode.rechte_leser`. Der Auftrag kommt als JSON über die
Standardeingabe, das Kennwort des Dienstkontos über die Umgebungsvariable
`DOCNODE_DIENSTKONTO_KENNWORT`. Die Ergebnisse gehen zeilenweise als JSON auf die
Standardausgabe, Meldungen auf die Fehlerausgabe. Der Prozess liest nur, er fasst
weder den Index noch eine Datei auf dem Server an.

Vor der ersten Verbindung sperrt er sich selbst: Erreichbar bleiben nur die im Auftrag
genannten Server auf ihren Ports (SMB und LDAPS).

Zeilen der Ausgabe (`art`):
- `pfad`: Rechte eines Pfads (`kennung`, `pfad`, `daten` als Base64)
- `freigaberechte`: Rechte der Freigabe selbst (`kennung`, `daten`)
- `freigabe_ende`: Die Freigabe ist vollständig gelesen (`kennung`, `pfade`, `fehler`, `sekunden`)
- `konto`: ein Konto (`name`, `sid`, `gruppen`, `aktiv`)
- `konten_ende`: Alle Konten sind gelesen (`vollstaendig`: wahr, wenn alle Konten des
  Verzeichnisses abgefragt wurden und nicht nur genannte)
- `fehler`: etwas ließ sich nicht lesen (`bereich`, `meldung`)
"""

from __future__ import annotations

import base64
import json
import os
import sys

from . import netzsperre
from .typen import Abgleichsauftrag, Freigabequelle, Verzeichnisquelle

KENNWORT_VARIABLE = "DOCNODE_DIENSTKONTO_KENNWORT"


def auftrag_aus_json(daten: dict) -> Abgleichsauftrag:
    verzeichnis = daten.get("verzeichnis")
    if verzeichnis:
        verzeichnis = Verzeichnisquelle(**{**verzeichnis, "konten": tuple(verzeichnis.get("konten", ())),
                                           "zusatz_sids": tuple(verzeichnis.get("zusatz_sids", ()))})
    return Abgleichsauftrag(
        konto=daten["konto"], domaene=daten["domaene"],
        freigaben=tuple(Freigabequelle(**f) for f in daten.get("freigaben", ())),
        verzeichnis=verzeichnis or None)


def erlaubte_rechner(auftrag: Abgleichsauftrag) -> dict[str, set[int]]:
    """Die Server des Auftrags mit ihren Ports. Nur sie bleiben erreichbar."""
    rechner: dict[str, set[int]] = {}
    for freigabe in auftrag.freigaben:
        rechner.setdefault(freigabe.server, set()).add(freigabe.port)
    if auftrag.verzeichnis:
        rechner.setdefault(auftrag.verzeichnis.server, set()).add(auftrag.verzeichnis.port)
    return rechner


def _melde(**zeile) -> None:
    sys.stdout.write(json.dumps(zeile, ensure_ascii=False) + "\n")


def _b64(daten: bytes) -> str:
    return base64.b64encode(daten).decode("ascii")


def _kurz(fehler: Exception) -> str:
    return f"{type(fehler).__name__}: {fehler}".replace("\n", " ")[:300]


def _lies_freigabe(auftrag: Abgleichsauftrag, quelle: Freigabequelle, kennwort: str) -> None:
    from . import smb_rechte

    anmeldung = f"{auftrag.konto}@{auftrag.domaene}"
    try:
        verbindung = smb_rechte.Freigabe(quelle.server, quelle.freigabe, anmeldung, kennwort, quelle.port)
    except Exception as fehler:
        _melde(art="fehler", bereich=quelle.kennung,
               meldung=f"Freigabe \\\\{quelle.server}\\{quelle.freigabe} nicht erreichbar ({_kurz(fehler)})")
        return
    zaehler = [0]

    def je_pfad(pfad: str, daten: bytes) -> None:
        zaehler[0] += 1
        _melde(art="pfad", kennung=quelle.kennung, pfad=pfad, daten=_b64(daten))

    try:
        with verbindung:
            baum = verbindung.lies_baum(je_pfad)
    except Exception as fehler:  # Verbindung mitten im Lauf verloren: Freigabe gilt als nicht gelesen
        _melde(art="fehler", bereich=quelle.kennung, meldung=f"Lesen abgebrochen ({_kurz(fehler)})")
        return
    if "" in baum.fehler:
        _melde(art="fehler", bereich=quelle.kennung,
               meldung=f"Wurzel der Freigabe nicht lesbar ({baum.fehler['']})")
        return
    if quelle.freigaberechte == "lesen":
        try:
            daten = smb_rechte.freigaberechte(quelle.server, quelle.freigabe, auftrag.konto, kennwort,
                                              auftrag.domaene)
            if not daten:
                raise ValueError("der Server liefert keine Freigaberechte")
            _melde(art="freigaberechte", kennung=quelle.kennung, daten=_b64(daten))
        except Exception as fehler:
            _melde(art="fehler", bereich=quelle.kennung,
                   meldung="Freigaberechte nicht lesbar. Das Dienstkonto braucht dafür Verwaltungsrechte "
                           "auf dem Dateiserver, oder die Freigabe wird mit freigaberechte = \"jeder\" "
                           f"von Hand als offen eingetragen ({_kurz(fehler)})")
    _melde(art="freigabe_ende", kennung=quelle.kennung, pfade=zaehler[0], fehler=len(baum.fehler),
           sekunden=round(baum.sekunden, 3))


def _lies_konten(auftrag: Abgleichsauftrag, kennwort: str) -> None:
    from . import verzeichnis_ldap

    quelle = auftrag.verzeichnis
    try:
        verzeichnis = verzeichnis_ldap.Verzeichnis(
            quelle.server, f"{auftrag.konto}@{auftrag.domaene}", kennwort, quelle.basis,
            zertifikat_pruefen=quelle.zertifikat_pruefen, ca_datei=quelle.ca_datei,
            zusatz_sids=quelle.zusatz_sids, port=quelle.port)
    except Exception as fehler:
        _melde(art="fehler", bereich="verzeichnis",
               meldung=f"Verzeichnis {quelle.server} nicht erreichbar ({_kurz(fehler)})")
        return
    try:
        namen = list(quelle.konten) or verzeichnis.alle_namen()
        for name in namen:
            gefunden = verzeichnis.benutzer(name)
            if gefunden is None:
                continue
            benutzer, aktiv = gefunden
            _melde(art="konto", name=benutzer.name, sid=benutzer.sid, gruppen=list(benutzer.gruppen),
                   aktiv=aktiv)
        _melde(art="konten_ende", vollstaendig=not quelle.konten)
    except Exception as fehler:
        _melde(art="fehler", bereich="verzeichnis", meldung=f"Lesen abgebrochen ({_kurz(fehler)})")
    finally:
        try:
            verzeichnis.schliessen()
        except Exception:
            pass


def main() -> int:
    kennwort = os.environ.pop(KENNWORT_VARIABLE, "")
    try:
        auftrag = auftrag_aus_json(json.load(sys.stdin))
    except (ValueError, KeyError, TypeError) as fehler:
        print(f"Auftrag nicht lesbar: {fehler}", file=sys.stderr)
        return 2
    if not kennwort:
        print(f"Kein Kennwort für das Dienstkonto ({KENNWORT_VARIABLE}).", file=sys.stderr)
        return 2
    try:
        import ldap3  # noqa: F401
        import smbprotocol  # noqa: F401
    except ImportError:
        print('Für den Rechteabgleich fehlen Bibliotheken. Installieren mit: uv pip install -e ".[domaene]"',
              file=sys.stderr)
        return 3
    # Namen erst auflösen, dann sperren: Danach sind nur noch diese Adressen erreichbar.
    netzsperre.sperren(netzsperre.loese_auf(erlaubte_rechner(auftrag)))
    for quelle in auftrag.freigaben:
        _lies_freigabe(auftrag, quelle, kennwort)
        sys.stdout.flush()
    if auftrag.verzeichnis:
        _lies_konten(auftrag, kennwort)
    sys.stdout.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
