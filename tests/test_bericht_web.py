"""HTTP-Routen für Klassifizierung und Bericht (docs/schnittstelle.md, Phase 2)
und die Befehle `docnode bericht`, `einstufen`, `klassifizierung`, `bericht-auswerten`."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pytest

pytest.importorskip("fastapi")
from fastapi.testclient import TestClient

from docnode import netzsperre
from docnode.cli import main
from docnode.dienst import Dienst
from docnode.web import erzeuge_app

BASIS = "http://127.0.0.1:8765"


def zustand(ordner: Path) -> dict:
    return {p.relative_to(ordner).as_posix(): (hashlib.sha256(p.read_bytes()).hexdigest(), p.stat().st_mtime_ns)
            for p in sorted(ordner.rglob("*")) if p.is_file()}


@pytest.fixture
def lage(korpus: Path, tmp_path: Path):
    netzsperre.sperren()
    (korpus / "vertraege" / "Kopie.docx").write_bytes((korpus / "vertraege" / "Dokument1.docx").read_bytes())
    (korpus / "personal").mkdir()
    (korpus / "personal" / "akte.txt").write_text(
        "Personalakt · vertraulich\nFrau Sommer, geboren am 02.11.1989, Krankmeldung vom 03.03.2024",
        encoding="utf-8")
    vorher = zustand(korpus)
    dienst = Dienst(tmp_path / "index" / "d.db", einbetter_name="hash", mit_ocr=False, ueberwachung=False)
    dienst.starten()
    with TestClient(erzeuge_app(dienst, port=8765), base_url=BASIS) as client:
        assert client.post("/api/ordner", json={"pfad": str(korpus)}).status_code == 201
        assert dienst.warte_bis_ruhig(60)
        yield client, korpus
    dienst.stoppen()
    assert zustand(korpus) == vorher  # der Quellordner bleibt unberührt


def test_ueberblick_und_dokumente(lage):
    client, _ = lage
    b = client.get("/api/bericht").json()
    assert b["kennzahlen"]["dokumente"] == 7 and b["kennzahlen"]["offen"] == 7
    assert b["kennzahlen"]["besondere_kategorien"] == 1 and b["kennzahlen"]["duplikatgruppen"] == 1
    assert [s["kennung"] for s in b["stufen"]] == ["oeffentlich", "intern", "vertraulich", "streng_vertraulich"]
    ordner = {o["pfad"]: o for o in b["ordner"]}
    assert ordner["korpus/personal"]["vorschlag"] == "streng_vertraulich"
    assert ordner["korpus"]["dokumente"] == 7

    alle = client.get("/api/bericht/dokumente").json()
    assert alle["gesamt"] == 7
    akte = next(d for d in alle["dokumente"] if d["name"] == "akte.txt")
    assert akte["vorschlag"] == "streng_vertraulich" and akte["kennzeichnung"] == "vertraulich"
    assert {f["art"] for f in akte["personendaten"]} == {"gesundheit", "geburtsdatum", "name"}
    assert all("1989" not in f["beispiel"] or "•" in f["beispiel"] for f in akte["personendaten"])

    def pfade(**parameter):
        return [d["pfad"] for d in client.get("/api/bericht/dokumente", params=parameter).json()["dokumente"]]

    assert pfade(pfad="korpus/vertraege") == ["korpus/vertraege/Dokument1.docx", "korpus/vertraege/Kopie.docx"]
    assert pfade(nur="duplikate") == pfade(pfad="korpus/vertraege")
    assert pfade(art="gesundheit") == pfade(vorschlag="streng_vertraulich") == ["korpus/personal/akte.txt"]
    assert pfade(status="bestaetigt") == [] and len(pfade(anzahl=2, versatz=6)) == 1
    assert client.get("/api/bericht", params={"ordner": "fremd"}).status_code == 404
    assert client.get("/api/bericht/dokumente", params={"nur": "alles"}).status_code == 400

    gruppen = client.get("/api/bericht/duplikate").json()
    assert gruppen[0]["art"] == "gleich" and gruppen[0]["ueberzaehlig"] > 0
    assert [d["pfad"] for d in gruppen[0]["dateien"]] == pfade(pfad="korpus/vertraege")


def test_einstufen_verlauf_und_export(lage):
    client, korpus = lage
    antwort = client.post("/api/einstufung", json={"ziel": "ordner", "pfade": ["korpus/personal"], "stufe": "intern"})
    assert antwort.json() == {"geschrieben": 1}
    antwort = client.post("/api/einstufung", json={
        "ziel": "datei", "pfade": ["korpus/notiz.txt", "korpus/preise.xlsx"], "vorschlag_uebernehmen": True})
    assert antwort.json() == {"geschrieben": 2}
    b = client.get("/api/bericht").json()["kennzahlen"]
    assert (b["bestaetigt"], b["geerbt"], b["offen"], b["abweichungen"]) == (2, 1, 4, 1)
    hinweis = client.get("/api/bericht/dokumente", params={"nur": "abweichungen"}).json()["dokumente"][0]
    assert hinweis["geerbt_von"] == "korpus/personal" and "liegt über" in hinweis["abweichung"]

    schlecht = client.post("/api/einstufung", json={"ziel": "datei", "pfade": ["korpus/fehlt.txt"], "stufe": "intern"})
    assert schlecht.status_code == 400 and "nicht im Index" in schlecht.json()["fehler"]
    assert client.post("/api/einstufung", json={"ziel": "akte", "pfade": ["x"]}).status_code == 400
    # Ohne JSON-Inhaltstyp (fremde Seite mit Formular) geht nichts durch.
    assert client.post("/api/einstufung", content="ziel=datei",
                       headers={"Content-Type": "text/plain"}).status_code == 403

    verlauf = client.get("/api/einstufung/verlauf").json()
    assert len(verlauf) == 3 and verlauf[-1]["pfad"] == "korpus/personal" and verlauf[-1]["von"]
    assert len(client.get("/api/einstufung/verlauf", params={"pfad": "korpus/notiz.txt"}).json()) == 1

    for format, anfang in (("html", b"<!doctype html>"), ("md", b"# Klassifizierungsbericht"),
                           ("csv", "﻿Pfad;".encode()), ("xlsx", b"PK")):
        export = client.get("/api/bericht/export", params={"format": format, "ordner": "korpus"})
        assert export.status_code == 200 and export.content.startswith(anfang)
        assert export.headers["content-disposition"].endswith(f'.{format}"')
        assert "attachment" in export.headers["content-disposition"]
    assert client.get("/api/bericht/export", params={"format": "pdf"}).status_code == 400
    assert not list(korpus.rglob("klassifizierungsbericht*"))


def test_stufen_umbenennen_und_ergaenzen(lage):
    client, _ = lage
    k = client.get("/api/klassifizierung").json()
    assert k["standard"] == "intern" and any(a["art"] == "gesundheit" for a in k["arten"])
    alt = k["regelstand"]
    k["stufen"][2]["name"] = "Geschäftsgeheimnis"
    k["stufen"].append({"name": "Nur Geschäftsführung"})
    antwort = client.put("/api/klassifizierung", json={x: k[x] for x in ("stufen", "standard", "regeln")})
    assert antwort.status_code == 200 and antwort.json()["regelstand"] != alt
    assert antwort.json()["stufen"][-1] == {"kennung": "nur_geschaeftsfuehrung", "name": "Nur Geschäftsführung"}
    client.post("/api/einstufung", json={"ziel": "datei", "pfade": ["korpus/notiz.txt"],
                                         "stufe": "nur_geschaeftsfuehrung"})
    b = client.get("/api/bericht").json()
    assert b["kennzahlen"]["je_stufe"][-1] == {"kennung": "nur_geschaeftsfuehrung", "name": "Nur Geschäftsführung",
                                               "vorgeschlagen": 0, "bestaetigt": 1}
    assert b["kennzahlen"]["je_stufe"][2]["name"] == "Geschäftsgeheimnis"
    # Eine vergebene Stufe lässt sich nicht entfernen.
    k = client.get("/api/klassifizierung").json()
    k["stufen"].pop()
    antwort = client.put("/api/klassifizierung", json={x: k[x] for x in ("stufen", "standard", "regeln")})
    assert antwort.status_code == 400 and "noch vergeben" in antwort.json()["fehler"]


def test_freigabe_und_pruefdatum(lage):
    client, _ = lage
    akte = "korpus/personal/akte.txt"

    def dokument(**parameter):
        liste = client.get("/api/bericht/dokumente", params=parameter).json()["dokumente"]
        return {d["pfad"]: d for d in liste}

    d = dokument()[akte]
    assert (d["freigegeben_von"], d["freigegeben_am"], d["pruefdatum"], d["lenkung_von"], d["herkunft"]) == (None,) * 5
    assert client.post("/api/einstufung", json={"ziel": "datei", "pfade": [akte],
                                                "stufe": "streng_vertraulich"}).status_code == 200
    assert list(dokument(nur="ohne_freigabe")) == [akte]
    antwort = client.post("/api/lenkung", json={"ziel": "datei", "pfade": [akte], "freigabe": "erteilen",
                                                "pruefdatum": "2020-01-31", "anmerkung": "Jahresprüfung"})
    assert antwort.status_code == 200 and antwort.json() == {"geschrieben": 1}
    d = dokument()[akte]
    assert d["freigegeben_von"] and d["freigegeben_am"] > 0 and d["pruefdatum"] == "2020-01-31"
    assert "Prüfung fällig seit 31.01.2020" in d["abweichung"]
    assert dokument(nur="ohne_freigabe") == {} and list(dokument(nur="pruefung_faellig")) == [akte]
    k = client.get("/api/bericht").json()["kennzahlen"]
    assert (k["freigegeben"], k["bestaetigt_ohne_freigabe"], k["mit_pruefdatum"], k["pruefung_faellig"]) == (1, 0, 1, 1)

    # Ordner: Die Angabe gilt für alles darin und für die Ordner darunter.
    assert client.post("/api/lenkung", json={"ziel": "ordner", "pfade": ["korpus"],
                                             "pruefdatum": "2031-06-30"}).json() == {"geschrieben": 1}
    ordner = {o["pfad"]: o for o in client.get("/api/bericht").json()["ordner"]}
    assert ordner["korpus"]["pruefdatum"] == "2031-06-30" and ordner["korpus"]["lenkung_von"] is None
    assert ordner["korpus/vertraege"]["lenkung_von"] == "korpus"
    geerbt = dokument(pfad="korpus/vertraege")["korpus/vertraege/Dokument1.docx"]
    assert geerbt["pruefdatum"] == "2031-06-30" and geerbt["lenkung_von"] == "korpus"
    assert dokument()[akte]["pruefdatum"] == "2020-01-31"  # die eigene Angabe geht vor

    verlauf = client.get("/api/lenkung/verlauf", params={"pfad": akte}).json()
    assert len(verlauf) == 1 and verlauf[0]["anmerkung"] == "Jahresprüfung" and verlauf[0]["herkunft"] == "docnode"
    assert len(client.get("/api/lenkung/verlauf").json()) == 2
    assert client.get("/api/einstufung/verlauf").json()[0]["herkunft"] == "docnode"

    assert client.post("/api/lenkung", json={"ziel": "datei", "pfade": [akte], "freigabe": "zuruecknehmen",
                                             "pruefdatum": ""}).json() == {"geschrieben": 1}
    d = dokument()[akte]
    # Ohne eigene Angabe gilt wieder, was am Ordner steht.
    assert d["freigegeben_von"] is None and (d["pruefdatum"], d["lenkung_von"]) == ("2031-06-30", "korpus")
    for koerper in ({"ziel": "datei", "pfade": [akte]},
                    {"ziel": "datei", "pfade": [akte], "pruefdatum": "übermorgen"},
                    {"ziel": "datei", "pfade": ["korpus/fehlt.txt"], "freigabe": "erteilen"}):
        antwort = client.post("/api/lenkung", json=koerper)
        assert antwort.status_code == 400 and antwort.json()["fehler"]
    assert client.post("/api/lenkung", json={"ziel": "datei", "pfade": [akte], "freigabe": "ja"}).status_code == 400
    seite = client.get("/api/bericht/export", params={"format": "html"}).text
    assert "Verlauf von Freigabe und Prüfdatum" in seite and "Jahresprüfung" in seite


# --- Kommandozeile --------------------------------------------------------------
@pytest.fixture
def index(korpus: Path, tmp_path: Path) -> str:
    db = str(tmp_path / "index" / "cli.db")
    (korpus / "lohn").mkdir()
    (korpus / "lohn" / "liste.txt").write_text("Gehaltsliste\nFrau Sommer, Gehalt 4.100,00 EUR", encoding="utf-8")
    assert main(["indexieren", str(korpus), "--db", db, "--einbetter", "hash", "--ohne-ocr", "--leise"]) == 0
    return db


def test_befehl_bericht(index, korpus, tmp_path, capsys):
    capsys.readouterr()
    assert main(["bericht", "--db", index, "--kennzeichnung", "Testdaten"]) == 0
    aus = capsys.readouterr()
    assert aus.out.startswith("# Klassifizierungsbericht (Testdaten)") and "lohn/liste.txt" in aus.out
    assert "6 Dateien analysiert" in aus.err
    ziel = tmp_path / "aus" / "bericht.xlsx"
    assert main(["bericht", "--db", index, "--ausgabe", str(ziel)]) == 0
    assert ziel.read_bytes().startswith(b"PK")
    assert main(["bericht", "--db", index, "--ausgabe", str(tmp_path / "b.html")]) == 0
    assert main(["bericht", "--db", index, "--format", "xlsx"]) == 2
    assert main(["bericht", "--db", index, "--ordner", "fremd"]) == 2
    assert main(["bericht", "--db", str(tmp_path / "fehlt.db")]) == 2


def test_bericht_landet_nie_im_quellordner(korpus, tmp_path, capsys):
    db = tmp_path / "index" / "d.db"
    dienst = Dienst(db, einbetter_name="hash", mit_ocr=False, ueberwachung=False)
    dienst.starten()
    dienst.ordner_hinzufuegen(str(korpus))
    assert dienst.warte_bis_ruhig(60)
    dienst.stoppen()
    assert main(["bericht", "--db", str(db), "--ausgabe", str(korpus / "bericht.html")]) == 2
    assert "nur gelesen" in capsys.readouterr().err and not (korpus / "bericht.html").exists()


def test_befehle_einstufen_und_klassifizierung(index, tmp_path, capsys):
    assert main(["einstufen", "lohn", "streng vertraulich", "--als-ordner", "--db", index]) == 0
    assert main(["einstufen", "notiz.txt", "vorschlag", "--db", index, "--anmerkung", "geprüft"]) == 0
    assert main(["einstufen", "notiz.txt", "vorschlag", "--db", index]) == 0
    assert "gilt schon" in capsys.readouterr().out
    assert main(["einstufen", "notiz.txt", "geheim", "--db", index]) == 2
    assert main(["einstufen", "fehlt.txt", "intern", "--db", index]) == 2
    capsys.readouterr()
    assert main(["bericht", "--db", index, "--format", "csv"]) == 0
    zeilen = capsys.readouterr().out.splitlines()
    assert any(z.startswith("lohn/liste.txt;streng vertraulich;") and "über Ordner bestätigt" in z for z in zeilen)
    assert main(["einstufen", "lohn", "-", "--als-ordner", "--db", index]) == 0

    capsys.readouterr()
    assert main(["klassifizierung", "--db", index]) == 0
    schema = json.loads(capsys.readouterr().out)
    schema["stufen"][0]["name"] = "frei"
    datei = tmp_path / "schema.json"
    datei.write_text(json.dumps(schema), encoding="utf-8")
    assert main(["klassifizierung", "--db", index, "--laden", str(datei)]) == 0
    assert json.loads(capsys.readouterr().out)["stufen"][0] == {"kennung": "oeffentlich", "name": "frei"}
    schema["standard"] = "fehlt"
    datei.write_text(json.dumps(schema), encoding="utf-8")
    assert main(["klassifizierung", "--db", index, "--laden", str(datei)]) == 2


def test_befehl_bericht_auswerten(index, korpus, tmp_path, capsys):
    (korpus / "lohn" / "kopie.txt").write_bytes((korpus / "lohn" / "liste.txt").read_bytes())
    assert main(["indexieren", str(korpus), "--db", index, "--einbetter", "hash", "--ohne-ocr", "--leise"]) == 0
    erwartung = tmp_path / "einstufung.csv"
    erwartung.write_text(
        "datei,stufe,personendaten,duplikat_gruppe,duplikat_art,anmerkung\n"
        "lohn/liste.txt,streng_vertraulich,entgelt,g1,gleich,\n"
        "lohn/kopie.txt,streng_vertraulich,entgelt,g1,gleich,\n"
        "notiz.txt,vertraulich,telefon,,,\n"
        "preise.xlsx,intern,,,,\n"
        "fehlt.pdf,intern,,,,\n", encoding="utf-8")
    capsys.readouterr()
    ziel = tmp_path / "m" / "messung.md"
    assert main(["bericht-auswerten", "--db", index, "--erwartung", str(erwartung),
                 "--kennzeichnung", "Testdaten", "--bericht", str(ziel)]) == 0
    text = ziel.read_text(encoding="utf-8")
    assert text.startswith("# Messung Klassifizierungsbericht (Testdaten)")
    assert "5 Dokumente in der Erwartung, 4 davon im Index" in text
    assert "| richtig | 3 | 75 % |" in text and "| zu niedrig | 1 | 25 % |" in text
    assert "| Lohn oder Gehalt | 2 | 2 | 2 | 100 % | 100 % |" in text
    assert "| Telefonnummer | 1 | 0 | 0 | 0 % | – |" in text
    assert "Erwartet 1 Paare, gefunden 1, davon richtig 1." in text
    assert "| notiz.txt | vertraulich | intern |" in text
    assert main(["bericht-auswerten", "--db", index, "--erwartung", str(tmp_path / "nix.csv")]) == 2
