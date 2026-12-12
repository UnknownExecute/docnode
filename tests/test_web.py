"""HTTP-Schnittstelle: Routen aus docs/schnittstelle.md und der Schutz davor."""

from __future__ import annotations

import hashlib
from pathlib import Path

import pytest

pytest.importorskip("fastapi")
from fastapi.testclient import TestClient

from docnode import netzsperre
from docnode.dienst import Dienst
from docnode.web import CSP, erzeuge_app

BASIS = "http://127.0.0.1:8765"
JSON = {"Content-Type": "application/json"}


def zustand(ordner: Path) -> dict:
    return {p.relative_to(ordner).as_posix(): (hashlib.sha256(p.read_bytes()).hexdigest(), p.stat().st_mtime_ns)
            for p in sorted(ordner.rglob("*")) if p.is_file()}


@pytest.fixture
def lage(korpus: Path, tmp_path: Path):
    """Dienst mit indexiertem Testordner hinter der HTTP-Schicht, bei aktiver Netzsperre."""
    netzsperre.sperren()
    dienst = Dienst(tmp_path / "index" / "d.db", einbetter_name="hash", mit_ocr=False,
                    ueberwachung=False)
    dienst.starten()
    geoeffnet: list[tuple[Path, str]] = []
    statisch = tmp_path / "statisch"
    (statisch / "assets").mkdir(parents=True)
    (statisch / "index.html").write_text("<!doctype html><title>docnode</title>", encoding="utf-8")
    (statisch / "assets" / "app-abc123.js").write_text("console.log('docnode')", encoding="utf-8")
    app = erzeuge_app(dienst, port=8765, oeffner=lambda pfad, ziel: geoeffnet.append((pfad, ziel)),
                      statisch=statisch)
    with TestClient(app, base_url=BASIS) as client:
        antwort = client.post("/api/ordner", json={"pfad": str(korpus)})
        assert antwort.status_code == 201 and antwort.json()["kennung"] == "korpus"
        assert dienst.warte_bis_ruhig(60)
        yield client, dienst, korpus, geoeffnet
    dienst.stoppen()
    netzsperre.freigeben()


def test_stand(lage):
    client, *_ = lage
    antwort = client.get("/api/stand")
    assert antwort.status_code == 200
    stand = antwort.json()
    assert set(stand) == {"version", "einbetter", "modell", "ocr_verfuegbar", "index", "arbeit", "ordner",
                          "assistent"}
    assert stand["assistent"] == {"ort": "aus", "modell": None, "cloud_stufen": []}
    assert stand["index"] == {"dateien": 5, "seiten": 6, "abschnitte": stand["index"]["abschnitte"], "fehler": 0}
    assert set(stand["arbeit"]) == {"zustand", "ordner", "datei", "erledigt", "gesamt", "meldung"}
    assert set(stand["ordner"][0]) == {"kennung", "pfad", "vorhanden", "dateien", "fehler",
                                       "letzter_abgleich", "ueberwacht", "wartet"}
    assert antwort.headers["cache-control"] == "no-store"


def test_sicherheitskoepfe(lage):
    client, *_ = lage
    for pfad in ("/api/stand", "/", "/api/gibt_es_nicht"):
        koepfe = client.get(pfad).headers
        assert koepfe["content-security-policy"] == CSP
        assert koepfe["x-content-type-options"] == "nosniff"
        assert koepfe["referrer-policy"] == "no-referrer"
    assert "default-src 'self'" in CSP and "http" not in CSP


@pytest.mark.parametrize("host", ["boese.example", "127.0.0.1.boese.example", "127.0.0.1:9999",
                                  "localhost", "192.168.1.5:8765", ""])
def test_fremder_host_wird_abgelehnt(lage, host):
    client, *_ = lage
    antwort = client.get("/api/stand", headers={"Host": host})
    assert antwort.status_code == 403 and "fehler" in antwort.json()
    assert client.get("/", headers={"Host": host}).status_code == 403


