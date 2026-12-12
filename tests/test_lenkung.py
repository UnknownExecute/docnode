"""Freigabe und Prüfdatum: Eintragen, Vererben über Ordner, Hinweise im Bericht
und das Einlesen aus einer CSV-Datei."""

import csv
import io
from datetime import datetime
from pathlib import Path

import pytest

from docnode import analyse, bericht, einstufung, lenkung
from docnode.cli import main
from docnode.einbettung import HashEinbetter
from docnode.pipeline import indexiere
from docnode.speicher import Speicher
from docnode.typen import Benutzer

EVA = Benutzer("eva")
T = datetime(2026, 6, 1, 12).timestamp()
SPAETER = datetime(2026, 9, 1, 12).timestamp()
TEXT = "Die Wartung der Anlage erfolgt jährlich durch den Fachbetrieb. " * 8


@pytest.fixture
def firma(tmp_path: Path) -> Path:
    ordner = tmp_path / "firma"
    (ordner / "Personal" / "Akten").mkdir(parents=True)
    (ordner / "Technik").mkdir()
    (ordner / "Personal" / "urlaub.txt").write_text("Urlaubsplan\n" + TEXT, encoding="utf-8")
    (ordner / "Personal" / "Akten" / "akt.txt").write_text("Personalakt\n" + TEXT, encoding="utf-8")
    (ordner / "Technik" / "wartung.txt").write_text("Wartungsplan\n" + TEXT, encoding="utf-8")
    return ordner


@pytest.fixture
def db(tmp_path: Path) -> Path:
    return tmp_path / "index" / "i.db"


@pytest.fixture
def speicher(firma: Path, db: Path) -> Speicher:
    einbetter = HashEinbetter()
    sp = Speicher(db, einbetter_name="hash", dimension=einbetter.dimension)
    indexiere(firma, sp, einbetter, mit_ocr=False)
    analyse.analysiere(sp)
    return sp


def zeilen(sp: Speicher, jetzt: float = T) -> dict:
    return {d.pfad: d for d in bericht.erstelle(sp, jetzt=jetzt).dokumente}


def test_lies_datum():
    assert lenkung.lies_datum("2027-03-31") == lenkung.lies_datum(" 31.03.2027 ") == "2027-03-31"
    for falsch in ("31.02.2027", "nächste Woche", "", "2027-3"):
        with pytest.raises(lenkung.LenkungsFehler):
            lenkung.lies_datum(falsch)


def test_freigabe_und_pruefdatum_fuer_eine_datei(speicher):
    pfad = "Technik/wartung.txt"
    assert lenkung.setze(speicher, EVA, "datei", [pfad], freigabe="erteilen", pruefdatum="31.12.2026", jetzt=T) == 1
    z = zeilen(speicher)[pfad]
    assert (z.freigegeben_von, z.freigegeben_am, z.pruefdatum) == ("eva", T, "2026-12-31")
    assert z.lenkung_von is None and z.herkunft is None and z.abweichung is None
    # Dieselbe Angabe noch einmal schreibt nichts.
    assert lenkung.setze(speicher, EVA, "datei", [pfad], pruefdatum="2026-12-31", jetzt=T) == 0
    # Nur das Prüfdatum ändern: Die Freigabe bleibt.
    assert lenkung.setze(speicher, Benutzer("max"), "datei", [pfad], pruefdatum="2027-06-30", jetzt=T + 60) == 1
    z = zeilen(speicher)[pfad]
    assert (z.freigegeben_von, z.freigegeben_am, z.pruefdatum) == ("eva", T, "2027-06-30")
    # Zurücknehmen und Prüfdatum löschen; der Verlauf behält alles.
    assert lenkung.setze(speicher, EVA, "datei", [pfad], freigabe="zuruecknehmen", pruefdatum="", jetzt=T + 120) == 1
    z = zeilen(speicher)[pfad]
    assert (z.freigegeben_von, z.freigegeben_am, z.pruefdatum) == (None, None, None)
    verlauf = speicher.lenkungsverlauf(pfad)
    assert [(l.von, l.freigegeben_von, l.pruefdatum) for l in verlauf] == [
        ("eva", None, None), ("max", "eva", "2027-06-30"), ("eva", "eva", "2026-12-31")]
    assert speicher.lenkungsverlauf("Personal") == []


