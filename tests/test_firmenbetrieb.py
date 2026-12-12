"""Firmenbetrieb über HTTP: Anmeldung, Sitzung, Rollen, Treffer nach Windows-Rechten, Protokoll."""

from __future__ import annotations

from pathlib import Path

import pytest
from conftest import schreibe_windows_rechte
from fastapi.testclient import TestClient

from docnode import anmeldung, rechteabgleich
from docnode.anmeldung import Zugang
from docnode.dienst import Dienst
from docnode.protokoll import Protokoll
from docnode.speicher import Speicher
from docnode.typen import Abgleichsergebnis, Benutzer, Serverangaben
from docnode.web import SITZUNGS_COOKIE, erzeuge_app

BASIS = "https://docnode.firma.test:8443"
JEDER, PERSONAL = "S-1-1-0", "S-1-5-21-1-2-3-1111"
KONTEN = {
    "clara": Benutzer("clara", (PERSONAL, JEDER), "domaene", "S-1-5-21-1-2-3-1105"),   # Personal
    "dora": Benutzer("dora", (JEDER,), "domaene", "S-1-5-21-1-2-3-1106"),
    "vera": Benutzer("vera", (JEDER,), "domaene", "S-1-5-21-1-2-3-1120"),              # Verwalterin
}
ANGABEN = Serverangaben(adresse="0.0.0.0", port=8443, ohne_tls=True, rechner_namen=("docnode.firma.test",),
                        verwalter=("vera",), hoechstalter_stunden=0)


class Lage:
    def __init__(self, db: Path, tmp_path: Path, angaben: Serverangaben = ANGABEN):
        self.zeit = [10_000.0]
        self.versuche: list[str] = []
        self.protokoll = Protokoll(tmp_path / "protokoll.jsonl")
        self.dienst = Dienst(db, einbetter_name="hash", mit_ocr=False, ueberwachung=False,
                             abgleich_sekunden=3600)
        self.zugang = Zugang(Speicher(db, nur_lesen=True, mehrere_threads=True), angaben, self._pruefe,
                             self.dienst.merke_verzeichniskonto, protokoll=self.protokoll,
                             uhr=lambda: self.zeit[0])
        self.app = erzeuge_app(self.dienst, port=angaben.port, zugang=self.zugang)

    def _pruefe(self, name: str, kennwort: str) -> Benutzer | None:
        self.versuche.append(name)
        return KONTEN.get(name) if kennwort == "richtig" else None

    def client(self, name: str | None = None) -> TestClient:
        client = TestClient(self.app, base_url=BASIS)
        if name:
            antwort = client.post("/api/anmeldung", json={"name": name, "kennwort": "richtig"})
            assert antwort.status_code == 200, antwort.text
        return client


@pytest.fixture
def lage(dienst_index: Path, tmp_path: Path):
    schreibe_windows_rechte(dienst_index)
    lage = Lage(dienst_index, tmp_path)
    yield lage
    lage.zugang.schliessen()
    lage.dienst.stoppen()


def test_ohne_sitzung_gibt_es_nichts(lage: Lage):
    client = lage.client()
    for pfad in ("/api/suche?q=Gehalt", "/api/stand", "/api/ordner", "/api/vorschau?pfad=privat/gehalt.txt",
                 "/api/datei?pfad=privat/gehalt.txt", "/api/bericht", "/api/fehler"):
        assert client.get(pfad).status_code == 401, pfad
    assert client.get("/api/ich").json() == {"firmenbetrieb": True, "angemeldet": False, "name": None,
                                             "verwalter": False}
    assert client.get("/").status_code in (200, 404)  # die Anmeldeseite selbst ist frei


def test_anmeldung_setzt_geschuetztes_cookie(lage: Lage):
    client = lage.client()
    falsch = client.post("/api/anmeldung", json={"name": "dora", "kennwort": "falsch"})
    assert falsch.status_code == 401 and SITZUNGS_COOKIE not in falsch.cookies
    antwort = client.post("/api/anmeldung", json={"name": "FIRMA\\Dora", "kennwort": "richtig"})
    assert antwort.status_code == 200 and antwort.json() == {"name": "dora", "verwalter": False}
    cookie = antwort.headers["set-cookie"].lower()
    assert "httponly" in cookie and "samesite=strict" in cookie and "secure" in cookie
    assert client.get("/api/ich").json()["name"] == "dora"
    # Das Konto steht mit frischen Gruppen im Index, der Sitzungsschlüssel nirgends.
    schluessel = antwort.cookies[SITZUNGS_COOKIE]
    assert schluessel.encode() not in Path(lage.dienst.db_pfad).read_bytes()
    assert schluessel not in (lage.protokoll.pfad.read_text(encoding="utf-8"))
    assert client.post("/api/abmeldung", headers={"content-type": "application/json"}).status_code == 204
    assert client.get("/api/suche?q=Wartung").status_code == 401