@pytest.mark.parametrize("host", ["127.0.0.1:8765", "localhost:8765", "[::1]:8765", "LOCALHOST:8765"])
def test_eigener_host_ist_erlaubt(lage, host):
    client, *_ = lage
    assert client.get("/api/stand", headers={"Host": host}).status_code == 200


def test_schreiben_nur_vom_eigenen_ursprung_und_als_json(lage, tmp_path: Path):
    client, dienst, _, _ = lage
    neu = tmp_path / "weiterer"
    neu.mkdir()
    koerper = {"pfad": str(neu)}
    fremd = client.post("/api/ordner", json=koerper, headers={"Origin": "http://boese.example"})
    assert fremd.status_code == 403
    formular = client.post("/api/ordner", data={"pfad": str(neu)})
    assert formular.status_code == 403
    text = client.post("/api/ordner", content='{"pfad": "x"}', headers={"Content-Type": "text/plain"})
    assert text.status_code == 403
    assert client.delete("/api/ordner/korpus").status_code == 403  # ohne Inhaltstyp
    fremde_seite = client.get("/api/suche", params={"q": "Rechnung"}, headers={"Sec-Fetch-Site": "cross-site"})
    assert fremde_seite.status_code == 403
    assert client.options("/api/ordner").status_code == 403
    assert [o["kennung"] for o in dienst.ordner_liste()] == ["korpus"]
    eigen = client.post("/api/ordner", json=koerper, headers={"Origin": BASIS})
    assert eigen.status_code == 201 and eigen.json()["kennung"] == "weiterer"


def test_ordner_routen(lage, tmp_path: Path):
    client, dienst, korpus, _ = lage
    assert [o["kennung"] for o in client.get("/api/ordner").json()] == ["korpus"]
    doppelt = client.post("/api/ordner", json={"pfad": str(korpus)})
    assert doppelt.status_code == 400 and "schon enthalten" in doppelt.json()["fehler"]
    assert client.post("/api/ordner", json={"pfad": str(tmp_path / "fehlt")}).status_code == 400
    assert client.post("/api/ordner", json={}).status_code == 400
    assert client.post("/api/ordner", json={}).json()["fehler"].startswith("Ungültige Anfrage")
    assert client.post("/api/ordner/korpus/abgleich", json={}).status_code == 202
    assert client.post("/api/ordner/fehlt/abgleich", json={}).status_code == 404
    assert dienst.warte_bis_ruhig(60)
    assert client.delete("/api/ordner/fehlt", headers=JSON).status_code == 404
    weg = client.delete("/api/ordner/korpus", headers=JSON)
    assert weg.status_code == 204 and weg.content == b""
    assert client.get("/api/ordner").json() == []
    assert client.get("/api/stand").json()["index"]["dateien"] == 0


def test_ordner_in_arbeit_gibt_409(lage, monkeypatch):
    client, dienst, _, _ = lage
    from docnode.dienst import OrdnerInArbeit

    def besetzt(kennung):
        raise OrdnerInArbeit("Der Ordner wird gerade indexiert.")

    monkeypatch.setattr(dienst, "ordner_entfernen", besetzt)
    antwort = client.delete("/api/ordner/korpus", headers=JSON)
    assert antwort.status_code == 409 and "indexiert" in antwort.json()["fehler"]


def test_verzeichnisse(lage):
    client, _, korpus, _ = lage
    start = client.get("/api/verzeichnisse").json()
    assert start["pfad"] is None and start["eintraege"] == start["start"]
    antwort = client.get("/api/verzeichnisse", params={"pfad": str(korpus)}).json()
    assert [e["name"] for e in antwort["eintraege"]] == ["vertraege"]
    assert antwort["eltern"] == str(korpus.resolve().parent)
    assert client.get("/api/verzeichnisse", params={"pfad": str(korpus / "fehlt")}).status_code == 400


