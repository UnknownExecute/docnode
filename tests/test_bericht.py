"""Analyse, Einstufung, Bericht und Export, auf einem kleinen Ordner ohne Modell."""

import csv
import io
from pathlib import Path

import pytest

from docnode import analyse, bericht, einstufung, klassifizierung
from docnode.einbettung import HashEinbetter
from docnode.pipeline import indexiere
from docnode.speicher import Speicher
from docnode.typen import Benutzer

EVA = Benutzer("eva")
LANG = ("Die Wartung der Anlage erfolgt jährlich durch den Fachbetrieb und wird im Wartungsbuch "
        "vermerkt. Der Kunde erhält danach einen Bericht mit allen Messwerten. ") * 6
URLAUB = "Betriebsurlaub ist in den ersten beiden Augustwochen, Wünsche bitte bis Ende März eintragen. " * 5
VERTRAG = ("Arbeitsvertrag\nHerr Max Muster, geboren am 14.07.1996, wohnhaft Mühlweg 2, 4020 Linz\n"
           "Der monatliche Bruttolohn beträgt 3.120,00 EUR.\nSV-Nr. 1238 140796\n" + LANG)


@pytest.fixture
def firma(tmp_path: Path) -> Path:
    ordner = tmp_path / "firma"
    for name in ("Personal", "Marketing", "Ablage"):
        (ordner / name).mkdir(parents=True)
    (ordner / "Personal" / "vertrag.txt").write_text(VERTRAG, encoding="utf-8")
    (ordner / "Personal" / "urlaub.txt").write_text("Urlaubsplan Sommer\n" + URLAUB, encoding="utf-8")
    (ordner / "Ablage" / "vertrag_kopie.txt").write_text(VERTRAG, encoding="utf-8")
    (ordner / "Ablage" / "notiz.txt").write_text("VERTRAULICH\nBitte Filter bestellen.", encoding="utf-8")
    (ordner / "Marketing" / "flyer.txt").write_text("Unser Herbstangebot. Tel. 07243 555 01-0", encoding="utf-8")
    (ordner / "liesmich.txt").write_text("Hinweise zur Ablage.", encoding="utf-8")
    return ordner


@pytest.fixture
def speicher(firma: Path, tmp_path: Path) -> Speicher:
    einbetter = HashEinbetter()
    sp = Speicher(tmp_path / "index" / "i.db", einbetter_name="hash", dimension=einbetter.dimension)
    indexiere(firma, sp, einbetter, mit_ocr=False)
    assert analyse.analysiere(sp) == 6
    return sp


def test_auswertung_wertet_nur_arten_die_die_erwartung_fuehrt(speicher):
    from docnode.auswertung_bericht import Erwartung, werte_aus

    def erwartung(arten):
        return [Erwartung("Personal/vertrag.txt", "streng_vertraulich", frozenset(arten), "", "")]

    ohne = werte_aus(speicher, erwartung({"entgelt", "geburtsdatum", "sozialversicherung", "wohnanschrift"}))
    assert "name" not in ohne["arten"] and ohne["nicht_gefuehrt"] == ["name"]
    mit = werte_aus(speicher, erwartung({"name", "entgelt"}))
    assert mit["arten"]["name"] == {"erwartet": 1, "gefunden": 1, "richtig": 1, "verfehlt": [], "zuviel": []}


def zeilen(sp: Speicher) -> dict:
    return {d.pfad: d for d in bericht.erstelle(sp).dokumente}


