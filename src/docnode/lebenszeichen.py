"""Lebenszeichen des Dienstes im Firmenbetrieb, für die Zustandsprüfung des Containers.

    python -m docnode.lebenszeichen /einstellungen/docnode.toml

Fragt den eigenen Dienst auf 127.0.0.1 nach `/api/ich` und endet mit 0, wenn er antwortet.
Die Verbindung bleibt auf dem eigenen Rechner. Das Zertifikat wird dabei nicht geprüft, weil es
auf den Namen im Firmennetz ausgestellt ist und nicht auf 127.0.0.1. Es geht nichts Geheimes
über diese Verbindung.
"""

from __future__ import annotations

import json
import ssl
import sys
import urllib.request
from pathlib import Path

from . import netzsperre
from .typen import Serverangaben


def adresse(angaben: Serverangaben) -> str:
    schema = "https" if angaben.tls_zertifikat else "http"
    return f"{schema}://127.0.0.1:{angaben.port}/api/ich"


def lebt(angaben: Serverangaben, *, frist: float = 5.0) -> bool:
    """Wahr, wenn der Dienst auf dem eigenen Rechner als Firmenbetrieb antwortet."""
    ohne_pruefung = ssl.create_default_context()
    ohne_pruefung.check_hostname = False
    ohne_pruefung.verify_mode = ssl.CERT_NONE
    # Kein Proxy: Die Anfrage darf den Rechner nicht verlassen.
    oeffner = urllib.request.build_opener(urllib.request.ProxyHandler({}),
                                          urllib.request.HTTPSHandler(context=ohne_pruefung))
    try:
        with oeffner.open(adresse(angaben), timeout=frist) as antwort:
            return antwort.status == 200 and json.loads(antwort.read()).get("firmenbetrieb") is True
    except (OSError, ValueError):
        return False


def main(argumente: list[str] | None = None) -> int:
    argumente = sys.argv[1:] if argumente is None else argumente
    if len(argumente) != 1:
        print("Aufruf: python -m docnode.lebenszeichen EINSTELLUNGEN.toml", file=sys.stderr)
        return 2
    netzsperre.sperren()
    from .rechteabgleich import EinstellungsFehler, lade_serverangaben

    try:
        angaben = lade_serverangaben(Path(argumente[0]))
    except EinstellungsFehler as fehler:
        print(str(fehler), file=sys.stderr)
        return 2
    if lebt(angaben):
        return 0
    print(f"docnode antwortet nicht unter {adresse(angaben)}.", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