def test_ordner_vererbt_und_die_eigene_angabe_geht_vor(speicher):
    lenkung.setze(speicher, EVA, "ordner", ["Personal/"], freigabe="erteilen", pruefdatum="2027-01-31", jetzt=T)
    # Was schon vom Ordner gilt, wird an der Datei nicht noch einmal geschrieben.
    assert lenkung.setze(speicher, EVA, "datei", ["Personal/urlaub.txt"], pruefdatum="2027-01-31", jetzt=T) == 0
    # Ein eigenes Prüfdatum: Die Freigabe des Ordners bleibt für diese Datei erhalten.
    lenkung.setze(speicher, Benutzer("max"), "datei", ["Personal/Akten/akt.txt"], pruefdatum="2026-08-01", jetzt=T)
    z = zeilen(speicher)
    urlaub, akt, wartung = z["Personal/urlaub.txt"], z["Personal/Akten/akt.txt"], z["Technik/wartung.txt"]
    assert (urlaub.freigegeben_von, urlaub.pruefdatum, urlaub.lenkung_von) == ("eva", "2027-01-31", "Personal")
    assert (akt.freigegeben_von, akt.freigegeben_am, akt.pruefdatum, akt.lenkung_von) == ("eva", T, "2026-08-01", None)
    # Ausnahme im freigegebenen Ordner: Die Freigabe einer einzelnen Datei zurücknehmen.
    assert lenkung.setze(speicher, EVA, "datei", ["Personal/urlaub.txt"], freigabe="zuruecknehmen", jetzt=T) == 1
    eigen = zeilen(speicher)["Personal/urlaub.txt"]
    assert (eigen.freigegeben_von, eigen.pruefdatum, eigen.lenkung_von) == (None, "2027-01-31", None)
    lenkung.setze(speicher, EVA, "datei", ["Personal/urlaub.txt"], freigabe="erteilen", jetzt=T)
    assert (wartung.freigegeben_von, wartung.pruefdatum) == (None, None)
    b = bericht.erstelle(speicher, jetzt=T)
    ordner = {o.pfad: o for o in b.ordner}
    assert ordner["Personal"].freigegeben_von == "eva" and ordner["Personal"].pruefdatum == "2027-01-31"
    assert ordner["Personal"].lenkung_von is None
    assert ordner["Personal/Akten"].freigegeben_von == "eva"  # geerbt vom Ordner darüber
    assert ordner["Personal/Akten"].lenkung_von == "Personal"
    assert ordner["Technik"].freigegeben_von is None
    k = bericht.kennzahlen(b)
    assert (k["freigegeben"], k["mit_pruefdatum"], k["pruefung_faellig"]) == (2, 2, 0)


def test_hinweise_pruefung_faellig_und_datei_geaendert(speicher, firma):
    einstufung.setze(speicher, EVA, "datei", ["Technik/wartung.txt", "Personal/urlaub.txt"], "intern", jetzt=T)
    lenkung.setze(speicher, EVA, "datei", ["Technik/wartung.txt"], freigabe="erteilen", pruefdatum="2026-07-01", jetzt=T)
    assert zeilen(speicher)["Technik/wartung.txt"].abweichung is None
    b = bericht.erstelle(speicher, jetzt=SPAETER)
    wartung = next(d for d in b.dokumente if d.pfad == "Technik/wartung.txt")
    assert "Prüfung fällig seit 01.07.2026" in wartung.abweichung
    k = bericht.kennzahlen(b)
    assert (k["freigegeben"], k["bestaetigt_ohne_freigabe"], k["pruefung_faellig"]) == (1, 1, 1)
    # Die Datei ändert sich nach der Freigabe.
    (firma / "Technik" / "wartung.txt").write_text("Wartungsplan neu\n" + TEXT, encoding="utf-8")
    indexiere(firma, speicher, HashEinbetter(), mit_ocr=False)
    analyse.analysiere(speicher)
    assert "Datei seit der Freigabe geändert" in zeilen(speicher)["Technik/wartung.txt"].abweichung
    # Eine neue Freigabe gilt für den neuen Stand.
    lenkung.setze(speicher, EVA, "datei", ["Technik/wartung.txt"], freigabe="erteilen", jetzt=T + 60)
    assert "seit der Freigabe geändert" not in (zeilen(speicher)["Technik/wartung.txt"].abweichung or "")


