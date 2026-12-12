"""Firmenbetrieb: Anmeldung mit dem Domänenkonto, Sitzungen und Rechte je Anfrage.

Im Firmenbetrieb lauscht der Dienst im Firmennetz. Jede Anfrage an die Schnittstelle
braucht eine Sitzung. Wer sich anmeldet, wird über den Hilfsprozess `rechte_leser.py`
am Verzeichnis geprüft (der Hauptprozess bleibt gesperrt). Dabei kommen die Gruppen
frisch aus dem Verzeichnis und landen im Index. Was ein Benutzer findet und lesen darf,
entscheidet `rechte.AclPruefung` aus den Windows-Rechten im Index.

Zwei Rollen: Benutzer suchen und lesen nach ihren Dateirechten. Verwalter dürfen
zusätzlich Ordner, Klassifizierung und Bericht bedienen. Auch für Verwalter gilt bei
Suche und Vorschau das eigene Dateirecht.
"""

from __future__ import annotations

import hashlib
import json
import os
import secrets
import subprocess
import sys
import threading
import time
from collections.abc import Callable
from dataclasses import asdict

from .protokoll import Protokoll
from .rechte import AclPruefung, verzeichnis_benutzer
from .rechte_leser import KENNWORT_VARIABLE, NAME_ERLAUBT
from .speicher import Speicher
from .typen import Benutzer, Serverangaben, Sitzung, Verzeichnisquelle

FEHLVERSUCHE = 5  # so viele falsche Kennwörter, dann Pause
PAUSE_SEKUNDEN = 300.0
PRUEF_ZEITLIMIT = 20.0


class AnmeldungAbgelehnt(Exception):
    """Name oder Kennwort stimmen nicht, oder das Konto ist gesperrt."""


class ZuVieleVersuche(Exception):
    pass


class AnmeldungNichtMoeglich(Exception):
    """Das Verzeichnis ist nicht erreichbar oder die Prüfung ist fehlgeschlagen."""


def pruefe_am_verzeichnis(verzeichnis: Verzeichnisquelle, domaene: str, name: str,
                          kennwort: str) -> Benutzer | None:
    """Startet den Hilfsprozess, der Name und Kennwort am Verzeichnis prüft. Liefert den
    Benutzer mit frischen Gruppen oder `None`, wenn die Anmeldung abgelehnt wurde."""
    umgebung = dict(os.environ)
    umgebung[KENNWORT_VARIABLE] = kennwort  # nie als Argument, nie in den Auftrag
    umgebung["PYTHONIOENCODING"] = "utf-8"
    auftrag = {"art": "anmeldung", "name": name, "domaene": domaene, "verzeichnis": asdict(verzeichnis)}
    try:
        lauf = subprocess.run([sys.executable, "-m", "docnode.rechte_leser"], env=umgebung,
                              input=json.dumps(auftrag).encode("utf-8"), capture_output=True,
                              timeout=PRUEF_ZEITLIMIT)
    except subprocess.TimeoutExpired as fehler:
        raise AnmeldungNichtMoeglich("Das Verzeichnis antwortet nicht.") from fehler
    try:
        zeile = json.loads(lauf.stdout.decode("utf-8").strip().splitlines()[-1])
    except (ValueError, IndexError) as fehler:
        raise AnmeldungNichtMoeglich("Die Anmeldung ließ sich nicht prüfen.") from fehler
    if zeile.get("art") == "konto":
        return Benutzer(name=str(zeile["name"]).lower(), gruppen=tuple(zeile["gruppen"]),
                        herkunft="domaene", sid=str(zeile["sid"]))
    if zeile.get("art") == "abgelehnt":
        return None
    raise AnmeldungNichtMoeglich(str(zeile.get("meldung") or "Die Anmeldung ließ sich nicht prüfen."))


