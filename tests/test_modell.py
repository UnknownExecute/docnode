"""Tests gegen das echte Modell BGE-M3. Überspringen sich, wenn es nicht lokal liegt
(`docnode modell-laden`)."""

from pathlib import Path

import numpy as np
import pytest

from docnode.einbettung import STANDARD_MODELLPFAD, BgeM3Einbetter

MODELLPFAD = Path(__file__).resolve().parents[1] / STANDARD_MODELLPFAD
pytestmark = [
    pytest.mark.modell,
    pytest.mark.skipif(not (MODELLPFAD / "config.json").exists(), reason="BGE-M3 liegt nicht lokal"),
]


@pytest.fixture(scope="module")
def einbetter() -> BgeM3Einbetter:
    return BgeM3Einbetter(MODELLPFAD)


def test_bge_m3_liefert_einheitsvektoren(einbetter):
    v = einbetter.einbetten(["Kündigungsfrist der Lagerhalle", "Rechnung über Kupferrohre"])
    assert v.shape == (2, 1024) and v.dtype == np.float32
    assert np.allclose(np.linalg.norm(v, axis=1), 1.0, atol=1e-4)
    assert einbetter.einbetten([]).shape == (0, 1024)


def test_bge_m3_erkennt_umschreibungen(einbetter):
    frage, passend, fremd = einbetter.einbetten([
        "Wie lange hängen wir noch am Provider für unsere Datenleitung?",
        "Der Internetvertrag mit dem Anbieter hat eine Mindestlaufzeit bis 31.12.2025.",
        "Die Fichtenbretter vom Sägewerk wurden am Montag geliefert.",
    ])
    assert frage @ passend > frage @ fremd + 0.1


def test_bge_m3_laeuft_mit_netzsperre(einbetter):
    from docnode import netzsperre

    netzsperre.sperren()
    try:
        assert einbetter.einbetten(["ohne Netz"]).shape == (1, 1024)
    finally:
        netzsperre.freigeben()