def test_zwei_benutzer_sehen_verschiedene_treffer(lage: Lage):
    clara, dora = lage.client("clara"), lage.client("dora")
    frage = "/api/suche?q=Gehaltsliste Sommer brutto&modus=volltext"
    assert clara.get(frage).json()["treffer"][0]["pfad"] == "privat/gehalt.txt"
    assert "privat/gehalt.txt" not in [t["pfad"] for t in dora.get(frage).json()["treffer"]]
    assert clara.get("/api/vorschau?pfad=privat/gehalt.txt").status_code == 200
    assert clara.get("/api/datei?pfad=privat/gehalt.txt").status_code == 200
    # Für dora sieht die gesperrte Datei aus wie eine, die es nicht gibt.
    gesperrt = dora.get("/api/vorschau?pfad=privat/gehalt.txt")
    fehlt = dora.get("/api/vorschau?pfad=privat/gibt_es_nicht.txt")
    assert gesperrt.status_code == fehlt.status_code == 404 and gesperrt.json() == fehlt.json()
    assert dora.get("/api/datei?pfad=privat/gehalt.txt").status_code == 404
    assert dora.get("/api/vorschau?pfad=privat/handbuch.txt").status_code == 200


def test_rollen(lage: Lage):
    dora, vera = lage.client("dora"), lage.client("vera")
    for pfad in ("/api/ordner", "/api/bericht", "/api/fehler", "/api/klassifizierung", "/api/verzeichnisse"):
        assert dora.get(pfad).status_code == 403, pfad
        assert vera.get(pfad).status_code == 200, pfad
    assert dora.post("/api/ordner", json={"pfad": "/tmp"}).status_code == 403
    fuer_dora = dora.get("/api/stand").json()   # gleiche Form, aber nichts über Ordner und Umfang
    assert fuer_dora["ordner"] == [] and fuer_dora["index"]["dateien"] == 0 and "rechte" not in fuer_dora
    stand = vera.get("/api/stand").json()
    assert stand["rechte"]["pfade"] > 0 and stand["rechte"]["konten"] >= 2 and "ordner" in stand
    assert vera.get("/api/ich").json()["verwalter"] is True
    # Auch die Verwalterin sucht nur mit ihren eigenen Dateirechten.
    treffer = vera.get("/api/suche?q=Gehaltsliste Sommer brutto&modus=volltext").json()["treffer"]
    assert "privat/gehalt.txt" not in [t["pfad"] for t in treffer]
    # Öffnen auf dem Server gibt es im Firmenbetrieb für niemanden.
    assert vera.post("/api/oeffnen", json={"pfad": "korpus/notiz.txt", "ziel": "datei"}).status_code == 404


def test_verwalter_ueber_gruppe(dienst_index: Path, tmp_path: Path):
    schreibe_windows_rechte(dienst_index)
    lage = Lage(dienst_index, tmp_path, Serverangaben(ohne_tls=True, rechner_namen=("docnode.firma.test",),
                                                      verwalter_gruppen=(PERSONAL,), port=8443))
    try:
        assert lage.client("clara").get("/api/ich").json()["verwalter"] is True
        assert lage.client("dora").get("/api/ich").json()["verwalter"] is False
    finally:
        lage.zugang.schliessen()
        lage.dienst.stoppen()


def test_fehlversuche_bremsen(lage: Lage):
    client = lage.client()
    for _ in range(anmeldung.FEHLVERSUCHE):
        assert client.post("/api/anmeldung", json={"name": "dora", "kennwort": "x"}).status_code == 401
    assert client.post("/api/anmeldung", json={"name": "dora", "kennwort": "richtig"}).status_code == 429
    assert len(lage.versuche) == anmeldung.FEHLVERSUCHE          # der letzte Versuch wurde nicht mehr geprüft
    assert client.post("/api/anmeldung", json={"name": "clara", "kennwort": "richtig"}).status_code == 200
    lage.zeit[0] += anmeldung.PAUSE_SEKUNDEN + 1
    assert client.post("/api/anmeldung", json={"name": "dora", "kennwort": "richtig"}).status_code == 200


