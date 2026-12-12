"""Rechteprüfung gegen eine echte Samba-Domäne (nur, wenn die Testumgebung aus
`werkzeuge/rechtetest/umgebung_aufbauen.sh` auf diesem Rechner läuft)."""

from __future__ import annotations

import socket
import sys
from pathlib import Path

import pytest

WERKZEUG = Path(__file__).resolve().parent.parent / "werkzeuge" / "rechtetest"


def _umgebung_laeuft() -> bool:
    if not Path("/srv/rechtetest/daten").is_dir():
        return False
    try:
        socket.create_connection(("127.0.0.1", 445), timeout=1).close()
    except OSError:
        return False
    return True


pytest.importorskip("smbprotocol")
pytest.importorskip("ldap3")
pytest.importorskip("impacket")
pytestmark = pytest.mark.skipif(not _umgebung_laeuft(), reason="Samba-Testumgebung läuft nicht")


def test_vorhersage_stimmt_mit_dem_server_ueberein(tmp_path: Path, monkeypatch, capsys):
    """Der ganze Rechtetest: Keine Abweichung zwischen Vorhersage und Server, die strenge
    Prüfung zeigt nie mehr als der Server, kein Suchtreffer ohne Leserecht."""
    monkeypatch.syspath_prepend(str(WERKZEUG))
    sys.modules.pop("rechtetest", None)
    import rechtetest

    bericht = tmp_path / "bericht.md"
    monkeypatch.setattr(sys, "argv", ["rechtetest", "--bericht", str(bericht)])
    assert rechtetest.main() == 0
    text = bericht.read_text(encoding="utf-8")
    assert "(Windows-Regel, `streng=False`): **0**" in text
    assert "nicht geöffnet hätte: **0**" in text


def test_firmenbetrieb_gegen_die_domaene(tmp_path: Path, monkeypatch):
    """Der ganze Weg über HTTP: Rechteabgleich über den Hilfsprozess, Anmeldung der Benutzer
    am Verzeichnis (LDAPS), Suche nach ihren Windows-Rechten."""
    from fastapi.testclient import TestClient

    from docnode import rechteabgleich
    from docnode.anmeldung import Zugang, pruefe_am_verzeichnis
    from docnode.dienst import Dienst
    from docnode.speicher import Speicher
    from docnode.typen import Abgleichsauftrag, Freigabequelle, Serverangaben, Verzeichnisquelle
    from docnode.web import erzeuge_app

    kennwort = "Test!Pass123"
    verzeichnis = Verzeichnisquelle("127.0.0.1", "DC=firma,DC=test", zertifikat_pruefen=False)
    auftrag = Abgleichsauftrag("dienst", "firma.test",
                               (Freigabequelle("daten", "127.0.0.1", "daten", "jeder"),), verzeichnis)
    db = tmp_path / "index" / "firma.db"
    dienst = Dienst(db, einbetter_name="hash", mit_ocr=False, ueberwachung=False, abgleich_sekunden=3600)
    dienst.starten()
    zugang = None
    try:
        dienst.ordner_hinzufuegen("/srv/rechtetest/daten")
        assert dienst.warte_bis_ruhig(120)
        ergebnis = rechteabgleich.Rechtetakt(db, auftrag, kennwort, 0).einmal()
        assert ergebnis.in_ordnung, ergebnis.fehler
        zugang = Zugang(Speicher(db, nur_lesen=True, mehrere_threads=True),
                        Serverangaben(verwalter=("dienst",)),
                        lambda name, wort: pruefe_am_verzeichnis(verzeichnis, "firma.test", name, wort),
                        dienst.merke_verzeichniskonto)
        app = erzeuge_app(dienst, port=8443, zugang=zugang)

        def treffer(name: str, frage: str) -> list[str]:
            client = TestClient(app, base_url="http://127.0.0.1:8443")
            antwort = client.post("/api/anmeldung", json={"name": name, "kennwort": kennwort})
            assert antwort.status_code == 200, antwort.text
            return [t["name"] for t in client.get("/api/suche", params={
                "q": frage, "modus": "volltext"}).json()["treffer"]]

        assert treffer("clara", "Gehaltsliste Bruttogehälter") == ["Gehaltsliste.txt"]
        assert treffer("dora", "Gehaltsliste Bruttogehälter") == []
        assert treffer("anna", "Betriebsprüfung Finanzamt") == ["Betriebspruefung.txt"]
        assert treffer("bernd", "Betriebsprüfung Finanzamt") == []      # Verweigerungseintrag
        assert treffer("dora", "Umzug Kartons") == []                   # weite Rechte im verschlossenen Ordner
        assert treffer("clara", "Umzug Kartons") == ["Umzug.txt"]
        client = TestClient(app, base_url="http://127.0.0.1:8443")
        assert client.post("/api/anmeldung", json={"name": "anna", "kennwort": "falsch"}).status_code == 401
        assert client.post("/api/anmeldung", json={"name": "emil", "kennwort": kennwort}).status_code == 401
    finally:
        if zugang is not None:
            zugang.schliessen()
        dienst.stoppen()
