"""Dateiüberwachung: meldet Änderungen, schreibt nie selbst."""

from __future__ import annotations

import threading
import time
from pathlib import Path

import pytest

from docnode.waechter import Waechter

pytest.importorskip("watchdog")


def warte_auf(bedingung, sekunden: float = 15.0) -> bool:
    ende = time.monotonic() + sekunden
    while time.monotonic() < ende:
        if bedingung():
            return True
        time.sleep(0.05)
    return bedingung()


@pytest.fixture
def lage(tmp_path: Path):
    meldungen: list[str] = []
    waechter = Waechter(meldungen.append, entprellen=0.3)
    ordner = tmp_path / "quelle"
    (ordner / "unter").mkdir(parents=True)
    yield waechter, ordner, meldungen
    waechter.stoppe()


def test_neue_datei_loest_eine_meldung_aus(lage):
    waechter, ordner, meldungen = lage
    assert waechter.beobachte("q", ordner) and waechter.ueberwacht("q")
    time.sleep(0.2)
    for nummer in range(5):  # viele Änderungen kurz hintereinander: eine Meldung
        (ordner / "unter" / f"neu{nummer}.txt").write_text("x")
    assert warte_auf(lambda: meldungen == ["q"])
    time.sleep(0.8)
    assert meldungen == ["q"]


def test_aendern_und_loeschen_werden_gemeldet(lage):
    waechter, ordner, meldungen = lage
    datei = ordner / "a.txt"
    datei.write_text("eins")
    waechter.beobachte("q", ordner)
    time.sleep(0.2)
    datei.write_text("zwei")
    assert warte_auf(lambda: len(meldungen) == 1)
    datei.unlink()
    assert warte_auf(lambda: len(meldungen) == 2)


def test_lesen_ist_keine_aenderung(lage):
    waechter, ordner, meldungen = lage
    datei = ordner / "a.txt"
    datei.write_text("eins")
    waechter.beobachte("q", ordner)
    time.sleep(0.2)
    with open(datei, "rb") as f:
        f.read()
    list(ordner.iterdir())
    time.sleep(1.0)
    assert meldungen == []


def test_beenden_und_stoppen(lage):
    waechter, ordner, meldungen = lage
    waechter.beobachte("q", ordner)
    waechter.beende("q")
    assert not waechter.ueberwacht("q")
    (ordner / "neu.txt").write_text("x")
    time.sleep(1.0)
    assert meldungen == []
    waechter.stoppe()
    assert waechter.beobachte("q", ordner) is False


def test_fehlender_ordner_startet_keine_ueberwachung(lage, tmp_path: Path):
    waechter, _, _ = lage
    assert waechter.beobachte("x", tmp_path / "gibt_es_nicht") is False
    assert not waechter.ueberwacht("x")


def test_waechter_schreibt_nichts_in_den_ordner(lage):
    waechter, ordner, _ = lage
    (ordner / "a.txt").write_text("x")
    vorher = sorted(p.name for p in ordner.rglob("*"))
    waechter.beobachte("q", ordner)
    time.sleep(0.5)
    assert sorted(p.name for p in ordner.rglob("*")) == vorher
    assert threading.active_count() >= 1
