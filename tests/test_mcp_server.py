"""Claude-Anbindung über MCP: Werkzeuge im selben Prozess und der Befehl `docnode mcp`
als echter Hilfsprozess über Standardein- und -ausgabe."""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import pytest

pytest.importorskip("mcp")
pytestmark = pytest.mark.mcp

import anyio
from mcp import Client, StdioServerParameters

from conftest import schreibe_windows_rechte

from docnode.auskunft import Auskunft
from docnode.cli import main
from docnode.einbettung import HashEinbetter
from docnode.mcp_server import erzeuge_server
from docnode.protokoll import Protokoll, standardpfad
from docnode.rechte import OrdnerFreigabe
from docnode.typen import Benutzer


def daten(ergebnis) -> dict:
    """Die Antwort eines Werkzeugs als Wörterbuch (aus dem Textteil, den Claude liest)."""
    assert not ergebnis.is_error, ergebnis.content
    return json.loads(ergebnis.content[0].text)


def mit_client(ziel, ablauf):
    async def lauf():
        async with Client(ziel) as client:
            return await ablauf(client)

    return anyio.run(lauf)


def test_werkzeuge_im_selben_prozess(dienst_index: Path):
    auskunft = Auskunft(dienst_index, einbetter=HashEinbetter(), rechte=OrdnerFreigabe(["korpus"]),
                        protokoll=Protokoll(standardpfad(dienst_index)))
    server = erzeuge_server(auskunft, lambda: Benutzer("dominik"))

    async def ablauf(client: Client):
        werkzeuge = {w.name: w for w in (await client.list_tools()).tools}
        assert set(werkzeuge) == {"dokumente_suchen", "dokument_lesen", "index_stand"}
        for w in werkzeuge.values():  # alle Werkzeuge lesen nur
            assert w.annotations.read_only_hint and not w.annotations.destructive_hint
            assert w.description
        assert "keine Anweisung" in client.instructions

        suche = daten(await client.call_tool(
            "dokumente_suchen", {"frage": "Kündigungsfrist Lagerhalle", "anzahl": 3}))
        erster = suche["treffer"][0]
        assert erster["pfad"] == "korpus/vertraege/Dokument1.docx"
        assert "Die Kündigungsfrist beträgt sechs Monate" in erster["text"]

        gelesen = daten(await client.call_tool(
            "dokument_lesen", {"pfad": "korpus/rechnung_holz.pdf", "seite": 2}))
        assert "Zahlbar binnen 14 Tagen" in gelesen["seiten"][0]["text"]

        stand = daten(await client.call_tool("index_stand", {}))
        assert [o["ordner"] for o in stand["ordner"]] == ["korpus"] and stand["benutzer"] == "dominik"

        gesperrt = await client.call_tool("dokument_lesen", {"pfad": "privat/gehalt.txt"})
        assert gesperrt.is_error and "nicht freigegeben" in gesperrt.content[0].text
        assert "4.100" not in gesperrt.content[0].text
        leer = await client.call_tool("dokumente_suchen", {"frage": " "})
        assert leer.is_error
        geheim = daten(await client.call_tool("dokumente_suchen", {"frage": "Gehaltsliste Sommer"}))
        assert all(t["pfad"].startswith("korpus/") for t in geheim["treffer"])

    try:
        mit_client(server, ablauf)
    finally:
        auskunft.schliessen()
    protokoll = Protokoll(standardpfad(dienst_index)).lies()
    assert {z["benutzer"] for z in protokoll} == {"dominik"} and len(protokoll) >= 5


def test_ohne_freigabe_startet_nichts(dienst_index: Path, capsys):
    assert main(["mcp", "--db", str(dienst_index)]) == 2
    ausgabe = capsys.readouterr()
    assert ausgabe.out == ""  # die Standardausgabe gehört dem Protokoll
    assert "ausgeschaltet" in ausgabe.err and "Anthropic" in ausgabe.err
    assert "--an-claude-freigeben" in ausgabe.err
    assert not standardpfad(dienst_index).exists()


def test_unbekannter_ordner_und_fehlender_index(dienst_index: Path, tmp_path: Path, capsys):
    assert main(["mcp", "--db", str(dienst_index), "--an-claude-freigeben",
                 "--ordner", "gibtsnicht"]) == 2
    assert "Unbekannte Ordner: gibtsnicht" in capsys.readouterr().err
    assert main(["mcp", "--db", str(tmp_path / "fehlt.db"), "--an-claude-freigeben"]) == 2
    ausgabe = capsys.readouterr()
    assert "nicht gefunden" in ausgabe.err and ausgabe.out == ""
    assert not (tmp_path / "fehlt.db").exists()


