"""Lesender Zugang für die Claude-Anbindung: Suche, Lesen, Rechte, Protokoll."""

from __future__ import annotations

import hashlib
import sqlite3
from pathlib import Path

import pytest
from conftest import schreibe_windows_rechte

from docnode.auskunft import Auskunft, KeinZugriff
from docnode.einbettung import HashEinbetter
from docnode.protokoll import Protokoll, standardpfad
from docnode.rechte import OrdnerFreigabe
from docnode.speicher import Speicher
from docnode.typen import Benutzer

ICH = Benutzer("dominik")


def pruefsumme(pfad: Path) -> str:
    return hashlib.sha256(pfad.read_bytes()).hexdigest()


@pytest.fixture
def auskunft(dienst_index: Path):
    a = Auskunft(dienst_index, einbetter=HashEinbetter(),
                 protokoll=Protokoll(standardpfad(dienst_index)))
    yield a
    a.schliessen()


def test_suche_liefert_fundstelle_mit_ganzem_text(auskunft: Auskunft):
    antwort = auskunft.suche(ICH, "Kündigungsfrist Lagerhalle")
    t = antwort["treffer"][0]
    assert t["pfad"] == "korpus/vertraege/Dokument1.docx" and t["name"] == "Dokument1.docx"
    assert "Die Kündigungsfrist beträgt sechs Monate" in t["text"]
    assert t["gefunden_ueber"]["volltext"] == 1 and antwort["hinweis"] is None
    assert len(t["geaendert"]) == 10 and t["seitenwort"] is None

    pdf = auskunft.suche(ICH, "Fichtenbretter Sägewerk", suchart="volltext")["treffer"][0]
    assert pdf["name"] == "rechnung_holz.pdf" and pdf["seite"] == 1 and pdf["seiten"] == 2
    assert pdf["seitenwort"] == "Seite"


def test_suche_je_abschnitt_liefert_mehrere_stellen_einer_datei(auskunft: Auskunft):
    je_dokument = auskunft.suche(ICH, "Wartung Lüftungsanlage", anzahl=5, suchart="volltext")
    assert [t["pfad"] for t in je_dokument["treffer"]].count("privat/handbuch.txt") == 1
    je_stelle = auskunft.suche(ICH, "Wartung Lüftungsanlage", anzahl=5, suchart="volltext",
                               je_dokument=False)
    assert [t["pfad"] for t in je_stelle["treffer"]].count("privat/handbuch.txt") > 1


def test_suche_prueft_eingaben(auskunft: Auskunft):
    with pytest.raises(ValueError):
        auskunft.suche(ICH, "   ")
    with pytest.raises(ValueError):
        auskunft.suche(ICH, "Miete", suchart="raten")
    assert len(auskunft.suche(ICH, "Euro", anzahl=1000)["treffer"]) <= 25
    assert len(auskunft.suche(ICH, "Euro", anzahl=0)["treffer"]) == 1


def test_index_und_quellordner_bleiben_unveraendert(dienst_index: Path, korpus: Path):
    vorher = pruefsumme(dienst_index)
    dateien = {p: pruefsumme(p) for p in korpus.rglob("*") if p.is_file()}
    a = Auskunft(dienst_index, einbetter=HashEinbetter())
    a.suche(ICH, "Kündigungsfrist")
    a.lies(ICH, "korpus/rechnung_holz.pdf")
    a.stand(ICH)
    a.schliessen()
    assert pruefsumme(dienst_index) == vorher
    assert {p: pruefsumme(p) for p in korpus.rglob("*") if p.is_file()} == dateien


def test_speicher_nur_lesend_laesst_kein_schreiben_zu(dienst_index: Path, tmp_path: Path):
    speicher = Speicher(dienst_index, nur_lesen=True)
    assert speicher.einbetter_name == "hash" and speicher.dimension
    with pytest.raises(sqlite3.OperationalError):
        speicher.setze_meta("x", "y")
    speicher.schliessen()
    with pytest.raises(FileNotFoundError):
        Speicher(tmp_path / "gibt_es_nicht.db", nur_lesen=True)
    assert not (tmp_path / "gibt_es_nicht.db").exists()


