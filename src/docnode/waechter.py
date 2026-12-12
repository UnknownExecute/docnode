"""Dateiüberwachung: meldet, dass sich in einem Quellordner etwas getan hat.

Der Wächter liest nur Meldungen des Betriebssystems. Er öffnet keine Datei und
schreibt nie in den Quellordner. Viele Meldungen kurz hintereinander (ein
Kopiervorgang) werden zu einer zusammengefasst. Lässt sich die Überwachung nicht
starten, etwa auf manchen Netzlaufwerken, bleibt der regelmäßige Abgleich.
"""

from __future__ import annotations

import threading
from pathlib import Path
from typing import Callable

ENTPRELLEN_SEKUNDEN = 2.0


class Waechter:
    def __init__(self, melde: Callable[[str], None], entprellen: float = ENTPRELLEN_SEKUNDEN):
        """`melde(kennung)` wird aufgerufen, sobald in dem Ordner `entprellen`
        Sekunden lang Ruhe war. Der Aufruf kommt aus einem eigenen Thread."""
        self._melde = melde
        self._entprellen = entprellen
        self._sperre = threading.Lock()
        self._beobachter = None
        self._wachen: dict[str, object] = {}
        self._zeitgeber: dict[str, threading.Timer] = {}
        self._beendet = False

    def _stosse_an(self, kennung: str) -> None:
        with self._sperre:
            if self._beendet or kennung not in self._wachen:
                return
            alter = self._zeitgeber.pop(kennung, None)
            if alter:
                alter.cancel()
            zeitgeber = threading.Timer(self._entprellen, self._feuere, args=(kennung,))
            zeitgeber.daemon = True
            self._zeitgeber[kennung] = zeitgeber
            zeitgeber.start()

    def _feuere(self, kennung: str) -> None:
        with self._sperre:
            self._zeitgeber.pop(kennung, None)
            if self._beendet or kennung not in self._wachen:
                return
        self._melde(kennung)

    def beobachte(self, kennung: str, ordner: Path) -> bool:
        """Startet die Überwachung eines Ordners. Gibt False zurück, wenn das
        auf diesem Rechner oder Laufwerk nicht geht."""
        try:
            from watchdog.events import FileSystemEventHandler
            from watchdog.observers import Observer
        except ImportError:
            return False

        waechter = self

        class Melder(FileSystemEventHandler):
            def on_any_event(self, ereignis):
                # Reines Öffnen und Schließen ohne Schreiben ist keine Änderung.
                if ereignis.event_type in ("opened", "closed_no_write"):
                    return
                if ereignis.is_directory and ereignis.event_type == "modified":
                    return
                waechter._stosse_an(kennung)

        with self._sperre:
            if self._beendet:
                return False
            if kennung in self._wachen:
                return True
            try:
                if self._beobachter is None:
                    self._beobachter = Observer()
                    self._beobachter.daemon = True
                    self._beobachter.start()
                self._wachen[kennung] = self._beobachter.schedule(
                    Melder(), str(ordner), recursive=True)
            except Exception:  # z. B. Grenze für Überwachungen erreicht, Netzlaufwerk
                return False
        return True

    def beende(self, kennung: str) -> None:
        with self._sperre:
            wache = self._wachen.pop(kennung, None)
            zeitgeber = self._zeitgeber.pop(kennung, None)
            if zeitgeber:
                zeitgeber.cancel()
            if wache is not None and self._beobachter is not None:
                try:
                    self._beobachter.unschedule(wache)
                except Exception:
                    pass

    def ueberwacht(self, kennung: str) -> bool:
        with self._sperre:
            return kennung in self._wachen

    def stoppe(self) -> None:
        with self._sperre:
            self._beendet = True
            for zeitgeber in self._zeitgeber.values():
                zeitgeber.cancel()
            self._zeitgeber.clear()
            self._wachen.clear()
            beobachter, self._beobachter = self._beobachter, None
        if beobachter is not None:
            beobachter.stop()
            beobachter.join(timeout=5)