def test_ungueltige_angaben_schreiben_nichts(speicher):
    faelle = [
        dict(ziel="datei", pfade=["Technik/wartung.txt"]),                                # nichts anzugeben
        dict(ziel="datei", pfade=["Technik/wartung.txt"], freigabe="vielleicht"),
        dict(ziel="datei", pfade=["Technik/wartung.txt"], pruefdatum="bald"),
        dict(ziel="mappe", pfade=["Technik"], freigabe="erteilen"),
        dict(ziel="datei", pfade=[], freigabe="erteilen"),
        dict(ziel="datei", pfade=["Technik/wartung.txt", "fehlt.txt"], freigabe="erteilen"),  # alles oder nichts
        dict(ziel="ordner", pfade=["Technik/wartung.txt"], freigabe="erteilen"),
    ]
    for fall in faelle:
        ziel, pfade = fall.pop("ziel"), fall.pop("pfade")
        with pytest.raises(lenkung.LenkungsFehler):
            lenkung.setze(speicher, EVA, ziel, pfade, **fall)
    assert speicher.lenkungen() == [] and speicher.lenkungsverlauf() == []
    # Zurücknehmen, wo nichts ist, schreibt auch nichts.
    assert lenkung.setze(speicher, EVA, "datei", ["Technik/wartung.txt"], freigabe="zuruecknehmen") == 0


def test_bericht_zeigt_freigabe_und_pruefdatum_in_allen_formaten(speicher):
    lenkung.setze(speicher, EVA, "datei", ["Technik/wartung.txt"], freigabe="erteilen", pruefdatum="2026-12-31",
                  anmerkung="=SUMME(A1)", jetzt=T)
    b = bericht.erstelle(speicher, jetzt=T)
    tabelle = list(csv.reader(io.StringIO(bericht.als_csv(b).lstrip("﻿")), delimiter=";"))
    kopf = tabelle[0]
    zeile = dict(zip(kopf, next(z for z in tabelle if z[0] == "Technik/wartung.txt")))
    assert zeile["Freigegeben von"] == "eva" and zeile["Prüfdatum"] == "31.12.2026"
    assert zeile["Freigegeben am"].startswith("01.06.2026") and zeile["Eingelesen aus"] == ""
    md = bericht.als_markdown(b)
    assert "## Verlauf von Freigabe und Prüfdatum" in md and "Stufe bestätigt, aber nicht freigegeben" in md
    seite = bericht.als_html(b)
    assert "Verlauf von Freigabe und Prüfdatum" in seite and "31.12.2026" in seite

    import openpyxl
    mappe = openpyxl.load_workbook(io.BytesIO(bericht.als_xlsx(b)))
    blatt = [[z.value for z in reihe] for reihe in mappe["Verlauf Freigabe"].iter_rows()]
    kopfzeile = next(i for i, reihe in enumerate(blatt) if reihe and reihe[0] == "Zeit")
    eintrag = dict(zip(blatt[kopfzeile], blatt[kopfzeile + 1]))
    assert eintrag["Pfad"] == "Technik/wartung.txt" and eintrag["Freigegeben von"] == "eva"
    assert not str(eintrag["Anmerkung"]).startswith("=")  # keine Formel aus einer Anmerkung


# --- Einlesen aus einer anderen Quelle -------------------------------------------
def schreibe(tmp_path: Path, text: str, name: str = "export.csv") -> Path:
    datei = tmp_path / name
    datei.write_text(text, encoding="utf-8")
    return datei