def test_lies_seitenweise(auskunft: Auskunft):
    ganz = auskunft.lies(ICH, "korpus/rechnung_holz.pdf")
    assert [s["seite"] for s in ganz["seiten"]] == [1, 2]
    assert "Fichtenbretter" in ganz["seiten"][0]["text"]
    assert ganz["seiten_gesamt"] == 2 and ganz["weiter_ab_abschnitt"] is None
    zwei = auskunft.lies(ICH, "korpus/rechnung_holz.pdf", seite=2)
    assert [s["seite"] for s in zwei["seiten"]] == [2]
    assert "Zahlbar binnen 14 Tagen" in zwei["seiten"][0]["text"]
    assert auskunft.lies(ICH, "korpus/rechnung_holz.pdf", seite=9)["seiten"] == []


def test_lies_langes_dokument_in_portionen(auskunft: Auskunft):
    teile, ab, runden = [], 0, 0
    while ab is not None:
        antwort = auskunft.lies(ICH, "privat/handbuch.txt", ab_abschnitt=ab, max_zeichen=3000)
        text = "\n".join(s["text"] for s in antwort["seiten"])
        assert 0 < len(text) <= 3000
        teile.append(text)
        ab = antwort["weiter_ab_abschnitt"]
        runden += 1
        assert runden < 50
    assert runden > 3
    alles = "\n".join(teile)
    for n in range(1, 41):
        assert f"Absatz {n}:" in alles


def test_freigabe_auf_einen_ordner(dienst_index: Path):
    a = Auskunft(dienst_index, einbetter=HashEinbetter(), rechte=OrdnerFreigabe(["korpus"]),
                 protokoll=Protokoll(standardpfad(dienst_index)))
    try:
        treffer = a.suche(ICH, "Gehaltsliste Sommer brutto")["treffer"]
        assert all(t["pfad"].startswith("korpus/") for t in treffer)
        assert all("4.100" not in t["text"] for t in treffer)
        with pytest.raises(KeinZugriff) as gesperrt:
            a.lies(ICH, "privat/gehalt.txt")
        with pytest.raises(KeinZugriff) as unbekannt:
            a.lies(ICH, "privat/gibt_es_nicht.txt")
        # Gesperrt und nicht vorhanden sind von außen nicht zu unterscheiden.
        assert str(gesperrt.value).replace("gehalt", "x") == str(unbekannt.value).replace("gibt_es_nicht", "x")
        assert [o["ordner"] for o in a.stand(ICH)["ordner"]] == ["korpus"]
        assert a.ordner_kennungen() == ["korpus", "privat"]
        abgelehnt = [z for z in Protokoll(standardpfad(dienst_index)).lies() if z.get("abgelehnt")]
        assert [z["dateien"] for z in abgelehnt] == [["privat/gehalt.txt"], ["privat/gibt_es_nicht.txt"]]
    finally:
        a.schliessen()


def test_jede_abfrage_gilt_fuer_ihren_benutzer(dienst_index: Path):
    """Die Schnittstelle für später: Zwei Benutzer, zwei Sichten auf denselben Index."""

    class NachBenutzer:
        def darf_lesen(self, benutzer: Benutzer, rel_pfad: str) -> bool:
            return "lohnbuero" in benutzer.gruppen or not rel_pfad.startswith("privat/")

    a = Auskunft(dienst_index, einbetter=HashEinbetter(), rechte=NachBenutzer(),
                 protokoll=Protokoll(standardpfad(dienst_index)))
    try:
        lohn = Benutzer("sommer", gruppen=("lohnbuero",), herkunft="domaene")
        lager = Benutzer("huber", herkunft="domaene")
        assert a.suche(lohn, "Gehaltsliste Sommer")["treffer"][0]["pfad"] == "privat/gehalt.txt"
        assert all(t["pfad"].startswith("korpus/") for t in a.suche(lager, "Gehaltsliste Sommer")["treffer"])
        assert a.lies(lohn, "privat/gehalt.txt")["seiten"]
        with pytest.raises(KeinZugriff):
            a.lies(lager, "privat/gehalt.txt")
        assert len(a.stand(lohn)["ordner"]) == 2 and len(a.stand(lager)["ordner"]) == 1
        assert {z["benutzer"] for z in Protokoll(standardpfad(dienst_index)).lies()} == {"sommer", "huber"}
    finally:
        a.schliessen()


