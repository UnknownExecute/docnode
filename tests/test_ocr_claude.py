"""Cloud-OCR über Claude: ohne Schlüssel und ohne Internet geprüft.

Die Anthropic-API wird durch einen kleinen Ersatzserver auf 127.0.0.1 ersetzt.
"""

from __future__ import annotations

import base64
import io
import json
import socket
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pytest
from conftest import schreibe_scan_pdf, schreibe_text_pdf, zeichne_bild

from docnode import netzsperre, ocr, ocr_claude
from docnode.einbettung import HashEinbetter
from docnode.pipeline import indexiere
from docnode.speicher import Speicher
from docnode.text import lies_text

LANGER_TEXT = "Seite mit echter Textschicht und genug Zeichen darin."


class _Antwort:
    def __init__(self, text, stop_reason="end_turn"):
        self.content = [type("Block", (), {"type": "text", "text": text})()]
        self.stop_reason = stop_reason


class ErsatzClient:
    """Hat dieselbe Methode wie anthropic.Anthropic().beta.messages.create."""

    def __init__(self, antworten):
        self.antworten = list(antworten)
        self.anfragen = []
        self.beta = self
        self.messages = self

    def create(self, **kw):
        self.anfragen.append(kw)
        antwort = self.antworten.pop(0)
        return antwort if isinstance(antwort, _Antwort) else _Antwort(antwort)


def _seitenzahl(block: dict) -> int:
    from pypdf import PdfReader

    return len(PdfReader(io.BytesIO(base64.b64decode(block["source"]["data"]))).pages)


def _gemischtes_pdf(ordner: Path) -> Path:
    from pypdf import PdfReader, PdfWriter

    schreibe_text_pdf(ordner / "a.pdf", [LANGER_TEXT])
    schreibe_scan_pdf(ordner / "b.pdf", ["Wartungsvertrag Heizungsanlage"])
    schreiber = PdfWriter()
    for name in ("a.pdf", "b.pdf"):
        schreiber.add_page(PdfReader(ordner / name).pages[0])
    pfad = ordner / "gemischt.pdf"
    with open(pfad, "wb") as f:
        schreiber.write(f)
    (ordner / "a.pdf").unlink()
    (ordner / "b.pdf").unlink()
    return pfad


# --- Modul ocr_claude mit Ersatz-Client ------------------------------------

def test_zerlege_teilt_an_seitenmarken():
    text = "=== SEITE 1 ===\nErste\nZeile\n=== SEITE 2 ===\n\n=== SEITE 3 ===\nDritte"
    assert ocr_claude._zerlege(text, 3) == ["Erste\nZeile", "", "Dritte"]
    assert ocr_claude._zerlege("Nur Text ohne Marke", 1) == ["Nur Text ohne Marke"]


def test_zerlege_meldet_fehlende_seite():
    with pytest.raises(ocr_claude.ClaudeOcrFehler, match="erwartet"):
        ocr_claude._zerlege("=== SEITE 1 ===\nNur eine", 2)


def test_pdf_sendet_nur_die_verlangten_seiten(tmp_path: Path):
    pfad = _gemischtes_pdf(tmp_path)
    client = ErsatzClient(["=== SEITE 1 ===\nWartungsvertrag Heizungsanlage"])
    ergebnis = ocr_claude.erkenne(pfad, [2], client=client, modell="claude-haiku-5-5")
    assert ergebnis == {2: "Wartungsvertrag Heizungsanlage"}
    anfrage = client.anfragen[0]
    assert anfrage["model"] == "claude-haiku-5-5"
    block = anfrage["messages"][0]["content"][0]
    assert block["type"] == "document" and _seitenzahl(block) == 1


def test_langes_pdf_wird_in_mehrere_anfragen_geteilt(tmp_path: Path, monkeypatch):
    monkeypatch.setattr(ocr_claude, "SEITEN_JE_ANFRAGE", 2)
    pfad = tmp_path / "lang.pdf"
    schreibe_text_pdf(pfad, ["eins", "zwei", "drei"])
    client = ErsatzClient(["=== SEITE 1 ===\nA\n=== SEITE 2 ===\nB", "=== SEITE 1 ===\nC"])
    assert ocr_claude.erkenne(pfad, None, client=client) == {1: "A", 2: "B", 3: "C"}
    assert [_seitenzahl(a["messages"][0]["content"][0]) for a in client.anfragen] == [2, 1]


def test_bild_wird_direkt_oder_verkleinert_gesendet(tmp_path: Path, monkeypatch):
    png = tmp_path / "foto.png"
    zeichne_bild("Mahnung").save(png)
    client = ErsatzClient(["Mahnung", "Mahnung"])
    assert ocr_claude.erkenne(png, None, client=client) == {1: "Mahnung"}
    assert client.anfragen[0]["messages"][0]["content"][0]["source"]["media_type"] == "image/png"

    tif = tmp_path / "scan.tif"
    zeichne_bild("Mahnung").save(tif)
    ocr_claude.erkenne(tif, None, client=client)
    quelle = client.anfragen[1]["messages"][0]["content"][0]["source"]
    assert quelle["media_type"] == "image/jpeg"
    from PIL import Image

    assert max(Image.open(io.BytesIO(base64.b64decode(quelle["data"]))).size) <= ocr_claude.MAX_BILD_KANTE


