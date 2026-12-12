"""Eine Datei mit dem Standardprogramm des Rechners öffnen oder ihren Ordner zeigen.

Der Dienst startet dafür nur das zuständige Programm des Betriebssystems.
Er selbst öffnet die Datei nicht zum Schreiben.
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

ZIELE = ("datei", "ordner")


def befehl(pfad: Path, ziel: str, plattform: str | None = None) -> list[str] | None:
    """Der Aufruf für dieses Betriebssystem. None heißt: unter Windows die Datei
    über `os.startfile` öffnen."""
    if ziel not in ZIELE:
        raise ValueError(f"Unbekanntes Ziel: {ziel}")
    plattform = plattform or sys.platform
    if plattform.startswith("win"):
        return ["explorer", f"/select,{pfad}"] if ziel == "ordner" else None
    if plattform == "darwin":
        return ["open", "-R", str(pfad)] if ziel == "ordner" else ["open", str(pfad)]
    return ["xdg-open", str(pfad.parent if ziel == "ordner" else pfad)]


def oeffne(pfad: Path, ziel: str = "datei") -> None:
    aufruf = befehl(pfad, ziel)
    if aufruf is None:
        os.startfile(str(pfad))  # type: ignore[attr-defined]  # nur Windows
        return
    subprocess.Popen(aufruf, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                     stderr=subprocess.DEVNULL)
