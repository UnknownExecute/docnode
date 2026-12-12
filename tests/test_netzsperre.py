"""Netzsperre: nach außen zu, auf dem eigenen Rechner offen."""

from __future__ import annotations

import os
import socket

import pytest

from docnode import netzsperre


@pytest.fixture
def gesperrt():
    netzsperre.sperren()
    yield
    netzsperre.freigeben()


@pytest.mark.parametrize("adresse", [("127.0.0.1", 80), ("127.8.9.1", 1), ("localhost", 80),
                                      ("LOCALHOST", 80)])
def test_loopback_ist_lokal_v4(adresse):
    assert netzsperre.ist_lokal(socket.AF_INET, adresse)


def test_loopback_ist_lokal_v6():
    assert netzsperre.ist_lokal(socket.AF_INET6, ("::1", 80, 0, 0))
    assert netzsperre.ist_lokal(socket.AF_INET6, ("::ffff:127.0.0.1", 80, 0, 0))


@pytest.mark.parametrize("adresse", [("192.0.2.1", 443), ("10.0.0.5", 80), ("0.0.0.0", 80),
                                      ("example.org", 443), ("127.0.0.1.example.org", 80),
                                      ("localhost.example.org", 80), ("169.254.1.1", 80), None, ()])
def test_alles_andere_ist_nicht_lokal(adresse):
    assert not netzsperre.ist_lokal(socket.AF_INET, adresse)
    assert not netzsperre.ist_lokal(socket.AF_INET6, ("2001:db8::1", 80, 0, 0))


def test_verbindung_zum_eigenen_rechner_bleibt_erlaubt(gesperrt):
    lauscher = socket.socket()
    lauscher.bind(("127.0.0.1", 0))
    lauscher.listen(1)
    try:
        with socket.create_connection(lauscher.getsockname(), timeout=2):
            pass
    finally:
        lauscher.close()


def test_verbindung_nach_aussen_bleibt_gesperrt(gesperrt):
    with pytest.raises(netzsperre.NetzwerkGesperrt):
        socket.create_connection(("192.0.2.1", 443), timeout=0.2)
    s = socket.socket()
    try:
        with pytest.raises(netzsperre.NetzwerkGesperrt):
            s.connect_ex(("192.0.2.1", 443))
    finally:
        s.close()


def test_proxy_angaben_verschwinden_waehrend_der_sperre(monkeypatch):
    monkeypatch.setenv("HTTPS_PROXY", "http://127.0.0.1:9")
    monkeypatch.setenv("http_proxy", "http://127.0.0.1:9")
    netzsperre.sperren()
    try:
        assert "HTTPS_PROXY" not in os.environ and "http_proxy" not in os.environ
        assert os.environ["HF_HUB_OFFLINE"] == "1"
    finally:
        netzsperre.freigeben()
    assert os.environ["HTTPS_PROXY"] == "http://127.0.0.1:9"
    assert os.environ["http_proxy"] == "http://127.0.0.1:9"


def test_proxy_nur_fuer_hilfsprozess_mit_netz(monkeypatch):
    import sys

    from docnode import ocr

    monkeypatch.setenv("HTTPS_PROXY", "http://127.0.0.1:3128")
    befehl = [sys.executable, "-c", "import os; print(os.environ.get('HTTPS_PROXY', '-'))"]
    netzsperre.sperren()
    try:
        assert netzsperre.gemerkte_proxys()["HTTPS_PROXY"] == "http://127.0.0.1:3128"
        assert ocr._starte(befehl, 30).stdout.decode().strip() == "-"
        assert ocr._starte(befehl, 30, mit_netz=True).stdout.decode().strip() == "http://127.0.0.1:3128"
    finally:
        netzsperre.freigeben()


def test_ausnahme_nur_fuer_eingetragene_server_und_ports():
    """Der Hilfsprozess des Rechteabgleichs erreicht nur die genannten Adressen."""
    import socket

    try:
        netzsperre.sperren({"192.0.2.10": {445}})
        assert netzsperre._ist_erlaubt(socket.AF_INET, ("192.0.2.10", 445))
        assert not netzsperre._ist_erlaubt(socket.AF_INET, ("192.0.2.10", 80))      # anderer Port
        assert not netzsperre._ist_erlaubt(socket.AF_INET, ("192.0.2.11", 445))     # anderer Rechner
        assert not netzsperre._ist_erlaubt(socket.AF_INET, ("fs1.firma.test", 445))  # Name statt Adresse
        assert netzsperre._ist_erlaubt(socket.AF_INET6, ("::ffff:192.0.2.10", 445, 0, 0))
        assert netzsperre._ist_erlaubt(socket.AF_INET, ("127.0.0.1", 9))
        with pytest.raises(netzsperre.NetzwerkGesperrt):
            socket.socket(socket.AF_INET, socket.SOCK_STREAM).connect(("192.0.2.11", 445))
        netzsperre.sperren()  # ohne Angabe gilt wieder die volle Sperre
        assert not netzsperre._ist_erlaubt(socket.AF_INET, ("192.0.2.10", 445))
    finally:
        netzsperre.freigeben()


def test_loese_auf_uebersetzt_namen_in_adressen():
    adressen = netzsperre.loese_auf({"localhost": {445}, "127.0.0.1": {636}, "gibt.es.nicht.invalid": {1}})
    assert adressen["127.0.0.1"] == {445, 636}
    assert all(ip in ("127.0.0.1", "::1") for ip in adressen)