def test_ablehnung_und_abgeschnittene_antwort_sind_fehler(tmp_path: Path):
    png = tmp_path / "foto.png"
    zeichne_bild("Mahnung").save(png)
    for grund in ("refusal", "max_tokens"):
        with pytest.raises(ocr_claude.ClaudeOcrFehler):
            ocr_claude.erkenne(png, None, client=ErsatzClient([_Antwort("x", grund)]))


def test_quelldatei_bleibt_unveraendert(tmp_path: Path):
    pfad = tmp_path / "scan.pdf"
    schreibe_scan_pdf(pfad, ["Text"])
    vorher = (pfad.read_bytes(), pfad.stat().st_mtime_ns, sorted(p.name for p in tmp_path.iterdir()))
    ocr_claude.erkenne(pfad, None, client=ErsatzClient(["Text"]))
    assert vorher == (pfad.read_bytes(), pfad.stat().st_mtime_ns, sorted(p.name for p in tmp_path.iterdir()))


# --- Ohne Aktivierung wirkungslos -------------------------------------------

def test_standard_ist_lokal_und_startet_keinen_cloud_prozess(korpus: Path, tmp_path: Path, monkeypatch):
    zeichne_bild("Mahnung").save(korpus / "foto.png", dpi=(200, 200))
    befehle = []
    echt = ocr._starte

    def merke(befehl, zeitlimit):
        befehle.append(befehl)
        return echt(befehl, zeitlimit)

    monkeypatch.setattr(ocr, "_starte", merke)
    speicher = Speicher(tmp_path / "i.db", einbetter_name="keiner", dimension=0)
    bericht = indexiere(korpus, speicher, None)
    assert bericht.ocr_quelle == "lokal"
    assert befehle and not any("docnode.ocr_claude" in teil for b in befehle for teil in b)
    assert speicher.statistik()["cloud_dateien"] == 0


def test_unbekannte_quelle_wird_abgelehnt(korpus: Path, tmp_path: Path):
    with pytest.raises(ValueError, match="Unbekannte OCR-Quelle"):
        ocr.ocr(korpus / "rechnung_holz.pdf", quelle="wolke")
    speicher = Speicher(tmp_path / "i.db", einbetter_name="keiner", dimension=0)
    with pytest.raises(ValueError, match="Unbekannte OCR-Quelle"):
        indexiere(korpus, speicher, None, ocr_quelle="wolke")


# --- Ganzer Weg über den Hilfsprozess und einen Ersatzserver ----------------

pytest_cloud = pytest.mark.skipif(not ocr.claude_installiert(), reason="Bibliothek anthropic fehlt")


@pytest.fixture
def ersatzserver(monkeypatch, tmp_path: Path):
    """Spielt die Anthropic-API auf 127.0.0.1. Antwortet je Seite mit festem Text."""
    anfragen = []

    class Bearbeiter(BaseHTTPRequestHandler):
        def do_POST(self):
            koerper = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            # Je nach Version der Bibliothek steht der Schlüssel in einer der beiden Kopfzeilen.
            schluessel = {self.headers.get("x-api-key"), self.headers.get("Authorization")}
            anfragen.append({"pfad": self.path, "koerper": koerper})
            if not schluessel & {"test-schluessel", "Bearer test-schluessel"}:
                status, antwort = 401, {"type": "error", "error": {"type": "authentication_error",
                                                                     "message": "invalid x-api-key"}}
            else:
                block = koerper["messages"][0]["content"][0]
                anzahl = _seitenzahl(block) if block["type"] == "document" else 1
                text = "\n".join(f"=== SEITE {n} ===\nBetriebshaftpflicht Selbstbehalt Blatt {n}"
                                 for n in range(1, anzahl + 1))
                status, antwort = 200, {
                    "id": "msg_test", "type": "message", "role": "assistant", "model": koerper["model"],
                    "content": [{"type": "text", "text": text}], "stop_reason": "end_turn",
                    "stop_sequence": None, "usage": {"input_tokens": 1, "output_tokens": 1}}
            daten = json.dumps(antwort).encode()
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(daten)))
            self.end_headers()
            self.wfile.write(daten)

        def log_message(self, *a):
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), Bearbeiter)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    monkeypatch.setenv("ANTHROPIC_BASE_URL", f"http://127.0.0.1:{server.server_port}")
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test-schluessel")
    monkeypatch.setenv("HOME", str(tmp_path / "heim"))  # kein gespeichertes Anmeldeprofil
    for name in ("ANTHROPIC_AUTH_TOKEN", "ANTHROPIC_PROFILE", "HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY",
                 "http_proxy", "https_proxy", "all_proxy"):
        monkeypatch.delenv(name, raising=False)
    yield anfragen
    server.shutdown()
    server.server_close()


