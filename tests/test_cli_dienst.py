"""Befehl `docnode dienst`: startet den Dienst hinter der Netzsperre."""

from __future__ import annotations

import socket
from pathlib import Path

import pytest

pytest.importorskip("uvicorn")

from docnode import netzsperre
from docnode.cli import main


def test_dienst_befehl_startet_gesperrt_und_nur_lokal(korpus: Path, tmp_path: Path, monkeypatch, capsys):
    import uvicorn

    gesehen = {}

    def lauf(app, **kw):
        gesehen.update(kw)
        with pytest.raises(netzsperre.NetzwerkGesperrt):
            socket.create_connection(("192.0.2.1", 443), timeout=0.2)
        from fastapi.testclient import TestClient

        with TestClient(app, base_url="http://127.0.0.1:8799") as client:
            gesehen["ordner"] = [o["kennung"] for o in client.get("/api/ordner").json()]

    monkeypatch.setattr(uvicorn, "run", lauf)
    db = str(tmp_path / "index" / "dienst.db")
    befehl = ["dienst", "--db", db, "--einbetter", "hash", "--ohne-ocr", "--kein-browser",
              "--port", "8799", "--ordner", str(korpus)]
    try:
        assert main(befehl) == 0
        assert gesehen["host"] == "127.0.0.1" and gesehen["port"] == 8799
        assert gesehen["ordner"] == ["korpus"]
        assert "http://127.0.0.1:8799" in capsys.readouterr().out
        assert main(befehl) == 0  # derselbe Ordner beim zweiten Start: kein Fehler
        assert main(befehl[:-1] + [str(korpus / "vertraege")]) == 2
        assert "liegt in" in capsys.readouterr().err
        assert main(["dienst", "--db", db, "--einbetter", "keiner", "--kein-browser"]) == 2
        assert "neue Indexdatei" in capsys.readouterr().err
    finally:
        netzsperre.freigeben()