def test_unzulaessige_namen_und_leeres_kennwort_werden_nicht_geprueft(lage: Lage):
    client = lage.client()
    for name, wort in (("dora)(cn=*", "richtig"), ("", "richtig"), ("dora", ""), ("a" * 80, "richtig")):
        assert client.post("/api/anmeldung", json={"name": name, "kennwort": wort}).status_code == 401
    assert lage.versuche == []


def test_sitzung_endet_nach_ablauf_und_bei_gesperrtem_konto(lage: Lage):
    dora, clara = lage.client("dora"), lage.client("clara")
    assert dora.get("/api/suche?q=Wartung").status_code == 200
    # Der Rechteabgleich sperrt das Konto: Die laufende Sitzung endet.
    speicher = Speicher(lage.dienst.db_pfad)
    speicher.setze_verzeichniskonto(KONTEN["dora"], False, 20_000.0)
    speicher.schliessen()
    assert dora.get("/api/suche?q=Wartung").status_code == 401
    assert clara.get("/api/suche?q=Wartung").status_code == 200
    lage.zeit[0] += ANGABEN.sitzung_stunden * 3600 + 1
    assert clara.get("/api/suche?q=Wartung").status_code == 401


def test_gruppen_aus_dem_index_gelten_sofort(lage: Lage):
    """Nimmt der Abgleich clara aus der Gruppe Personal, sieht ihre laufende Sitzung die Datei nicht mehr."""
    clara = lage.client("clara")
    assert clara.get("/api/vorschau?pfad=privat/gehalt.txt").status_code == 200
    speicher = Speicher(lage.dienst.db_pfad)
    speicher.setze_verzeichniskonto(Benutzer("clara", (JEDER,), "domaene", KONTEN["clara"].sid), True, 20_000.0)
    speicher.schliessen()
    assert clara.get("/api/vorschau?pfad=privat/gehalt.txt").status_code == 404


def test_protokoll_nennt_benutzer_und_dateien(lage: Lage):
    dora = lage.client("dora")
    dora.get("/api/suche?q=Wartung Lüftungsanlage&modus=volltext")
    dora.get("/api/vorschau?pfad=privat/handbuch.txt")
    dora.get("/api/vorschau?pfad=privat/gehalt.txt")
    lage.client().post("/api/anmeldung", json={"name": "dora", "kennwort": "falsch"})
    zeilen = lage.protokoll.lies()
    assert [(z["benutzer"], z["werkzeug"], bool(z.get("abgelehnt"))) for z in zeilen] == [
        ("dora", "anmeldung", False), ("dora", "suche", False), ("dora", "vorschau", False),
        ("dora", "vorschau", True), ("dora", "anmeldung", True)]
    assert zeilen[1]["frage"] == "Wartung Lüftungsanlage" and "privat/handbuch.txt" in zeilen[1]["dateien"]
    assert "richtig" not in lage.protokoll.pfad.read_text(encoding="utf-8")


def test_host_und_fremde_seiten(lage: Lage):
    client = lage.client("dora")
    assert client.get("/api/ich", headers={"host": "boese.example"}).status_code == 403
    fremd = client.post("/api/abmeldung", headers={"origin": "https://boese.example",
                                                   "content-type": "application/json"})
    assert fremd.status_code == 403
    assert client.get("/api/ich").json()["angemeldet"] is True


def test_zu_alte_rechte_zeigen_nichts(dienst_index: Path, tmp_path: Path):
    schreibe_windows_rechte(dienst_index)   # Rechte mit Zeitstempel 1000
    lage = Lage(dienst_index, tmp_path, Serverangaben(ohne_tls=True, rechner_namen=("docnode.firma.test",),
                                                      verwalter=("vera",), port=8443, hoechstalter_stunden=1))
    try:
        treffer = lage.client("clara").get("/api/suche?q=Wartung&modus=volltext").json()["treffer"]
        assert treffer == []
    finally:
        lage.zugang.schliessen()
        lage.dienst.stoppen()