def test_suche(lage):
    client, *_ = lage
    antwort = client.get("/api/suche", params={"q": "Kündigungsfrist Lagerhalle"})
    assert antwort.status_code == 200
    daten = antwort.json()
    assert set(daten) == {"frage", "modus", "dauer_ms", "hinweis", "treffer"}
    t = daten["treffer"][0]
    assert set(t) == {"abschnitt_id", "pfad", "ordner", "rel_pfad", "name", "art", "seite", "seiten",
                      "seitenwort", "ausschnitt", "marken", "quellen", "groesse", "geaendert", "textquelle"}
    assert t["pfad"] == "korpus/vertraege/Dokument1.docx"
    assert len(client.get("/api/suche", params={"q": "Rechnung Miete Helm", "k": 2}).json()["treffer"]) == 2
    for falsch in ({"q": ""}, {"q": "   "}, {}, {"q": "x", "modus": "raten"}, {"q": "x", "k": 0},
                   {"q": "x", "k": 51}, {"q": "x", "k": "viele"}):
        antwort = client.get("/api/suche", params=falsch)
        assert antwort.status_code == 400 and antwort.json()["fehler"], falsch
    assert client.get("/api/suche", params={"q": '"; DROP TABLE dateien; --'}).status_code == 200
    assert client.get("/api/stand").json()["index"]["dateien"] == 5


def test_vorschau(lage):
    client, *_ = lage
    t = client.get("/api/suche", params={"q": "Zahlbar binnen 14 Tagen", "modus": "volltext"}).json()["treffer"][0]
    antwort = client.get("/api/vorschau", params={"pfad": t["pfad"], "seite": t["seite"],
                                                  "abschnitt": t["abschnitt_id"], "q": "Zahlbar"})
    v = antwort.json()
    assert set(v) == {"pfad", "name", "art", "seite", "seiten", "seitenwort", "text", "fundstelle",
                      "marken", "original", "textquelle", "groesse", "geaendert"}
    assert v["seite"] == 2 and v["original"] == "pdf" and v["text"][slice(*v["fundstelle"])].startswith("Zahlbar")
    assert client.get("/api/vorschau", params={"pfad": t["pfad"]}).json()["seite"] == 1
    assert client.get("/api/vorschau", params={"pfad": "korpus/fehlt.pdf"}).status_code == 404
    assert client.get("/api/vorschau").status_code == 400
    assert client.get("/api/vorschau", params={"pfad": t["pfad"], "seite": 0}).status_code == 400


def test_datei_abruf(lage):
    client, _, korpus, _ = lage
    vorher = zustand(korpus)
    pdf = client.get("/api/datei", params={"pfad": "korpus/rechnung_holz.pdf"})
    assert pdf.status_code == 200 and pdf.content == (korpus / "rechnung_holz.pdf").read_bytes()
    assert pdf.headers["content-type"] == "application/pdf"
    assert pdf.headers["content-disposition"].startswith("inline")
    assert "content-security-policy" not in pdf.headers and pdf.headers["x-content-type-options"] == "nosniff"
    teil = client.get("/api/datei", params={"pfad": "korpus/rechnung_holz.pdf"}, headers={"Range": "bytes=0-3"})
    assert teil.status_code == 206 and teil.content == b"%PDF"
    docx = client.get("/api/datei", params={"pfad": "korpus/vertraege/Dokument1.docx"})
    assert docx.status_code == 200 and docx.headers["content-disposition"].startswith("attachment")
    assert docx.headers["content-security-policy"] == CSP
    txt = client.get("/api/datei", params={"pfad": "korpus/notiz.txt"})
    assert txt.headers["content-disposition"].startswith("attachment")  # nie als Seite im Browser
    assert zustand(korpus) == vorher


