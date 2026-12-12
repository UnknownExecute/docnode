"""Ordnerwahl: nur Ordnernamen, keine Dateien."""

from __future__ import annotations

from pathlib import Path

import pytest

from docnode import verzeichnisse
from docnode.verzeichnisse import VerzeichnisFehler


@pytest.fixture
def baum(tmp_path: Path) -> Path:
    for name in ("Zeta", "alpha", ".versteckt", "Beta/innen"):
        (tmp_path / name).mkdir(parents=True)
    (tmp_path / "datei.txt").write_text("geheim")
    return tmp_path


def test_liste_zeigt_nur_sichtbare_ordner_sortiert(baum: Path):
    antwort = verzeichnisse.liste(str(baum))
    assert antwort["pfad"] == str(baum.resolve()) and antwort["eltern"] == str(baum.resolve().parent)
    assert [e["name"] for e in antwort["eintraege"]] == ["alpha", "Beta", "Zeta"]
    assert antwort["eintraege"][1]["pfad"] == str(baum.resolve() / "Beta")
    assert antwort["start"] == verzeichnisse.startorte()


def test_startansicht(monkeypatch, baum: Path):
    (baum / "Documents").mkdir()
    monkeypatch.setattr(Path, "home", lambda: baum)
    antwort = verzeichnisse.liste(None)
    assert antwort["pfad"] is None and antwort["eltern"] is None
    assert antwort["eintraege"] == antwort["start"]
    namen = [e["name"] for e in antwort["start"]]
    assert namen[:2] == ["Persönlicher Ordner", "Dokumente"]
    assert str(verzeichnisse.laufwerke()[0]) in namen
    assert verzeichnisse.liste("  ")["pfad"] is None


def test_wurzel_hat_keine_eltern():
    wurzel = verzeichnisse.laufwerke()[0]
    assert verzeichnisse.liste(str(wurzel))["eltern"] is None


@pytest.mark.parametrize("pfad", ["relativ", "/gibt/es/wirklich/nicht"])
def test_ungueltige_pfade(pfad):
    with pytest.raises(VerzeichnisFehler):
        verzeichnisse.liste(pfad)


def test_datei_ist_kein_ordner(baum: Path):
    with pytest.raises(VerzeichnisFehler, match="kein Ordner"):
        verzeichnisse.liste(str(baum / "datei.txt"))