def test_analyse_ist_fortsetzbar_und_folgt_den_regeln(speicher, firma):
    assert analyse.analysiere(speicher) == 0
    befunde = {e.rel_pfad: e.befund for e in speicher.inventar()}
    b = befunde["Personal/vertrag.txt"]
    assert b.vorschlag == "streng_vertraulich"
    assert {f.art for f in b.personendaten} == {"sozialversicherung", "entgelt", "geburtsdatum", "wohnanschrift",
                                               "name"}
    assert befunde["Ablage/notiz.txt"].kennzeichnung == "vertraulich"
    assert befunde["Marketing/flyer.txt"].vorschlag == "oeffentlich"
    assert befunde["liesmich.txt"].vorschlag == "intern" and befunde["liesmich.txt"].text_hash is None
    # Geänderte Datei: Der Befund verschwindet mit dem alten Stand und entsteht neu.
    (firma / "liesmich.txt").write_text("Passwort: geheim1234", encoding="utf-8")
    indexiere(firma, speicher, HashEinbetter(), mit_ocr=False)
    assert speicher.ohne_befund(klassifizierung.regelstand(klassifizierung.STANDARD)) == ["liesmich.txt"]
    assert analyse.analysiere(speicher) == 1
    # Neue Regeln: alles wird neu analysiert.
    daten = klassifizierung.als_dict(klassifizierung.STANDARD)
    daten["regeln"].append({"art": "text", "woerter": ["urlaubsplan"], "stufe": "oeffentlich"})
    klassifizierung.schreibe(speicher, klassifizierung.aus_dict(daten))
    assert analyse.analysiere(speicher) == 6


def test_bericht_ohne_bestaetigung(speicher):
    b = bericht.erstelle(speicher, kennzeichnung_daten="Testdaten")
    k = bericht.kennzahlen(b)
    assert (k["dokumente"], k["offen"], k["bestaetigt"], k["abweichungen"]) == (6, 6, 0, 0)
    assert k["mit_personendaten"] == 3 and k["mit_kennzeichnung"] == 1
    assert {z["kennung"]: z["vorgeschlagen"] for z in k["je_stufe"]} == {
        "oeffentlich": 1, "intern": 1, "vertraulich": 1, "streng_vertraulich": 3}
    assert [(g.art, g.pfade, g.ueberzaehlig > 0) for g in b.duplikate] == [
        ("gleich", ("Ablage/vertrag_kopie.txt", "Personal/vertrag.txt"), True)]
    ordner = {o.pfad: o for o in b.ordner}
    assert set(ordner) == {"Ablage", "Marketing", "Personal"}
    assert ordner["Ablage"].vorschlag == "streng_vertraulich"  # die höchste Stufe darin
    assert ordner["Ablage"].je_stufe == {"streng_vertraulich": 1, "vertraulich": 1}
    assert ordner["Personal"].mit_personendaten == 1 and ordner["Personal"].status == "offen"
    d = {x.pfad: x for x in b.dokumente}
    assert d["Personal/vertrag.txt"].duplikat == 1 and d["liesmich.txt"].duplikat is None


def test_einstufung_durch_den_menschen(speicher):
    assert einstufung.setze(speicher, EVA, "ordner", ["Personal/"], "intern", jetzt=100.0) == 1
    assert einstufung.setze(speicher, EVA, "datei", ["Ablage/notiz.txt", "Marketing/flyer.txt"],
                            vorschlag_uebernehmen=True, jetzt=200.0) == 2
    assert einstufung.setze(speicher, EVA, "ordner", ["Personal"], "intern") == 0  # gilt schon
    d = zeilen(speicher)
    v = d["Personal/vertrag.txt"]
    assert (v.status, v.stufe, v.geerbt_von, v.bestaetigt_von) == ("geerbt", "intern", "Personal", "eva")
    assert v.abweichung == "Vorschlag „streng vertraulich“ liegt über der bestätigten Stufe"
    assert d["Personal/urlaub.txt"].abweichung is not None  # Pfadregel schlägt mehr vor
    n = d["Ablage/notiz.txt"]
    assert (n.status, n.stufe, n.bestaetigt_am, n.abweichung) == ("bestaetigt", "vertraulich", 200.0, None)
    assert d["Ablage/vertrag_kopie.txt"].status == "offen"
    b = bericht.erstelle(speicher)
    ordner = {o.pfad: o for o in b.ordner}
    assert (ordner["Personal"].status, ordner["Personal"].stufe, ordner["Personal"].abweichungen) == \
        ("bestaetigt", "intern", 2)
    assert bericht.kennzahlen(b)["geerbt"] == 2
    # Eigene Entscheidung geht vor den Ordner, Zurücknehmen stellt den Ordner wieder her.
    einstufung.setze(speicher, EVA, "datei", ["Personal/vertrag.txt"], "streng_vertraulich", anmerkung="  Akte ")
    assert zeilen(speicher)["Personal/vertrag.txt"].status == "bestaetigt"
    einstufung.setze(speicher, EVA, "datei", ["Personal/vertrag.txt"], None)
    assert zeilen(speicher)["Personal/vertrag.txt"].status == "geerbt"
    verlauf = speicher.einstufungsverlauf()
    assert [(e.pfad, e.stufe) for e in verlauf[:2]] == [
        ("Personal/vertrag.txt", None), ("Personal/vertrag.txt", "streng_vertraulich")]
    assert verlauf[1].anmerkung == "Akte" and verlauf[1].vorschlag == "streng_vertraulich"
    assert len(verlauf) == 5  # nichts wird überschrieben


