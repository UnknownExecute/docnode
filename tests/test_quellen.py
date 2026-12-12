"""Liste der Quellordner."""

from __future__ import annotations

from pathlib import Path

import pytest

from docnode import quellen
from docnode.pipeline import indexiere
from docnode.quellen import QuellenFehler
from docnode.speicher import Bereich, Speicher


@pytest.fixture
def speicher(tmp_path: Path):
    return Speicher(tmp_path / "index" / "i.db", einbetter_name="keiner", dimension=0)


def test_hinzufuegen_und_lesen(speicher, tmp_path: Path):
    ordner = tmp_path / "Verträge"
    ordner.mkdir()
    neu = quellen.fuege_hinzu(speicher, str(ordner))
    assert neu.kennung == "Verträge" and neu.pfad == str(ordner.resolve())
    assert quellen.lies(speicher) == [neu]
    assert quellen.lies(Speicher(speicher.pfad)) == [neu]  # steht im Index, übersteht Neustart


def test_gleiche_namen_bekommen_eigene_kennung(speicher, tmp_path: Path):
    for eltern in ("x", "y", "z"):
        (tmp_path / eltern / "Dokumente").mkdir(parents=True)
    kennungen = [quellen.fuege_hinzu(speicher, tmp_path / e / "Dokumente").kennung for e in "xyz"]
    assert kennungen == ["Dokumente", "Dokumente-2", "Dokumente-3"]


def test_bilde_kennung_ohne_ordnernamen():
    assert "/" not in quellen.bilde_kennung(Path("/"), set())
    assert quellen.bilde_kennung(Path("/a/Akten"), {"akten"}) == "Akten-2"


def test_abgelehnte_ordner(speicher, tmp_path: Path):
    ordner = tmp_path / "akten"
    (ordner / "innen").mkdir(parents=True)
    datei = tmp_path / "datei.txt"
    datei.write_text("x")
    quellen.fuege_hinzu(speicher, ordner)
    faelle = {
        "": "Ordner angeben",
        "relativ/pfad": "vollständigen Pfad",
        str(tmp_path / "fehlt"): "kein Ordner",
        str(datei): "kein Ordner",
        str(ordner): "schon enthalten",
        str(ordner / "innen"): "liegt in",
        str(tmp_path): "enthält",
    }
    for pfad, erwartet in faelle.items():
        with pytest.raises(QuellenFehler, match=erwartet):
            quellen.fuege_hinzu(speicher, pfad)
    assert len(quellen.lies(speicher)) == 1


def test_index_und_modelle_duerfen_nicht_im_quellordner_liegen(tmp_path: Path):
    ordner = tmp_path / "akten"
    (ordner / "index").mkdir(parents=True)
    (ordner / "modelle").mkdir()
    innen = Speicher(ordner / "index" / "i.db", einbetter_name="keiner", dimension=0)
    with pytest.raises(QuellenFehler, match="Quellordner"):
        quellen.fuege_hinzu(innen, ordner)
    aussen = Speicher(tmp_path / "i.db", einbetter_name="keiner", dimension=0)
    with pytest.raises(QuellenFehler, match="Quellordner"):
        quellen.fuege_hinzu(aussen, ordner, ordner / "modelle")
    assert quellen.lies(aussen) == []


def test_entfernen_loescht_auch_die_dateien_aus_dem_index(speicher, tmp_path: Path):
    for name in ("a", "b"):
        (tmp_path / name).mkdir()
        (tmp_path / name / "x.txt").write_text("Text", encoding="utf-8")
        ordner = quellen.fuege_hinzu(speicher, tmp_path / name)
        indexiere(Path(ordner.pfad), Bereich(speicher, ordner.kennung), None, mit_ocr=False)
    assert quellen.entferne(speicher, "a").kennung == "a"
    assert [o.kennung for o in quellen.lies(speicher)] == ["b"]
    assert speicher.alle_dateien() == ["b/x.txt"]
    assert (tmp_path / "a" / "x.txt").exists()  # der Quellordner bleibt unberührt
    with pytest.raises(KeyError):
        quellen.entferne(speicher, "a")
