"""Wer darf welche Datei aus dem Index lesen?

Jede Abfrage von außen (heute die Claude-Anbindung in `auskunft.py`) nennt einen
`Benutzer` und läuft durch eine `Rechtepruefung`. Am Einzelplatz gibt es nur eine
einfache Regel: Der angemeldete Benutzer darf alles lesen, was im Index steht,
auf Wunsch eingeschränkt auf einzelne Quellordner (`OrdnerFreigabe`).

Im domänenweiten Betrieb (Phase 3) tritt an diese Stelle `AclPruefung`: Der Index
kennt je Datei die Windows-Zugriffsliste, und die Prüfung vergleicht sie mit den
SIDs des Benutzers und seiner Gruppen. Die Aufrufer ändern sich dafür nicht.
Rechte und Konten schreibt ein getrennter Abgleich in den Index. Die Prüfung selbst
liest nur den Index und braucht kein Netzwerk.
"""

from __future__ import annotations

import getpass
import threading
import time
from typing import Protocol

from . import acl
from .speicher import Speicher
from .typen import Benutzer, Sicherheitsbeschreibung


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


class AlleRegeln:
    """Lesen darf nur, wem jede der Regeln es erlaubt (z. B. Ordnerfreigabe und Windows-Rechte)."""

    def __init__(self, *regeln: Rechtepruefung):
        self._regeln = regeln

    def darf_lesen(self, benutzer: Benutzer, rel_pfad: str) -> bool:
        return all(regel.darf_lesen(benutzer, rel_pfad) for regel in self._regeln)


class AclPruefung:
    """Prüfung gegen die im Index gespeicherten Windows-Rechte.

    Ein Benutzer darf eine Datei lesen, wenn
    1. die Rechte der Freigabe (Kennung des Quellordners) ihm Lesen erlauben,
    2. die Zugriffsliste der Datei ihm Lesen erlaubt und
    3. bei `streng=True` zusätzlich jeder Ordner zwischen Freigabe und Datei ihm das
       Auflisten erlaubt. Windows selbst verlangt das nicht (wer den Pfad kennt, kommt
       an die Datei). Die Suche würde aber Dateien sichtbar machen, die in einem für
       den Benutzer verschlossenen Ordner liegen, etwa nach einem Verschieben.

    Im Zweifel Nein: Fehlt ein Eintrag, ist er nicht lesbar oder älter als
    `hoechstalter` Sekunden, gibt es keinen Treffer. Benutzer ohne SID (nicht aus dem
    Verzeichnis) sehen nichts.

    `speicher` braucht eine eigene, lesende Verbindung mit `mehrere_threads=True`."""

    def __init__(self, speicher: Speicher, *, streng: bool = True, freigabe_pflicht: bool = True,
                 hoechstalter: float | None = None, uhr=time.time, sperre=None):
        """`sperre`: eine Sperre des Aufrufers, wenn er dieselbe Verbindung auch selbst benutzt."""
        self._speicher = speicher
        self._streng = streng
        self._freigabe_pflicht = freigabe_pflicht
        self._hoechstalter = hoechstalter
        self._uhr = uhr
        self._sperre = sperre or threading.Lock()
        self._zerlegt: dict[str, Sicherheitsbeschreibung | None] = {}

    def _beschreibung(self, stand) -> Sicherheitsbeschreibung | None:
        if stand is None:
            return None
        if self._hoechstalter is not None and self._uhr() - stand.gelesen > self._hoechstalter:
            return None
        if stand.sha256 not in self._zerlegt:
            try:
                self._zerlegt[stand.sha256] = acl.lies(stand.daten)
            except acl.UngueltigeBeschreibung:
                self._zerlegt[stand.sha256] = None
        return self._zerlegt[stand.sha256]

    def darf_lesen(self, benutzer: Benutzer, rel_pfad: str) -> bool:
        if not benutzer.sid:
            return False
        kennung, trenner, rest = rel_pfad.partition("/")
        if not (trenner and rest):
            return False
        sids = benutzer.sids
        teile = rest.split("/")
        ordner = [kennung + "/" + "".join(t + "/" for t in teile[:n]) for n in range(len(teile))]
        with self._sperre:
            freigabe = self._beschreibung(self._speicher.freigaberechte(kennung))
            if freigabe is None:
                if self._freigabe_pflicht:
                    return False
            elif not acl.darf(freigabe, sids):
                return False
            staende = self._speicher.pfadrechte([rel_pfad] + (ordner if self._streng else []))
            datei = self._beschreibung(staende.get(rel_pfad))
            if datei is None or not acl.darf(datei, sids):
                return False
            if self._streng:
                for pfad in ordner:
                    beschreibung = self._beschreibung(staende.get(pfad))
                    if beschreibung is None or not acl.darf(beschreibung, sids):
                        return False
        return True


def verzeichnis_benutzer(speicher: Speicher, name: str, *, hoechstalter: float | None = None,
                         uhr=time.time) -> Benutzer:
    """Der Benutzer, wie ihn der letzte Abgleich mit dem Verzeichnisdienst gesehen hat.

    Unbekannte, gesperrte oder zu lange nicht abgeglichene Konten bekommen einen
    Benutzer ohne SID und ohne Gruppen. Die `AclPruefung` zeigt ihm nichts."""
    konto = speicher.verzeichniskonto(name)
    frisch = konto is not None and (hoechstalter is None or uhr() - konto.gelesen <= hoechstalter)
    if konto is None or not konto.aktiv or not frisch:
        return Benutzer(name=name.lower(), herkunft="domaene")
    return konto.benutzer
