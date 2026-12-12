"""Sprachmodelle für den Assistenten: lokal (Standard) oder Claude (Cloud, nur auf Verlangen).

- `LokalesModell` spricht mit einem Modellserver auf dem eigenen Rechner, der die
  verbreitete Schnittstelle `/v1/chat/completions` anbietet (Ollama, llama.cpp,
  LM Studio). Erlaubt sind nur Loopback-Adressen. Das ist kein Netzwerkzugriff im
  Sinn der Regeln, und die Netzsperre des Prozesses bleibt aktiv.
- `ClaudeModell` startet den Hilfsprozess `antwort_claude.py`. Nur er spricht mit der
  Anthropic-API, der Hauptprozess bleibt gesperrt. Frage und Fundstellen verlassen
  dabei das Haus, deshalb gibt es das nur, wenn es ausdrücklich eingeschaltet ist.

Beide bekommen eine Anweisung und eine Nachricht und liefern Text. Was in der
Nachricht steht und wie die Antwort geprüft wird, entscheidet `assistent.py`.
"""

from __future__ import annotations

import importlib.util
import json
import os
import socket
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from typing import Protocol

from . import netzsperre

ORTE = ("lokal", "claude")
STANDARD_ADRESSE = "http://127.0.0.1:11434/v1"  # Ollama. llama.cpp: http://127.0.0.1:8080/v1
CLAUDE_MODELL = "claude-opus-5-5"
MAX_ANTWORT_TOKEN = 1024


class SprachmodellFehler(RuntimeError):
    """Das Sprachmodell hat nicht geantwortet. Der Text ist für Menschen."""


class Sprachmodell(Protocol):
    ort: str  # 'lokal' oder 'claude'
    name: str

    def antworte(self, anweisung: str, nachricht: str) -> str:
        ...


def claude_installiert() -> bool:
    return importlib.util.find_spec("anthropic") is not None


def pruefe_lokale_adresse(adresse: str) -> str:
    """Gibt die Adresse ohne Schrägstrich am Ende zurück. Fehler, wenn sie den Rechner verließe."""
    try:
        teile = urllib.parse.urlsplit(adresse)
        port = teile.port
    except ValueError:
        teile, port = urllib.parse.urlsplit(""), None
    if teile.scheme not in ("http", "https") or not teile.hostname:
        raise SprachmodellFehler(f"„{adresse}“ ist keine Adresse der Form http://127.0.0.1:11434/v1.")
    familie = socket.AF_INET6 if ":" in teile.hostname else socket.AF_INET
    if not netzsperre.ist_lokal(familie, (teile.hostname, port or 80)):
        raise SprachmodellFehler(
            f"Das lokale Sprachmodell muss auf diesem Rechner laufen (127.0.0.1 oder localhost), "
            f"nicht auf „{teile.hostname}“.")
    return adresse.rstrip("/")