def test_einzelplatz_bleibt_ohne_anmeldung(dienst_index: Path):
    dienst = Dienst(dienst_index, einbetter_name="hash", mit_ocr=False, ueberwachung=False)
    try:
        client = TestClient(erzeuge_app(dienst, port=8765), base_url="http://127.0.0.1:8765")
        assert client.get("/api/ich").json() == {"firmenbetrieb": False, "angemeldet": True, "name": None,
                                                 "verwalter": True}
        assert client.get("/api/suche?q=Gehaltsliste&modus=volltext").json()["treffer"]
        assert client.post("/api/anmeldung", json={"name": "a", "kennwort": "b"}).status_code == 404
    finally:
        dienst.stoppen()


# --- Einstellungen und Rechteabgleich im Hintergrund -------------------------------------

def test_serverangaben_lesen(tmp_path: Path):
    datei = tmp_path / "firma.toml"
    datei.write_text('[server]\nadresse = "0.0.0.0"\nport = 443\ntls_zertifikat = "cert.pem"\n'
                     'tls_schluessel = "key.pem"\nrechner_namen = ["docnode.firma.local"]\n'
                     'verwalter = ["vera"]\nabgleich_minuten = 5\n', encoding="utf-8")
    angaben = rechteabgleich.lade_serverangaben(datei)
    assert angaben.port == 443 and angaben.verwalter == ("vera",) and angaben.abgleich_minuten == 5
    assert angaben.tls_zertifikat == str(tmp_path / "cert.pem")


@pytest.mark.parametrize("text", [
    '[server]\nadresse = "0.0.0.0"',                                        # niemand verwaltet
    '[server]\nverwalter = ["v"]\ntls_zertifikat = "c.pem"',                # Schlüssel fehlt
    '[server]\nverwalter = ["v"]\nunbekannt = 1',
    '[server]\nverwalter = ["v"]\ntls_zertifikat = "c"\ntls_schluessel = "k"\nohne_tls = true',
])
def test_serverangaben_mit_fehlern(tmp_path: Path, text: str):
    datei = tmp_path / "firma.toml"
    datei.write_text(text, encoding="utf-8")
    with pytest.raises(rechteabgleich.EinstellungsFehler):
        rechteabgleich.lade_serverangaben(datei)


def test_befehl_verlangt_verschluesselung_im_netz(dienst_index: Path, tmp_path: Path, capsys, monkeypatch):
    from docnode.cli import main

    datei = tmp_path / "firma.toml"
    datei.write_text('konto = "leser"\ndomaene = "firma.test"\n[verzeichnis]\nserver = "dc1"\n'
                     'basis = "DC=firma,DC=test"\n[server]\nadresse = "0.0.0.0"\nverwalter = ["vera"]\n',
                     encoding="utf-8")
    monkeypatch.setenv("DOCNODE_DIENSTKONTO_KENNWORT", "x")
    code = main(["dienst", "--db", str(dienst_index), "--einbetter", "hash", "--ohne-ocr",
                 "--firmenbetrieb", str(datei)])
    assert code == 2 and "tls_zertifikat" in capsys.readouterr().err


def test_rechtetakt_laeuft_und_merkt_fehler(tmp_path: Path):
    db = tmp_path / "index.db"
    Speicher(db, einbetter_name="keiner").schliessen()
    laeufe = []

    def abgleich(speicher, auftrag, kennwort):
        laeufe.append(kennwort)
        if len(laeufe) == 2:
            raise RuntimeError("Server weg")
        return Abgleichsergebnis(freigaben={"daten": {"pfade": 3}}, konten=2)

    takt = rechteabgleich.Rechtetakt(db, None, "geheim", 1, abgleich=abgleich)
    assert takt.stand()["zeit"] is None
    assert takt.einmal().in_ordnung
    stand = takt.stand()
    assert stand["konten"] == 2 and stand["fehler"] == [] and stand["zeit"]
    assert not takt.einmal().in_ordnung                    # der Dienst läuft weiter, der Fehler steht im Stand
    assert "Server weg" in takt.stand()["fehler"][0]
    assert laeufe == ["geheim", "geheim"]


# --- Verwaltung ----------------------------------------------------------------

def test_verwaltung_nur_fuer_verwalter(lage: Lage):
    for weg in ("/api/verwaltung/rechte", "/api/verwaltung/protokoll"):
        assert lage.client().get(weg).status_code == 401
        assert lage.client("dora").get(weg).status_code == 403
        assert lage.client("vera").get(weg).status_code == 200
    assert lage.client("dora").post("/api/verwaltung/rechteabgleich", json={}).status_code == 403