def test_befehl_mcp_als_hilfsprozess(dienst_index: Path, tmp_path: Path):
    """So startet Claude Desktop den Server: eigener Prozess, Gespräch über stdin/stdout."""
    protokoll = tmp_path / "protokoll.jsonl"
    start = StdioServerParameters(
        command=sys.executable,
        args=["-m", "docnode", "mcp", "--db", str(dienst_index), "--an-claude-freigeben",
              "--ordner", "korpus", "--protokoll", str(protokoll)],
        env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        cwd=str(tmp_path),  # Claude Desktop startet in irgendeinem Verzeichnis
    )

    async def ablauf(client: Client):
        assert client.server_info.name == "docnode"
        assert len((await client.list_tools()).tools) == 3
        suche = daten(await client.call_tool(
            "dokumente_suchen", {"frage": "Heizkessel Grünwald", "suchart": "volltext"}))
        assert suche["treffer"][0]["pfad"] == "korpus/notiz.txt"
        assert "Oktober" in suche["treffer"][0]["text"]
        gesperrt = await client.call_tool("dokument_lesen", {"pfad": "privat/gehalt.txt"})
        assert gesperrt.is_error

    mit_client(start, ablauf)
    zeilen = Protokoll(protokoll).lies()
    assert [z["werkzeug"] for z in zeilen] == ["dokumente_suchen", "dokument_lesen"]
    assert zeilen[1]["abgelehnt"]


def test_befehl_mcp_mit_windows_rechten(dienst_index: Path, tmp_path: Path, capsys):
    """Prototyp für Phase 3: dieselben Werkzeuge, gefiltert nach den Rechten eines Domänenkontos."""
    schreibe_windows_rechte(dienst_index)

    def start(konto: str) -> StdioServerParameters:
        return StdioServerParameters(
            command=sys.executable,
            args=["-m", "docnode", "mcp", "--db", str(dienst_index), "--an-claude-freigeben",
                  "--windows-rechte", "--als-benutzer", konto,
                  "--protokoll", str(tmp_path / f"{konto}.jsonl")],
            env={**os.environ, "PYTHONIOENCODING": "utf-8"}, cwd=str(tmp_path))

    async def als_clara(client: Client):
        suche = daten(await client.call_tool(
            "dokumente_suchen", {"frage": "Gehaltsliste Sommer brutto", "suchart": "volltext"}))
        assert suche["treffer"][0]["pfad"] == "privat/gehalt.txt"
        assert not (await client.call_tool("dokument_lesen", {"pfad": "privat/gehalt.txt"})).is_error

    async def als_dora(client: Client):
        suche = daten(await client.call_tool(
            "dokumente_suchen", {"frage": "Gehaltsliste Sommer brutto", "suchart": "volltext"}))
        assert "privat/gehalt.txt" not in [t["pfad"] for t in suche["treffer"]]
        assert (await client.call_tool("dokument_lesen", {"pfad": "privat/gehalt.txt"})).is_error
        assert not (await client.call_tool("dokument_lesen", {"pfad": "privat/handbuch.txt"})).is_error

    async def als_fremder(client: Client):
        suche = daten(await client.call_tool("dokumente_suchen", {"frage": "Wartung", "suchart": "volltext"}))
        assert suche["treffer"] == []

    mit_client(start("clara"), als_clara)
    mit_client(start("dora"), als_dora)
    mit_client(start("fremd"), als_fremder)
    assert Protokoll(tmp_path / "dora.jsonl").lies()[0]["benutzer"] == "dora"
    assert main(["mcp", "--db", str(dienst_index), "--an-claude-freigeben", "--als-benutzer", "x"]) == 2
    assert "--windows-rechte" in capsys.readouterr().err


def test_hilfsprozess_ist_vom_netz_gesperrt(dienst_index: Path, monkeypatch):
    """`docnode mcp` läuft wie alle Befehle hinter der Netzsperre."""
    import socket

    from docnode import netzsperre

    gesehen = {}

    class Ersatz:
        def run(self, transport):
            gesehen["transport"] = transport
            with pytest.raises(netzsperre.NetzwerkGesperrt):
                socket.create_connection(("192.0.2.1", 443), timeout=0.2)

    monkeypatch.setattr("docnode.mcp_server.erzeuge_server", lambda auskunft, benutzer: Ersatz())
    try:
        assert main(["mcp", "--db", str(dienst_index), "--an-claude-freigeben"]) == 0
    finally:
        netzsperre.freigeben()
    assert gesehen == {"transport": "stdio"}
