"""Öffnen mit dem Standardprogramm: richtiger Aufruf je Betriebssystem."""

from __future__ import annotations

from pathlib import Path

import pytest

from docnode import oeffnen


def test_befehl_je_betriebssystem():
    pfad = Path("/akten/Vertrag.pdf")
    assert oeffnen.befehl(pfad, "datei", "linux") == ["xdg-open", "/akten/Vertrag.pdf"]
    assert oeffnen.befehl(pfad, "ordner", "linux") == ["xdg-open", "/akten"]
    assert oeffnen.befehl(pfad, "datei", "darwin") == ["open", "/akten/Vertrag.pdf"]
    assert oeffnen.befehl(pfad, "ordner", "darwin") == ["open", "-R", "/akten/Vertrag.pdf"]
    assert oeffnen.befehl(pfad, "datei", "win32") is None
    assert oeffnen.befehl(pfad, "ordner", "win32") == ["explorer", f"/select,{pfad}"]
    with pytest.raises(ValueError):
        oeffnen.befehl(pfad, "loeschen", "linux")


def test_oeffne_startet_nur_das_programm(monkeypatch):
    aufrufe = []
    monkeypatch.setattr(oeffnen.subprocess, "Popen", lambda befehl, **kw: aufrufe.append(befehl))
    monkeypatch.setattr(oeffnen.sys, "platform", "linux")
    oeffnen.oeffne(Path("/akten/Vertrag.pdf"), "ordner")
    assert aufrufe == [["xdg-open", "/akten"]]
