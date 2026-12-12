"""Speicher für den Dienst: Bereiche je Quellordner in einem Index."""

from __future__ import annotations

import threading
from pathlib import Path

import pytest

from docnode.einbettung import HashEinbetter
from docnode.pipeline import indexiere
from docnode.speicher import Bereich, Speicher
from docnode.suche import suche_dokumente


@pytest.fixture
def zwei_ordner(tmp_path: Path):
    a = tmp_path / "a"
    b = tmp_path / "b"
    a.mkdir()
    b.mkdir()
    (a / "heizung.txt").write_text("Der Heizkessel wird im Oktober getauscht.", encoding="utf-8")
    (a / "notiz.txt").write_text("Angebot für die Solaranlage ist verschickt.", encoding="utf-8")
    (b / "heizung.txt").write_text("Wartung der Lüftungsanlage im Frühjahr.", encoding="utf-8")
    einbetter = HashEinbetter()
    speicher = Speicher(tmp_path / "index" / "i.db", einbetter_name="hash", dimension=einbetter.dimension)
    indexiere(a, Bereich(speicher, "a"), einbetter, mit_ocr=False)
    indexiere(b, Bereich(speicher, "b"), einbetter, mit_ocr=False)
    return a, b, speicher, einbetter


def test_bereiche_teilen_sich_einen_index(zwei_ordner):
    _, _, speicher, einbetter = zwei_ordner
    assert speicher.alle_dateien() == ["a/heizung.txt", "a/notiz.txt", "b/heizung.txt"]
    assert speicher.zaehle_bereich("a/") == (2, 0) and speicher.zaehle_bereich("b/") == (1, 0)
    assert Bereich(speicher, "a").alle_dateien() == ["heizung.txt", "notiz.txt"]
    treffer = suche_dokumente(speicher, einbetter, "Lüftungsanlage Wartung", k=3)
    assert treffer[0].rel_pfad == "b/heizung.txt"


def test_loeschen_in_einem_bereich_laesst_den_anderen_in_ruhe(zwei_ordner):
    a, _, speicher, einbetter = zwei_ordner
    (a / "heizung.txt").unlink()
    bericht = indexiere(a, Bereich(speicher, "a"), einbetter, mit_ocr=False)
    assert bericht.dateien_entfernt == 1 and bericht.dateien_unveraendert == 1
    assert speicher.alle_dateien() == ["a/notiz.txt", "b/heizung.txt"]


def test_zweiter_lauf_ueberspringt_unveraendertes(zwei_ordner):
    a, _, speicher, einbetter = zwei_ordner
    bericht = indexiere(a, Bereich(speicher, "a"), einbetter, mit_ocr=False)
    assert bericht.dateien_neu == 0 and bericht.dateien_unveraendert == 2


def test_praefix_wird_woertlich_verglichen(tmp_path: Path):
    """Zeichen wie % und _ im Ordnernamen dürfen nicht als Platzhalter wirken."""
    speicher = Speicher(":memory:", einbetter_name="keiner", dimension=0)
    for kennung in ("a_b", "axb", "a%"):
        ordner = tmp_path / kennung
        ordner.mkdir()
        (ordner / "x.txt").write_text("Text", encoding="utf-8")
        indexiere(ordner, Bereich(speicher, kennung), None, mit_ocr=False)
    assert [e.rel_pfad for e in speicher.eintraege_im_bereich("a_b/")] == ["a_b/x.txt"]
    assert speicher.entferne_bereich("a%/") == 1
    assert speicher.alle_dateien() == ["a_b/x.txt", "axb/x.txt"]


def test_entferne_bereich_raeumt_alle_tabellen(zwei_ordner):
    _, _, speicher, _ = zwei_ordner
    assert speicher.entferne_bereich("a/") == 2
    assert speicher.alle_dateien() == ["b/heizung.txt"]
    n = speicher.db.execute("SELECT COUNT(*) FROM abschnitte").fetchone()[0]
    assert speicher.db.execute("SELECT COUNT(*) FROM vektoren").fetchone()[0] == n == 1
    assert speicher.db.execute("SELECT COUNT(*) FROM volltext").fetchone()[0] == 1


def test_eintraege_und_abschnitte(zwei_ordner):
    a, _, speicher, _ = zwei_ordner
    eintraege = speicher.datei_eintraege(["a/heizung.txt", "gibt/es/nicht.txt"])
    assert list(eintraege) == ["a/heizung.txt"]
    e = eintraege["a/heizung.txt"]
    assert e.groesse == (a / "heizung.txt").stat().st_size and e.seiten == 1
    assert e.quelle == "text" and e.fehler is None
    abschnitte = speicher.abschnitte_der_datei("a/heizung.txt", 1)
    assert [x.text for x in abschnitte] == ["Der Heizkessel wird im Oktober getauscht."]
    assert speicher.seite_des_abschnitts(abschnitte[0].id) == ("a/heizung.txt", 1)
    assert speicher.seite_des_abschnitts(99999) is None
    assert speicher.abschnitte_der_datei("a/heizung.txt", 7) == []


def test_setze_dateistand_aendert_nur_groesse_und_datum(zwei_ordner):
    _, _, speicher, _ = zwei_ordner
    vorher = speicher.abschnitte_der_datei("a/notiz.txt")
    assert speicher.setze_dateistand("a/", {"notiz.txt": (5, 123.0), "fremd.txt": (1, 1.0)}) == 1
    e = speicher.datei_eintraege(["a/notiz.txt"])["a/notiz.txt"]
    assert (e.groesse, e.geaendert) == (5, 123.0)
    assert speicher.abschnitte_der_datei("a/notiz.txt") == vorher
    assert speicher.setze_dateistand("a/", {"notiz.txt": (5, 123.0)}) == 0


def test_ungueltige_kennung(tmp_path: Path):
    speicher = Speicher(":memory:", einbetter_name="keiner", dimension=0)
    for kennung in ("", "a/b"):
        with pytest.raises(ValueError):
            Bereich(speicher, kennung)


def test_bereich_reicht_anderes_durch(zwei_ordner):
    _, _, speicher, _ = zwei_ordner
    bereich = Bereich(speicher, "a")
    assert bereich.pfad == speicher.pfad and bereich.dimension == speicher.dimension
    bereich.setze_meta("probe", "1")
    assert speicher.meta("probe") == "1"


def test_lesen_waehrend_ein_anderer_schreibt(tmp_path: Path):
    """WAL: Eine zweite Verbindung liest, auch aus einem anderen Thread."""
    pfad = tmp_path / "i.db"
    schreiber = Speicher(pfad, einbetter_name="keiner", dimension=0)
    assert schreiber.db.execute("PRAGMA journal_mode").fetchone()[0] == "wal"
    leser = Speicher(pfad, mehrere_threads=True)
    ordner = tmp_path / "q"
    ordner.mkdir()
    (ordner / "x.txt").write_text("Text", encoding="utf-8")
    indexiere(ordner, Bereich(schreiber, "q"), None, mit_ocr=False)
    ergebnis = []
    faden = threading.Thread(target=lambda: ergebnis.append(leser.alle_dateien()))
    faden.start()
    faden.join()
    assert ergebnis == [["q/x.txt"]]
