"""Regel: kein Netzwerkzugriff zur Laufzeit.

`sperren()` lässt jeden Verbindungsaufbau aus diesem Prozess scheitern, der den
Rechner verlassen könnte. Erlaubt bleiben nur Verbindungen, die den Rechner nicht
verlassen: lokale Unix-Sockets (die braucht Python intern für Mehrprozessbetrieb)
und die Loopback-Adressen 127.0.0.0/8, ::1 und "localhost". Unter Windows baut
Python sein internes Socketpaar über 127.0.0.1 auf, ohne das läuft dort weder
asyncio noch der lokale Dienst.
Die Befehle indexieren, suchen, auswerten und dienst rufen das als Erstes auf.
"""

from __future__ import annotations

import ipaddress
import os
import socket


class NetzwerkGesperrt(RuntimeError):
    pass


_original_connect = None
_original_connect_ex = None
# Ein Proxy auf dem eigenen Rechner wäre über Loopback erreichbar und könnte Anfragen
# nach außen tragen. Deshalb vergisst der Prozess während der Sperre alle Proxy-Angaben.
_PROXY_VARIABLEN = ("http_proxy", "https_proxy", "all_proxy", "ftp_proxy")
_gemerkte_proxys: dict[str, str] = {}


def gemerkte_proxys() -> dict[str, str]:
    """Die Proxy-Angaben, die `sperren()` aus der Umgebung genommen hat. Gedacht für
    den einen Hilfsprozess, der ausdrücklich ins Netz darf (Cloud-OCR)."""
    return dict(_gemerkte_proxys)


def ist_lokal(familie: int, adresse) -> bool:
    """Wahr, wenn eine Verbindung zu dieser Adresse den Rechner nicht verlässt."""
    if familie == getattr(socket, "AF_UNIX", object()):
        return True
    if familie not in (socket.AF_INET, socket.AF_INET6):
        return False
    if not isinstance(adresse, tuple) or not adresse or not isinstance(adresse[0], str):
        return False
    rechner = adresse[0]
    if rechner.lower() == "localhost":
        return True
    try:
        ip = ipaddress.ip_address(rechner.split("%", 1)[0])
    except ValueError:
        return False  # Namen müssten erst aufgelöst werden: gesperrt
    if getattr(ip, "ipv4_mapped", None) is not None:
        ip = ip.ipv4_mapped
    return ip.is_loopback


def sperren() -> None:
    global _original_connect, _original_connect_ex
    # Auch die Modellbibliotheken sollen gar nicht erst versuchen, etwas zu laden.
    os.environ["HF_HUB_OFFLINE"] = "1"
    os.environ["TRANSFORMERS_OFFLINE"] = "1"
    os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"
    for name in list(os.environ):
        if name.lower() in _PROXY_VARIABLEN:
            _gemerkte_proxys[name] = os.environ.pop(name)
    if _original_connect is not None:
        return
    _original_connect = socket.socket.connect
    _original_connect_ex = socket.socket.connect_ex

    def connect(self, adresse):
        if ist_lokal(self.family, adresse):
            return _original_connect(self, adresse)
        raise NetzwerkGesperrt(f"Netzwerkzugriff zur Laufzeit ist gesperrt: {adresse!r}")

    def connect_ex(self, adresse):
        if ist_lokal(self.family, adresse):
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
    os.environ.update(_gemerkte_proxys)
    _gemerkte_proxys.clear()
