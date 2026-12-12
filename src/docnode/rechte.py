"""Wer darf welche Datei aus dem Index lesen?

Jede Abfrage von außen (heute die Claude-Anbindung in `auskunft.py`) nennt einen
`Benutzer` und läuft durch eine `Rechtepruefung`. Am Einzelplatz gibt es nur eine
einfache Regel: Der angemeldete Benutzer darf alles lesen, was im Index steht,
auf Wunsch eingeschränkt auf einzelne Quellordner (`OrdnerFreigabe`).

Im domänenweiten Betrieb (Phase 3) tritt an diese Stelle eine Prüfung gegen die
Dateirechte der Domäne: Der Index kennt je Datei, wer sie lesen darf, und die
Prüfung vergleicht das mit Name und Gruppen des angemeldeten Benutzers. Die
Aufrufer ändern sich dafür nicht.
"""

from __future__ import annotations

import getpass
from typing import Protocol

from .typen import Benutzer


class Rechtepruefung(Protocol):
    def darf_lesen(self, benutzer: Benutzer, rel_pfad: str) -> bool:
        """Wahr, wenn der Benutzer die Datei mit diesem Indexpfad lesen darf."""
        ...


class OrdnerFreigabe:
    """Regel für den Einzelplatz: alles im Index, oder nur die genannten Quellordner.

    `kennungen` sind die Kennungen der Quellordner (erster Teil des Indexpfads).
    `None` heißt: keine Einschränkung."""

    def __init__(self, kennungen: list[str] | set[str] | None = None):
        self.kennungen = None if kennungen is None else frozenset(kennungen)

    def darf_lesen(self, benutzer: Benutzer, rel_pfad: str) -> bool:
        if self.kennungen is None:
            return True
        kennung, trenner, rest = rel_pfad.partition("/")
        return bool(trenner and rest) and kennung in self.kennungen


def angemeldeter_benutzer() -> Benutzer:
    """Der Benutzer, unter dem dieser Prozess läuft."""
    try:
        name = getpass.getuser()
    except Exception:  # kein Benutzername ermittelbar (z. B. in einem Container)
        name = "unbekannt"
    return Benutzer(name=name)