def test_einstufung_fehler_schreiben_nichts(speicher):
    for ziel, pfade, stufe, teil in [
        ("datei", ["gibtsnicht.txt"], "intern", "nicht im Index"),
        ("datei", ["liesmich.txt", "gibtsnicht.txt"], "intern", "nicht im Index"),
        ("ordner", ["Lager"], "intern", "nicht im Index"),
        ("datei", ["liesmich.txt"], "geheim", "gibt es nicht"),
        ("akte", ["liesmich.txt"], "intern", "Ziel"),
        ("datei", [], "intern", "mindestens"),
    ]:
        with pytest.raises(einstufung.EinstufungsFehler, match=teil):
            einstufung.setze(speicher, EVA, ziel, pfade, stufe)
    assert speicher.einstufungsverlauf() == []
    schema = klassifizierung.lies(speicher)
    assert einstufung.finde_stufe(schema, "Streng  Vertraulich") == "streng_vertraulich"
    with pytest.raises(einstufung.EinstufungsFehler, match="Möglich sind: öffentlich"):
        einstufung.finde_stufe(schema, "geheim")


def test_geaenderte_datei_nach_bestaetigung(speicher, firma):
    einstufung.setze(speicher, EVA, "datei", ["Personal/urlaub.txt"], "streng_vertraulich")
    (firma / "Personal" / "urlaub.txt").write_text("Urlaubsplan Winter\n" + URLAUB, encoding="utf-8")
    indexiere(firma, speicher, HashEinbetter(), mit_ocr=False)
    analyse.analysiere(speicher)
    d = zeilen(speicher)["Personal/urlaub.txt"]
    assert d.status == "bestaetigt" and d.abweichung == "Datei seit der Bestätigung geändert"


def test_modell_schlaegt_nach_bestaetigten_dokumenten_vor(speicher, firma):
    # Zwei fast gleiche Texte ohne Regel: Der bestätigte zieht den anderen mit.
    (firma / "Ablage" / "bericht_a.txt").write_text("Messprotokoll Halle A\n" + LANG, encoding="utf-8")
    (firma / "Ablage" / "bericht_b.txt").write_text("Messprotokoll Halle B\n" + LANG, encoding="utf-8")
    indexiere(firma, speicher, HashEinbetter(), mit_ocr=False)
    analyse.analysiere(speicher)
    assert zeilen(speicher)["Ablage/bericht_b.txt"].vorschlag == "intern"
    einstufung.setze(speicher, EVA, "datei", ["Ablage/bericht_a.txt"], "vertraulich")
    d = zeilen(speicher)
    assert d["Ablage/bericht_b.txt"].vorschlag == "vertraulich"
    assert "Ähnlich wie bestätigtes Dokument „bericht_a.txt“" in d["Ablage/bericht_b.txt"].gruende[0]
    assert d["Personal/vertrag.txt"].vorschlag == "streng_vertraulich"  # Regeln werden nie abgesenkt


