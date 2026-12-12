"""Rechteprüfung gegen eine echte Samba-Domäne (nur, wenn die Testumgebung aus
`werkzeuge/rechtetest/umgebung_aufbauen.sh` auf diesem Rechner läuft)."""

from __future__ import annotations

import socket
import sys
from pathlib import Path

import pytest

WERKZEUG = Path(__file__).resolve().parent.parent / "werkzeuge" / "rechtetest"


def _umgebung_laeuft() -> bool:
    if not Path("/srv/rechtetest/daten").is_dir():
        return False
    try:
        socket.create_connection(("127.0.0.1", 445), timeout=1).close()
    except OSError:
        return False
    return True


pytest.importorskip("smbprotocol")
pytest.importorskip("ldap3")
pytest.importorskip("impacket")
pytestmark = pytest.mark.skipif(not _umgebung_laeuft(), reason="Samba-Testumgebung läuft nicht")


def test_vorhersage_stimmt_mit_dem_server_ueberein(tmp_path: Path, monkeypatch, capsys):
    """Der ganze Rechtetest: Keine Abweichung zwischen Vorhersage und Server, die strenge
    Prüfung zeigt nie mehr als der Server, kein Suchtreffer ohne Leserecht."""
    monkeypatch.syspath_prepend(str(WERKZEUG))
    sys.modules.pop("rechtetest", None)
    import rechtetest

    bericht = tmp_path / "bericht.md"
    monkeypatch.setattr(sys, "argv", ["rechtetest", "--bericht", str(bericht)])
    assert rechtetest.main() == 0
    text = bericht.read_text(encoding="utf-8")
    assert "(Windows-Regel, `streng=False`): **0**" in text
    assert "nicht geöffnet hätte: **0**" in text
