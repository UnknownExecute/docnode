"""Lebenszeichen für die Zustandsprüfung des Containers."""

from __future__ import annotations

import json
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

import pytest

from docnode import lebenszeichen
from docnode.typen import Serverangaben


@pytest.fixture
def ersatzdienst():
    antwort = {"firmenbetrieb": True, "angemeldet": False}

    class Antworter(BaseHTTPRequestHandler):
        def do_GET(self):  # noqa: N802
            daten = json.dumps(antwort).encode()
            self.send_response(200 if self.path == "/api/ich" else 404)
            self.send_header("Content-Length", str(len(daten)))
            self.end_headers()
            self.wfile.write(daten)

        def log_message(self, *args):
            pass

    server = HTTPServer(("127.0.0.1", 0), Antworter)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield server.server_address[1], antwort
    server.shutdown()
    server.server_close()


def test_adresse_bleibt_auf_dem_eigenen_rechner():
    assert lebenszeichen.adresse(Serverangaben(adresse="0.0.0.0", port=9000, verwalter=("v",))) \
        == "http://127.0.0.1:9000/api/ich"
    mit_tls = Serverangaben(port=8443, tls_zertifikat="a.pem", tls_schluessel="a.key", verwalter=("v",))
    assert lebenszeichen.adresse(mit_tls) == "https://127.0.0.1:8443/api/ich"


def test_lebt_nur_wenn_der_firmenbetrieb_antwortet(ersatzdienst, monkeypatch):
    port, antwort = ersatzdienst
    monkeypatch.setenv("http_proxy", "http://127.0.0.1:1")      # ein Proxy wird nicht benutzt
    angaben = Serverangaben(port=port, verwalter=("v",))
    assert lebenszeichen.lebt(angaben)
    antwort["firmenbetrieb"] = False                             # Einzelplatz auf demselben Port zählt nicht
    assert not lebenszeichen.lebt(angaben)


def test_befehl(ersatzdienst, tmp_path: Path, capsys):
    port, _ = ersatzdienst
    datei = tmp_path / "docnode.toml"
    datei.write_text(f'[server]\nport = {port}\nverwalter = ["v"]\n', encoding="utf-8")
    assert lebenszeichen.main([str(datei)]) == 0
    datei.write_text('[server]\nport = 1\nverwalter = ["v"]\n', encoding="utf-8")
    assert lebenszeichen.main([str(datei)]) == 1 and "antwortet nicht" in capsys.readouterr().err
    assert lebenszeichen.main([str(tmp_path / "fehlt.toml")]) == 2
    assert lebenszeichen.main([]) == 2