def test_export_formate(speicher):
    einstufung.setze(speicher, EVA, "ordner", ["Personal"], "streng_vertraulich", jetzt=1_700_000_000.0)
    b = bericht.erstelle(speicher, jetzt=1_700_000_000.0, kennzeichnung_daten="Testdaten")
    md = bericht.als_markdown(b)
    assert md.startswith("# Klassifizierungsbericht (Testdaten)")
    for teil in ("## Grundlage", "A.5.12", "## Ordner", "## Duplikate", "## Verlauf der Einstufungen",
                 "| Personal | 2 | streng vertraulich |", "ersetzt keine Richtlinie"):
        assert teil in md
    assert "1238 140796" not in md and "3.120,00" not in md  # keine Klartextwerte im Bericht
    seite = bericht.als_html(b)
    assert seite.startswith("<!doctype html>") and "<script" not in seite and "http" not in seite
    assert "Personal/vertrag.txt" in seite
    tabelle = list(csv.reader(io.StringIO(bericht.als_csv(b).lstrip("﻿")), delimiter=";"))
    assert tabelle[0] == bericht.DOKUMENT_KOPF and len(tabelle) == 7
    zeile = next(z for z in tabelle if z[0] == "Personal/vertrag.txt")
    assert zeile[1] == "streng vertraulich" and zeile[4] == "über Ordner bestätigt" and zeile[5] == "eva"

    import openpyxl
    inhalt, typ, name = bericht.exportiere(b, "xlsx")
    mappe = openpyxl.load_workbook(io.BytesIO(inhalt))
    assert mappe.sheetnames == ["Grundlage", "Überblick", "Stufen", "Ordner", "Hinweise", "Daten nach Art",
                                "Personenbezogene Daten", "Duplikate", "Dokumente", "Verlauf",
                                "Verlauf Freigabe"]
    assert mappe["Dokumente"].max_row == 7 and name == "klassifizierungsbericht_2023-11-14.xlsx"
    assert "spreadsheetml" in typ
    with pytest.raises(ValueError):
        bericht.exportiere(b, "pdf")


def test_lange_listen_werden_gekuerzt_und_formeln_entschaerft(speicher, monkeypatch):
    monkeypatch.setattr(bericht, "LISTEN_MAX", 2)
    b = bericht.erstelle(speicher)
    assert "Gezeigt sind 2 von 6 Zeilen" in bericht.als_markdown(b)
    assert "Gezeigt sind 2 von 6 Zeilen" in bericht.als_html(b)
    assert len(bericht.als_csv(b).strip().split("\r\n")) == 7  # CSV bleibt vollständig
    assert bericht._sicher("=SUMME(A1)") == "'=SUMME(A1)" and bericht._sicher("normal") == "normal"


def test_bereich_eines_quellordners(tmp_path, firma):
    from docnode.dienst import Dienst

    zweiter = tmp_path / "zweiter"
    zweiter.mkdir()
    (zweiter / "a.txt").write_text("Checkliste Thermenwartung", encoding="utf-8")
    db = tmp_path / "index" / "dienst.db"
    dienst = Dienst(db, einbetter_name="hash", mit_ocr=False, ueberwachung=False)
    dienst.starten()
    try:
        dienst.ordner_hinzufuegen(str(firma))
        dienst.ordner_hinzufuegen(str(zweiter))
        assert dienst.warte_bis_ruhig(60)
    finally:
        dienst.stoppen()
    sp = Speicher(db)
    assert sp.ohne_befund(klassifizierung.regelstand(klassifizierung.STANDARD)) == []  # der Dienst zieht nach
    einstufung.setze(sp, EVA, "ordner", ["firma"], "vertraulich")
    einstufung.setze(sp, EVA, "datei", ["zweiter/a.txt"], "intern")
    b = bericht.erstelle(sp, "firma")
    assert len(b.dokumente) == 6 and all(d.pfad.startswith("firma/") for d in b.dokumente)
    assert [q.kennung for q in b.quellordner] == ["firma"]
    assert {o.pfad: o.status for o in b.ordner}["firma/Personal"] == "geerbt"
    assert [e.pfad for e in b.verlauf] == ["firma"]
    assert len(bericht.erstelle(sp).dokumente) == 7