class Zugang:
    """Sitzungen und Rechte des Firmenbetriebs.

    `pruefer(name, kennwort)` liefert den Benutzer oder `None`. `merke_konto(benutzer)`
    schreibt das frisch gelesene Konto in den Index. `speicher` ist eine eigene, lesende
    Verbindung zum Index."""

    def __init__(self, speicher: Speicher, angaben: Serverangaben,
                 pruefer: Callable[[str, str], Benutzer | None],
                 merke_konto: Callable[[Benutzer], None], *,
                 protokoll: Protokoll | None = None, uhr=time.time):
        self.angaben = angaben
        self._speicher = speicher
        self._pruefer = pruefer
        self._merke_konto = merke_konto
        self._uhr = uhr
        self.protokoll = protokoll or Protokoll(None)
        hoechstalter = angaben.hoechstalter_stunden * 3600 if angaben.hoechstalter_stunden > 0 else None
        self._sperre = threading.RLock()  # ordnet auch die Zugriffe auf die Verbindung zum Index
        self._rechte = AclPruefung(speicher, hoechstalter=hoechstalter, uhr=uhr, sperre=self._sperre)
        self._sitzungen: dict[str, Sitzung] = {}  # Prüfsumme des Sitzungsschlüssels -> Sitzung
        self._fehlversuche: dict[str, tuple[int, float]] = {}  # Name -> (Anzahl, letzter Versuch)

    @staticmethod
    def _summe(schluessel: str) -> str:
        return hashlib.sha256(schluessel.encode("utf-8")).hexdigest()

    def _ist_verwalter(self, benutzer: Benutzer) -> bool:
        return (benutzer.name in {n.lower() for n in self.angaben.verwalter}
                or bool(set(self.angaben.verwalter_gruppen) & benutzer.sids))

    # --- Anmelden und Abmelden ---------------------------------------------------
    def anmelden(self, name: str, kennwort: str) -> tuple[str, Sitzung]:
        """Prüft die Anmeldung und eröffnet eine Sitzung. Liefert den Sitzungsschlüssel
        (nur er öffnet die Sitzung, gespeichert wird seine Prüfsumme) und die Sitzung."""
        name = name.strip().lower()
        # Auch DOMÄNE\\name und name@domäne annehmen, geprüft wird nur der Name.
        name = name.rsplit("\\", 1)[-1].split("@", 1)[0]
        jetzt = self._uhr()
        unbekannt = Benutzer(name=name[:64] or "?", herkunft="domaene")
        with self._sperre:
            anzahl, zuletzt = self._fehlversuche.get(name, (0, 0.0))
            if anzahl >= FEHLVERSUCHE and jetzt - zuletzt < PAUSE_SEKUNDEN:
                self.protokoll.schreibe(unbekannt, "anmeldung", abgelehnt="zu viele Versuche")
                raise ZuVieleVersuche()
        if not NAME_ERLAUBT.fullmatch(name) or not kennwort:
            self.protokoll.schreibe(unbekannt, "anmeldung", abgelehnt="Name oder Kennwort falsch")
            raise AnmeldungAbgelehnt()
        benutzer = self._pruefer(name, kennwort)
        with self._sperre:
            if benutzer is None:
                anzahl = anzahl + 1 if jetzt - zuletzt < PAUSE_SEKUNDEN else 1
                self._fehlversuche[name] = (anzahl, jetzt)
            else:
                self._fehlversuche.pop(name, None)
        if benutzer is None:
            self.protokoll.schreibe(unbekannt, "anmeldung", abgelehnt="Name oder Kennwort falsch")
            raise AnmeldungAbgelehnt()
        self._merke_konto(benutzer)
        schluessel = secrets.token_urlsafe(32)
        sitzung = Sitzung(benutzer, self._ist_verwalter(benutzer),
                          jetzt + self.angaben.sitzung_stunden * 3600)
        with self._sperre:
            self._sitzungen = {s: z for s, z in self._sitzungen.items() if z.bis > jetzt}
            self._sitzungen[self._summe(schluessel)] = sitzung
        self.protokoll.schreibe(benutzer, "anmeldung")
        return schluessel, sitzung

    def abmelden(self, schluessel: str) -> None:
        with self._sperre:
            sitzung = self._sitzungen.pop(self._summe(schluessel), None)
        if sitzung is not None:
            self.protokoll.schreibe(sitzung.benutzer, "abmeldung")

    def sitzung(self, schluessel: str | None) -> Sitzung | None:
        """Die gültige Sitzung zu diesem Schlüssel. Gruppen und Sperre des Kontos kommen
        dabei aus dem Index: Sperrt der Rechteabgleich ein Konto, endet seine Sitzung."""
        if not schluessel:
            return None
        summe = self._summe(schluessel)
        with self._sperre:
            sitzung = self._sitzungen.get(summe)
            if sitzung is None:
                return None
            if sitzung.bis <= self._uhr():
                del self._sitzungen[summe]
                return None
            aktuell = verzeichnis_benutzer(self._speicher, sitzung.benutzer.name)
            if not aktuell.sid or aktuell.sid != sitzung.benutzer.sid:
                del self._sitzungen[summe]
                return None
        return Sitzung(aktuell, self._ist_verwalter(aktuell), sitzung.bis)

    # --- Rechte --------------------------------------------------------------------
    def darf_lesen(self, benutzer: Benutzer, rel_pfad: str) -> bool:
        return self._rechte.darf_lesen(benutzer, rel_pfad)

    def filter(self, benutzer: Benutzer) -> Callable[[str], bool]:
        return lambda rel_pfad: self._rechte.darf_lesen(benutzer, rel_pfad)

    def schliessen(self) -> None:
        self._speicher.schliessen()
