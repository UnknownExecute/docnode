"""Abgleich zwischen Quellordner und Index ohne Prüfsummen."""

from __future__ import annotations

import os
from pathlib import Path

import pytest

from docnode import abgleich
from docnode.einlesen import durchlaufe
from docnode.pipeline import indexiere
from docnode.speicher import Bereich, Speicher
from docnode.typen import DateiEintrag


@pytest.fixture
def lage(korpus: Path, tmp_path: Path):
    speicher = Speicher(tmp_path / "index" / "i.db", einbetter_name="keiner", dimension=0)
    indexiere(korpus, Bereich(speicher, "k"), None, mit_ocr=False)
    return korpus, speicher


def befund(korpus, speicher):
    return abgleich.pruefe(korpus, speicher.eintraege_im_bereich("k/"), "k/")


def test_stand_sieht_dieselben_dateien_wie_das_einlesen(korpus: Path):
    (korpus / "~$sperre.docx").write_bytes(b"x")
    (korpus / "verweis.txt").symlink_to(korpus / "notiz.txt")
    stand = abgleich.stand_im_ordner(korpus)
    assert sorted(stand) == [i.rel_pfad for i in durchlaufe(korpus)]
    assert stand["notiz.txt"][0] == (korpus / "notiz.txt").stat().st_size


def test_fehlender_ordner_wird_gemeldet(tmp_path: Path):
    with pytest.raises(NotADirectoryError):
        abgleich.stand_im_ordner(tmp_path / "fehlt")


def test_unveraendert_braucht_keinen_lauf(lage):
    b = befund(*lage)
    assert not b.noetig and b.dateien == 5 and (b.neu, b.geaendert, b.entfernt) == (0, 0, 0)


def test_neu_geaendert_geloescht(lage):
    korpus, speicher = lage
    (korpus / "neu.txt").write_text("Neue Datei", encoding="utf-8")
    assert befund(korpus, speicher).neu == 1
    (korpus / "neu.txt").unlink()
    (korpus / "notiz.txt").write_text("Jetzt steht hier etwas Längeres.", encoding="utf-8")
    b = befund(korpus, speicher)
    assert b.noetig and (b.neu, b.geaendert, b.entfernt) == (0, 1, 0)
    (korpus / "preise.xlsx").unlink()
    b = befund(korpus, speicher)
    assert (b.neu, b.geaendert, b.entfernt) == (0, 1, 1) and b.dateien == 4


def test_nur_das_datum_geaendert_zaehlt_als_geaendert(lage):
    korpus, speicher = lage
    os.utime(korpus / "notiz.txt", (1_600_000_000, 1_600_000_000))
    assert befund(korpus, speicher).geaendert == 1


def test_nicht_unterstuetzte_und_versteckte_dateien_loesen_nichts_aus(lage):
    korpus, speicher = lage
    (korpus / "bild.gif").write_bytes(b"GIF")
    (korpus / ".versteckt" / "noch_eine.txt").write_text("x")
    assert not befund(korpus, speicher).noetig


def test_datei_mit_fehler_loest_nicht_dauernd_einen_lauf_aus():
    stand = {"kaputt.pdf": (10, 5.0)}
    fehlerhaft = [DateiEintrag("k/kaputt.pdf", 10, 5.0, 0, "text", "Text: kaputt")]
    assert not abgleich.vergleiche(stand, fehlerhaft, "k/").noetig
    assert abgleich.vergleiche({"kaputt.pdf": (11, 6.0)}, fehlerhaft, "k/").geaendert == 1