def test_protokoll_nennt_dateien_aber_keinen_inhalt(auskunft: Auskunft, dienst_index: Path):
    auskunft.suche(ICH, "Kündigungsfrist Lagerhalle", anzahl=2)
    auskunft.lies(ICH, "korpus/notiz.txt")
    pfad = standardpfad(dienst_index)
    assert pfad.name == "dienst.claude-protokoll.jsonl" and pfad.parent == dienst_index.parent
    zeilen = Protokoll(pfad).lies()
    assert [z["werkzeug"] for z in zeilen] == ["dokumente_suchen", "dokument_lesen"]
    assert zeilen[0]["benutzer"] == "dominik" and zeilen[0]["frage"] == "Kündigungsfrist Lagerhalle"
    assert zeilen[0]["dateien"][0] == "korpus/vertraege/Dokument1.docx" and zeilen[0]["zeichen"] > 0
    assert zeilen[1]["dateien"] == ["korpus/notiz.txt"]
    roh = pfad.read_text(encoding="utf-8")
    assert "sechs Monate" not in roh and "Heizkessel" not in roh


def test_ohne_modell_nur_volltext_mit_hinweis(dienst_index: Path):
    a = Auskunft(dienst_index)  # nicht gestartet: Modell gilt als ladend
    try:
        antwort = a.suche(ICH, "Kündigungsfrist Lagerhalle")
        assert "Volltext" in antwort["hinweis"]
        assert antwort["treffer"][0]["pfad"] == "korpus/vertraege/Dokument1.docx"
        assert a.suche(ICH, "Kündigungsfrist", suchart="volltext")["hinweis"] is None
        assert a.stand(ICH)["modell"]["zustand"] == "laedt"
        a.starten()
        assert a.warte_auf_modell(30)
        assert a.stand(ICH)["modell"]["zustand"] == "bereit"
        assert a.suche(ICH, "Kündigungsfrist Lagerhalle")["hinweis"] is None
    finally:
        a.schliessen()


def test_index_der_kommandozeile_ohne_kennungen(korpus: Path, tmp_path: Path):
    from docnode.cli import main

    db = tmp_path / "index" / "cli.db"
    assert main(["indexieren", str(korpus), "--db", str(db), "--einbetter", "hash",
                 "--ohne-ocr", "--leise"]) == 0
    a = Auskunft(db, einbetter=HashEinbetter())
    try:
        assert a.suche(ICH, "Heizkessel Grünwald")["treffer"][0]["pfad"] == "notiz.txt"
        assert a.stand(ICH)["ordner"] == [{"ordner": "", "dateien": 5, "nicht_lesbar": 0}]
        assert a.lies(ICH, "notiz.txt")["seiten"]
    finally:
        a.schliessen()


# --- Windows-Rechte (Phase 3): dieselbe Auskunft, andere Rechteprüfung -------------

def test_zwei_konten_sehen_verschiedene_treffer(dienst_index: Path):
    from docnode.rechte import AclPruefung, verzeichnis_benutzer

    schreibe_windows_rechte(dienst_index)
    lesend = Speicher(dienst_index, nur_lesen=True, mehrere_threads=True)
    a = Auskunft(dienst_index, einbetter=HashEinbetter(), rechte=AclPruefung(lesend))
    try:
        clara, dora = (verzeichnis_benutzer(lesend, n) for n in ("clara", "dora"))
        frage = "Gehaltsliste Sommer brutto"
        assert a.suche(clara, frage)["treffer"][0]["pfad"] == "privat/gehalt.txt"
        bei_dora = [t["pfad"] for t in a.suche(dora, frage, anzahl=25)["treffer"]]
        assert bei_dora and "privat/gehalt.txt" not in bei_dora
        assert "Sommer" in a.lies(clara, "privat/gehalt.txt")["seiten"][0]["text"]
        with pytest.raises(KeinZugriff):
            a.lies(dora, "privat/gehalt.txt")
        # Der Stand zählt nur, was das Konto lesen darf.
        zahl = lambda antwort: {o["ordner"]: o["dateien"] for o in antwort["ordner"]}  # noqa: E731
        assert zahl(a.stand(clara))["privat"] == 2 and zahl(a.stand(dora))["privat"] == 1
        # Ein Konto, das der Index nicht kennt, sieht nichts.
        fremd = verzeichnis_benutzer(lesend, "fremd")
        assert a.suche(fremd, frage)["treffer"] == [] and a.stand(fremd)["ordner"] == []
    finally:
        a.schliessen()
        lesend.schliessen()