def test_import_uebernimmt_stufe_freigabe_und_pruefdatum(speicher, tmp_path):
    datei = schreibe(tmp_path, (
        "Pfad;Vertraulichkeit;Freigegeben_von;Freigegeben_am;Pruefdatum;Abteilung\n"
        "Technik\\wartung.txt;Vertraulich;Frau Huber;15.03.2026;15.03.2027;Technik\n"
        "Personal;streng vertraulich;;;2027-01-31;Personal\n"
        "Personal/urlaub.txt;;;02.04.2026;;\n"
        ";;;;;\n"))
    e = lenkung.importiere(speicher, EVA, datei, "QM-Handbuch", jetzt=T)
    assert e == {"zeilen": 3, "einstufungen": 2, "lenkungen": 3, "fehler": [],
                 "nicht_verwendete_spalten": ["abteilung"]}
    z = zeilen(speicher)
    wartung = z["Technik/wartung.txt"]
    assert wartung.stufe == "vertraulich" and wartung.herkunft == "QM-Handbuch"
    assert wartung.freigegeben_von == "Frau Huber" and wartung.pruefdatum == "2027-03-15"
    assert datetime.fromtimestamp(wartung.freigegeben_am).date().isoformat() == "2026-03-15"
    akt = z["Personal/Akten/akt.txt"]  # erbt vom eingelesenen Ordner
    assert akt.stufe == "streng_vertraulich" and akt.pruefdatum == "2027-01-31" and akt.freigegeben_von is None
    assert akt.herkunft == "QM-Handbuch"
    urlaub = z["Personal/urlaub.txt"]  # Datum ohne Namen: die Quelle steht als Freigebende
    assert urlaub.freigegeben_von == "QM-Handbuch" and urlaub.pruefdatum == "2027-01-31"  # Datum vom Ordner
    assert {x.herkunft for x in speicher.einstufungsverlauf()} == {"QM-Handbuch"}
    assert {l.von for l in speicher.lenkungsverlauf()} == {"eva"}  # wer eingelesen hat

    # Dieselbe Datei noch einmal: nichts Neues.
    e = lenkung.importiere(speicher, EVA, datei, "QM-Handbuch", jetzt=T + 3600)
    assert (e["einstufungen"], e["lenkungen"], e["fehler"]) == (0, 0, [])
    assert len(speicher.lenkungsverlauf()) == 3 and len(speicher.einstufungsverlauf()) == 2
    csv_text = bericht.als_csv(bericht.erstelle(speicher, jetzt=T))
    assert "QM-Handbuch" in csv_text


def test_import_meldet_fehlerhafte_zeilen_und_uebernimmt_den_rest(speicher, tmp_path):
    datei = schreibe(tmp_path, (
        "pfad,vertraulichkeit,freigegeben_von,pruefdatum\n"
        "fehlt.txt,intern,,\n"
        "Technik/wartung.txt,geheim,,\n"
        "Personal/urlaub.txt,intern,Herr Berger,bald\n"
        "Technik/wartung.txt,intern,Herr Berger,2027-05-01\n"))
    e = lenkung.importiere(speicher, EVA, datei, "Altliste", nur_pruefen=True)
    assert (e["zeilen"], e["einstufungen"], e["lenkungen"], len(e["fehler"])) == (4, 1, 1, 3)
    assert speicher.lenkungen() == [] and speicher.einstufungsverlauf() == []  # nur geprüft
    e = lenkung.importiere(speicher, EVA, datei, "Altliste", jetzt=T)
    assert [f["zeile"] for f in e["fehler"]] == [2, 3, 4]
    assert "nicht im Index" in e["fehler"][0]["fehler"] and "geheim" in e["fehler"][1]["fehler"]
    assert "kein Datum" in e["fehler"][2]["fehler"]
    z = zeilen(speicher)
    assert z["Technik/wartung.txt"].freigegeben_von == "Herr Berger"
    assert z["Personal/urlaub.txt"].stufe is None and z["Personal/urlaub.txt"].freigegeben_von is None


