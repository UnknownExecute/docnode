"""Regel: kein Netzwerkzugriff zur Laufzeit.

`sperren()` lässt jeden Verbindungsaufbau aus diesem Prozess scheitern. Nur lokale
Unix-Sockets bleiben erlaubt (die braucht Python intern für Mehrprozessbetrieb).
Die Befehle indexieren, suchen und auswerten rufen das als Erstes auf.
"""

from __future__ import annotations

import os
import socket


class NetzwerkGesperrt(RuntimeError):
    pass


_original_connect = None
_original_connect_ex = None


def sperren() -> None:
    global _original_connect, _original_connect_ex
    # Auch die Modellbibliotheken sollen gar nicht erst versuchen, etwas zu laden.
    os.environ["HF_HUB_OFFLINE"] = "1"
    os.environ["TRANSFORMERS_OFFLINE"] = "1"
    os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"
    if _original_connect is not None:
        return
    _original_connect = socket.socket.connect
    _original_connect_ex = socket.socket.connect_ex

    def connect(self, adresse):
        if self.family == socket.AF_UNIX:
            return _original_connect(self, adresse)
        raise NetzwerkGesperrt(f"Netzwerkzugriff zur Laufzeit ist gesperrt: {adresse!r}")

    def connect_ex(self, adresse):
        if self.family == socket.AF_UNIX:
            return _original_connect_ex(self, adresse)
        raise NetzwerkGesperrt(f"Netzwerkzugriff zur Laufzeit ist gesperrt: {adresse!r}")

    socket.socket.connect = connect
    socket.socket.connect_ex = connect_ex


def freigeben() -> None:
    """Hebt die Sperre auf. Nur für `modell-laden` und für Tests gedacht."""
    global _original_connect, _original_connect_ex
    if _original_connect is None:
        return
    socket.socket.connect = _original_connect
    socket.socket.connect_ex = _original_connect_ex
    _original_connect = None
    _original_connect_ex = None
    for name in ("HF_HUB_OFFLINE", "TRANSFORMERS_OFFLINE"):
        os.environ.pop(name, None)