@pytest.mark.parametrize("pfad", [
    "korpus/../geheim.txt", "korpus/%2e%2e/geheim.txt", "../geheim.txt", "/etc/passwd",
    "korpus/.versteckt/geheim.txt", "korpus/programm.exe", "korpus/fehlt.pdf", "korpus",
    "korpus/vertraege", "", "korpus\\..\\geheim.txt", "C:\\Windows\\win.ini",
])
def test_nur_dateien_aus_dem_index(lage, tmp_path: Path, pfad):
    client, _, _, geoeffnet = lage
    (tmp_path / "geheim.txt").write_text("nicht im Quellordner")
    assert client.get("/api/datei", params={"pfad": pfad}).status_code == 404
    assert client.get("/api/vorschau", params={"pfad": pfad}).status_code in (400, 404)
    assert client.post("/api/oeffnen", json={"pfad": pfad}).status_code == 404
    assert geoeffnet == []


def test_oeffnen(lage):
    client, _, korpus, geoeffnet = lage
    assert client.post("/api/oeffnen", json={"pfad": "korpus/notiz.txt", "ziel": "datei"}).status_code == 204
    assert client.post("/api/oeffnen", json={"pfad": "korpus/vertraege/Dokument1.docx", "ziel": "ordner"}).status_code == 204
    assert geoeffnet == [((korpus / "notiz.txt").resolve(), "datei"),
                         ((korpus / "vertraege" / "Dokument1.docx").resolve(), "ordner")]
    assert client.post("/api/oeffnen", json={"pfad": "korpus/notiz.txt", "ziel": "loeschen"}).status_code == 400
    assert len(geoeffnet) == 2


def test_fehlerliste(lage):
    client, dienst, korpus, _ = lage
    assert client.get("/api/fehler").json() == []
    (korpus / "kaputt.pdf").write_bytes(b"%PDF-1.4 kein PDF")
    client.post("/api/ordner/korpus/abgleich", json={})
    assert dienst.warte_bis_ruhig(60)
    fehler = client.get("/api/fehler").json()
    assert [f["pfad"] for f in fehler] == ["korpus/kaputt.pdf"] and set(fehler[0]) == {"pfad", "fehler"}


def test_unbekannte_routen(lage):
    client, *_ = lage
    antwort = client.get("/api/gibt_es_nicht")
    assert antwort.status_code == 404 and antwort.json() == {"fehler": "Nicht gefunden."}
    assert client.put("/api/stand", json={}).status_code in (404, 405)
    for pfad in ("/docs", "/redoc", "/openapi.json"):
        antwort = client.get(pfad)
        assert "swagger" not in antwort.text.lower() and "openapi" not in antwort.text.lower()


def test_oberflaeche_wird_ausgeliefert(lage):
    client, *_ = lage
    start = client.get("/")
    assert start.status_code == 200 and "<title>docnode</title>" in start.text
    assert start.headers["cache-control"] == "no-cache"
    skript = client.get("/assets/app-abc123.js")
    assert skript.status_code == 200 and "immutable" in skript.headers["cache-control"]
    assert client.get("/assets/fehlt.js").status_code == 404
    assert client.get("/irgendeine/ansicht").text == start.text
    for boese in ("/..%2f..%2fd.db", "/%2e%2e/index/d.db", "/assets/..%2f..%2f..%2fetc/passwd"):
        antwort = client.get(boese)
        assert antwort.status_code == 404 or antwort.text == start.text


def test_ohne_gebaute_oberflaeche_kommt_ein_hinweis(tmp_path: Path):
    dienst = Dienst(tmp_path / "index" / "d.db", einbetter_name="keiner", ueberwachung=False)
    try:
        with TestClient(erzeuge_app(dienst, statisch=tmp_path / "leer"), base_url=BASIS) as client:
            antwort = client.get("/")
            assert antwort.status_code == 200 and "npm run build" in antwort.text
            assert client.get("/api/stand", headers={"Host": "localhost:1234"}).status_code == 200
    finally:
        dienst.stoppen()