def test_import_braucht_quelle_und_kopfzeile(speicher, tmp_path):
    gut = schreibe(tmp_path, "pfad;pruefdatum\nTechnik;2027-01-01\n")
    for quelle in ("", "  ", "docnode"):
        with pytest.raises(lenkung.LenkungsFehler):
            lenkung.importiere(speicher, EVA, gut, quelle)
    with pytest.raises(lenkung.LenkungsFehler, match="pfad"):
        lenkung.importiere(speicher, EVA, schreibe(tmp_path, "datei;stufe\nx;y\n", "b.csv"), "Liste")
    with pytest.raises(lenkung.LenkungsFehler, match="nicht lesen"):
        lenkung.importiere(speicher, EVA, tmp_path / "fehlt.csv", "Liste")
    assert speicher.lenkungen() == []


def test_alter_index_bekommt_die_neuen_spalten(speicher, db):
    """Ein Index aus der Zeit vor Freigabe und Prüfdatum lässt sich weiter öffnen."""
    import sqlite3

    einstufung.setze(speicher, EVA, "datei", ["Technik/wartung.txt"], "intern", jetzt=T)
    speicher.schliessen()
    con = sqlite3.connect(db)
    con.execute("DROP TABLE lenkung")
    con.execute("ALTER TABLE einstufungen DROP COLUMN herkunft")
    con.commit()
    con.close()
    neu = Speicher(db)
    assert neu.lenkungen() == []
    assert [e.herkunft for e in neu.einstufungsverlauf()] == ["docnode"]
    assert lenkung.setze(neu, EVA, "datei", ["Technik/wartung.txt"], freigabe="erteilen") == 1


# --- Kommandozeile ----------------------------------------------------------------
def test_befehle_lenken_und_lenkung_import(speicher, db, tmp_path, capsys):
    speicher.schliessen()
    index = str(db)
    assert main(["lenken", "Technik/wartung.txt", "--freigeben", "--pruefdatum", "31.12.2027", "--db", index]) == 0
    assert "Vermerkt" in capsys.readouterr().out
    assert main(["lenken", "Technik/wartung.txt", "--pruefdatum", "2027-12-31", "--db", index]) == 0
    assert "Nichts geändert" in capsys.readouterr().out
    assert main(["lenken", "Personal", "--als-ordner", "--pruefdatum", "2027-01-31", "--db", index]) == 0
    assert main(["lenken", "Technik/wartung.txt", "--pruefdatum", "irgendwann", "--db", index]) == 2
    assert main(["lenken", "fehlt.txt", "--freigeben", "--db", index]) == 2
    assert main(["lenken", "Technik/wartung.txt", "--db", index]) == 2
    capsys.readouterr()
    assert main(["bericht", "--db", index, "--format", "csv"]) == 0
    tabelle = list(csv.reader(io.StringIO(capsys.readouterr().out.lstrip("﻿")), delimiter=";"))
    zeile = dict(zip(tabelle[0], next(z for z in tabelle if z[0] == "Technik/wartung.txt")))
    assert zeile["Freigegeben von"] and zeile["Prüfdatum"] == "31.12.2027"
    assert main(["lenken", "Technik/wartung.txt", "--freigabe-zuruecknehmen", "--pruefdatum", "-", "--db", index]) == 0

    datei = schreibe(tmp_path, "pfad;vertraulichkeit;freigegeben_von;pruefdatum\n"
                               "Technik/wartung.txt;intern;Frau Huber;01.02.2028\nfehlt.txt;intern;;\n")
    capsys.readouterr()
    assert main(["lenkung-import", str(datei), "--quelle", "QM-Handbuch", "--nur-pruefen", "--db", index]) == 1
    aus = capsys.readouterr()
    assert "würden übernommen" in aus.out and "Zeile 3" in aus.err
    assert main(["lenkung-import", str(datei), "--quelle", "QM-Handbuch", "--db", index]) == 1
    assert "2 Zeilen gelesen. 1 Stufen und 1 Angaben" in capsys.readouterr().out
    assert main(["lenkung-import", str(datei), "--quelle", "docnode", "--db", index]) == 2
    sp = Speicher(index)
    z = zeilen(sp)["Technik/wartung.txt"]
    assert (z.stufe, z.freigegeben_von, z.pruefdatum, z.herkunft) == ("intern", "Frau Huber", "2028-02-01", "QM-Handbuch")