def test_verwaltung_zeigt_rechtestand_je_ordner(lage: Lage):
    daten = lage.client("vera").get("/api/verwaltung/rechte").json()
    ordner = {o["kennung"]: o for o in daten["ordner"]}
    assert ordner["korpus"]["dateien"] > 0
    assert ordner["korpus"]["dateien_mit_rechten"] == ordner["korpus"]["dateien"]
    assert ordner["korpus"]["gelesen"] and ordner["korpus"]["freigaberechte"]
    assert daten["konten"]["aktiv"] >= 2
    assert daten["abgleich"] is None and daten["hoechstalter_stunden"] == 0


def test_verwaltung_liest_das_protokoll(lage: Lage):
    lage.client("dora").get("/api/suche", params={"q": "Mietvertrag", "modus": "volltext"})
    lage.client().post("/api/anmeldung", json={"name": "clara", "kennwort": "geraten-4711"})
    vera = lage.client("vera")
    eintraege = vera.get("/api/verwaltung/protokoll").json()["eintraege"]
    assert eintraege[0]["werkzeug"] == "anmeldung" and eintraege[0]["benutzer"] == "vera"   # neueste zuerst
    assert any(e["werkzeug"] == "suche" and e["frage"] == "Mietvertrag" for e in eintraege)
    assert any(e.get("abgelehnt") for e in eintraege)
    assert "geraten-4711" not in vera.get("/api/verwaltung/protokoll").text                     # kein Kennwort
    nur_dora = vera.get("/api/verwaltung/protokoll", params={"benutzer": "DORA"}).json()["eintraege"]
    assert nur_dora and {e["benutzer"] for e in nur_dora} == {"dora"}
    assert len(vera.get("/api/verwaltung/protokoll", params={"anzahl": 1}).json()["eintraege"]) == 1
    assert vera.get("/api/verwaltung/protokoll", params={"anzahl": 0}).status_code == 400


def test_protokoll_ueberspringt_kaputte_zeilen(tmp_path: Path):
    protokoll = Protokoll(tmp_path / "p.jsonl")
    protokoll.schreibe(KONTEN["dora"], "suche", frage="a")
    with open(protokoll.pfad, "a", encoding="utf-8") as datei:
        datei.write("{kaputt\n[1]\n")
    protokoll.schreibe(KONTEN["dora"], "suche", frage="b")
    assert [e["frage"] for e in protokoll.lies_letzte(5)] == ["b", "a"]


def test_rechteabgleich_auf_knopfdruck(dienst_index: Path, tmp_path: Path):
    import threading
    laeufe, fertig = [], threading.Event()

    def abgleich(speicher, auftrag, kennwort):
        laeufe.append(1)
        if len(laeufe) == 2:
            fertig.set()
        return Abgleichsergebnis(konten=1)

    takt = rechteabgleich.Rechtetakt(dienst_index, None, "x", 60, abgleich=abgleich)
    assert not takt.jetzt()                                  # läuft noch nicht
    schreibe_windows_rechte(dienst_index)
    lage = Lage(dienst_index, tmp_path)
    lage.app = erzeuge_app(lage.dienst, port=ANGABEN.port, zugang=lage.zugang, rechtetakt=takt)
    takt.starten()
    try:
        vera = lage.client("vera")
        for _ in range(100):
            if takt.stand()["zeit"]:
                break
            threading.Event().wait(0.05)
        assert vera.post("/api/verwaltung/rechteabgleich", json={}).status_code == 202
        assert fertig.wait(5)
        assert vera.get("/api/verwaltung/rechte").json()["abgleich"]["konten"] == 1
    finally:
        takt.stoppen()
        lage.zugang.schliessen()
        lage.dienst.stoppen()


def test_verwaltung_gibt_es_am_einzelplatz_nicht(dienst_index: Path):
    dienst = Dienst(dienst_index, einbetter_name="hash", mit_ocr=False, ueberwachung=False, abgleich_sekunden=3600)
    try:
        client = TestClient(erzeuge_app(dienst, port=8765), base_url="http://127.0.0.1:8765")
        assert client.get("/api/verwaltung/protokoll").status_code == 404
    finally:
        dienst.stoppen()