class LokalesModell:
    ort = "lokal"

    def __init__(self, adresse: str = STANDARD_ADRESSE, modell: str | None = None, *,
                 zeitlimit: float = 600.0, max_token: int = MAX_ANTWORT_TOKEN):
        """`modell` ist der Name, unter dem der Modellserver das Modell kennt (bei Ollama
        Pflicht, llama.cpp bedient ohnehin nur eines)."""
        self.adresse = pruefe_lokale_adresse(adresse)
        self.modell = modell or None
        self.name = modell or "lokales Modell"
        self.zeitlimit = zeitlimit
        self.max_token = max_token
        # Nie über einen Proxy: Die Anfrage soll den Rechner nicht verlassen.
        self._oeffner = urllib.request.build_opener(urllib.request.ProxyHandler({}))

    def antworte(self, anweisung: str, nachricht: str) -> str:
        koerper = {
            "messages": [{"role": "system", "content": anweisung},
                         {"role": "user", "content": nachricht}],
            "temperature": 0,
            "max_tokens": self.max_token,
            "stream": False,
        }
        if self.modell:
            koerper["model"] = self.modell
        anfrage = urllib.request.Request(
            self.adresse + "/chat/completions", data=json.dumps(koerper).encode("utf-8"),
            headers={"Content-Type": "application/json"}, method="POST")
        try:
            with self._oeffner.open(anfrage, timeout=self.zeitlimit) as antwort:
                daten = json.loads(antwort.read().decode("utf-8"))
        except urllib.error.HTTPError as fehler:
            einzelheit = fehler.read().decode("utf-8", "replace")[:300].replace("\n", " ")
            raise SprachmodellFehler(
                f"Das lokale Sprachmodell meldet Fehler {fehler.code}: {einzelheit}") from fehler
        except (urllib.error.URLError, TimeoutError, OSError) as fehler:
            raise SprachmodellFehler(
                f"Das lokale Sprachmodell unter {self.adresse} antwortet nicht "
                f"({getattr(fehler, 'reason', fehler)}). Läuft der Modellserver?") from fehler
        except ValueError as fehler:
            raise SprachmodellFehler("Die Antwort des lokalen Sprachmodells ist nicht lesbar.") from fehler
        try:
            wahl = daten["choices"][0]
            text = wahl["message"]["content"] or ""
        except (KeyError, IndexError, TypeError) as fehler:
            raise SprachmodellFehler("Die Antwort des lokalen Sprachmodells ist nicht lesbar.") from fehler
        if wahl.get("finish_reason") == "length" and not text.strip():
            raise SprachmodellFehler("Das lokale Sprachmodell hat die Antwort abgeschnitten.")
        return text


class ClaudeModell:
    ort = "claude"

    def __init__(self, modell: str = CLAUDE_MODELL, *, zeitlimit: float = 300.0):
        self.modell = modell
        self.name = modell
        self.zeitlimit = zeitlimit

    def antworte(self, anweisung: str, nachricht: str) -> str:
        """Startet den Hilfsprozess. Nur er spricht mit dem Netz."""
        umgebung = dict(os.environ, PYTHONIOENCODING="utf-8")
        # Die Netzsperre vergisst Proxy-Angaben. Der Hilfsprozess bekommt sie zurück,
        # sonst erreicht er hinter einem Firmenproxy die API nicht.
        umgebung.update(netzsperre.gemerkte_proxys())
        auftrag = json.dumps({"anweisung": anweisung, "nachricht": nachricht}, ensure_ascii=False)
        try:
            lauf = subprocess.run(
                [sys.executable, "-m", "docnode.antwort_claude", "--modell", self.modell],
                input=auftrag.encode("utf-8"), capture_output=True, timeout=self.zeitlimit, env=umgebung)
        except subprocess.TimeoutExpired as fehler:
            raise SprachmodellFehler(
                f"Claude hat nach {self.zeitlimit:.0f} s nicht geantwortet.") from fehler
        if lauf.returncode != 0:
            meldung = lauf.stderr.decode("utf-8", "replace").strip().splitlines()
            raise SprachmodellFehler("Claude: " + (meldung[-1][-500:] if meldung else f"Code {lauf.returncode}"))
        try:
            return str(json.loads(lauf.stdout.decode("utf-8"))["text"])
        except (ValueError, KeyError, TypeError) as fehler:
            raise SprachmodellFehler("Claude: Antwort des Hilfsprozesses nicht lesbar") from fehler


def erzeuge(ort: str, *, adresse: str | None = None, modell: str | None = None) -> Sprachmodell | None:
    """`ort` ist 'aus', 'lokal' oder 'claude'. 'aus' ergibt None."""
    if ort == "aus":
        return None
    if ort == "lokal":
        return LokalesModell(adresse or STANDARD_ADRESSE, modell)
    if ort == "claude":
        return ClaudeModell(modell or CLAUDE_MODELL)
    raise ValueError(f"Unbekanntes Sprachmodell '{ort}'. Möglich: aus, {', '.join(ORTE)}.")