@pytest_cloud
def test_cloud_ocr_ueber_hilfsprozess_bei_gesperrtem_netz(korpus: Path, tmp_path: Path, ersatzserver):
    schreibe_scan_pdf(korpus / "scan_0007.pdf", ["Versicherungspolizze", "Zweite Seite"])
    gemischt = _gemischtes_pdf(korpus)
    einbetter = HashEinbetter()
    speicher = Speicher(tmp_path / "i.db", einbetter_name="hash", dimension=einbetter.dimension)
    netzsperre.sperren()
    try:
        # Der Hauptprozess selbst kommt nicht ins Netz. Nur Verbindungen auf dem eigenen
        # Rechner (Loopback) lässt die Sperre zu, 192.0.2.1 ist eine fremde Testadresse.
        with pytest.raises(netzsperre.NetzwerkGesperrt):
            socket.create_connection(("192.0.2.1", 9), timeout=1)
        bericht = indexiere(korpus, speicher, einbetter, ocr_quelle="claude", ocr_modell="claude-haiku-5-5")
    finally:
        netzsperre.freigeben()

    assert bericht.dateien_fehler == 0 and bericht.ocr_quelle == "claude"
    assert bericht.ocr_seiten == 3  # zwei Scan-Seiten und die eine leere Seite des gemischten PDFs
    assert len(ersatzserver) == 2 and all(a["pfad"].startswith("/v1/messages") for a in ersatzserver)
    assert {a["koerper"]["model"] for a in ersatzserver} == {"claude-haiku-5-5"}
    assert sorted(_seitenzahl(a["koerper"]["messages"][0]["content"][0]) for a in ersatzserver) == [1, 2]

    seiten = lies_text(gemischt)
    assert LANGER_TEXT in seiten[0].text  # die Seite mit Text wurde nicht gesendet
    zeilen = dict((z[0], z[1:]) for z in speicher.db.execute(
        "SELECT rel_pfad, quelle, ocr_quelle FROM dateien"))
    assert zeilen["scan_0007.pdf"] == ("ocr", "claude")
    assert zeilen["gemischt.pdf"] == ("gemischt", "claude")
    assert zeilen["rechnung_holz.pdf"] == ("text", None)
    assert speicher.statistik()["cloud_dateien"] == 2
    from docnode.suche import suche_dokumente

    assert suche_dokumente(speicher, einbetter, "Betriebshaftpflicht Selbstbehalt", modus="volltext")


@pytest_cloud
def test_ohne_gueltigen_schluessel_wird_der_fehler_vermerkt(korpus: Path, tmp_path: Path, ersatzserver,
                                                            monkeypatch):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "falsch")
    schreibe_scan_pdf(korpus / "scan_0007.pdf", ["Versicherungspolizze"])
    speicher = Speicher(tmp_path / "i.db", einbetter_name="keiner", dimension=0)
    bericht = indexiere(korpus, speicher, None, ocr_quelle="claude")
    assert bericht.dateien_fehler == 1 and bericht.ocr_seiten == 0
    pfad, fehler = speicher.fehlerliste()[0]
    assert pfad == "scan_0007.pdf" and fehler.startswith("OCR: Claude:") and "Anmeldung" in fehler
    assert speicher.statistik()["cloud_dateien"] == 0


@pytest_cloud
def test_ohne_zugangsdaten_geht_nichts_hinaus(korpus: Path, tmp_path: Path, ersatzserver, monkeypatch):
    monkeypatch.delenv("ANTHROPIC_API_KEY")
    schreibe_scan_pdf(korpus / "scan_0007.pdf", ["Versicherungspolizze"])
    speicher = Speicher(tmp_path / "i.db", einbetter_name="keiner", dimension=0)
    bericht = indexiere(korpus, speicher, None, ocr_quelle="claude")
    assert bericht.dateien_fehler == 1 and ersatzserver == []
    assert "Keine Zugangsdaten" in speicher.fehlerliste()[0][1]


@pytest_cloud
def test_befehl_warnt_vor_cloud_ocr(korpus: Path, tmp_path: Path, ersatzserver, capsys):
    from docnode import cli

    schreibe_scan_pdf(korpus / "scan_0007.pdf", ["Versicherungspolizze"])
    try:
        code = cli.main(["indexieren", str(korpus), "--db", str(tmp_path / "i.db"),
                         "--einbetter", "keiner", "--ocr-quelle", "claude", "--leise"])
    finally:
        netzsperre.freigeben()
    ausgabe = capsys.readouterr().out
    assert code == 0 and "Cloud-OCR aktiv" in ausgabe and "Quelle claude" in ausgabe
    assert len(ersatzserver) == 1
