"""Rechteabgleich: Windows-Rechte und Konten der Domäne in den Index übernehmen.

Dieser Teil läuft im Hauptprozess hinter der Netzsperre. Er startet den Hilfsprozess
`rechte_leser.py`, der als einziger mit Dateiserver und Verzeichnis spricht, nimmt
dessen Zeilen entgegen und schreibt sie in den Index. Danach filtert
`rechte.AclPruefung` jede Abfrage aus diesen Daten.

Im Zweifel bleibt der alte Stand: Eine Freigabe wird nur übernommen, wenn sie
vollständig gelesen wurde. Bricht der Lauf ab, behalten ihre Pfade die alten Rechte
samt altem Zeitstempel. Über `AclPruefung(hoechstalter=...)` werden zu alte Rechte
unsichtbar.
"""

from __future__ import annotations

import base64
import json
import os
import subprocess
import sys
import threading
import time
import tomllib
from dataclasses import asdict
from pathlib import Path

from .rechte_leser import KENNWORT_VARIABLE
from .speicher import Speicher
from .typen import (
    Abgleichsauftrag,
    Abgleichsergebnis,
    Benutzer,
    Freigabequelle,
    Serverangaben,
    Verzeichnisquelle,
)

# Jeder darf lesen: Sicherheitsbeschreibung für eine von Hand als offen eingetragene Freigabe.
_SID_JEDER = "S-1-1-0"
_STAPEL = 5000  # so viele Pfade höchstens im Speicher, bevor sie in den Index gehen


class EinstellungsFehler(ValueError):
    pass


def lade_einstellungen(pfad: Path | str) -> tuple[Abgleichsauftrag, Path | None]:
    """Liest die Einstellungen (TOML). Liefert den Auftrag und den Pfad der Kennwortdatei,
    falls eine genannt ist. Aufbau siehe `docs/rechtepruefung.md`."""
    pfad = Path(pfad)
    try:
        roh = tomllib.loads(pfad.read_text(encoding="utf-8"))
    except OSError as fehler:
        raise EinstellungsFehler(f"Einstellungen {pfad} nicht lesbar: {fehler}") from fehler
    except tomllib.TOMLDecodeError as fehler:
        raise EinstellungsFehler(f"Einstellungen {pfad} sind kein gültiges TOML: {fehler}") from fehler
    if "kennwort" in roh:
        raise EinstellungsFehler(
            "Das Kennwort gehört nicht in die Einstellungen. Bitte die Umgebungsvariable "
            f"{KENNWORT_VARIABLE} setzen oder kennwort_datei angeben.")
    try:
        freigaben = []
        for eintrag in roh.get("freigabe", []):
            quelle = Freigabequelle(
                kennung=str(eintrag["kennung"]), server=str(eintrag["server"]),
                freigabe=str(eintrag["freigabe"]),
                freigaberechte=str(eintrag.get("freigaberechte", "lesen")),
                port=int(eintrag.get("port", 445)))
            if quelle.freigaberechte not in ("lesen", "jeder"):
                raise EinstellungsFehler(
                    f"Freigabe {quelle.kennung}: freigaberechte muss \"lesen\" oder \"jeder\" sein.")
            if not quelle.kennung or "/" in quelle.kennung:
                raise EinstellungsFehler(f"Ungültige Kennung: {quelle.kennung!r}")
            freigaben.append(quelle)
        verzeichnis = None
        if "verzeichnis" in roh:
            v = roh["verzeichnis"]
            verzeichnis = Verzeichnisquelle(
                server=str(v["server"]), basis=str(v["basis"]),
                zertifikat_pruefen=bool(v.get("zertifikat_pruefen", True)),
                ca_datei=str(v["ca_datei"]) if v.get("ca_datei") else None,
                konten=tuple(str(k) for k in v.get("konten", ())),
                zusatz_sids=tuple(str(s) for s in v.get("zusatz_sids", ())),
                port=int(v.get("port", 636)))
        auftrag = Abgleichsauftrag(konto=str(roh["konto"]), domaene=str(roh["domaene"]),
                                   freigaben=tuple(freigaben), verzeichnis=verzeichnis)
    except KeyError as fehler:
        raise EinstellungsFehler(f"In den Einstellungen fehlt die Angabe {fehler}.") from fehler
    if len({f.kennung for f in freigaben}) != len(freigaben):
        raise EinstellungsFehler("Jede Kennung darf nur einmal vorkommen.")
    if not freigaben and verzeichnis is None:
        raise EinstellungsFehler("Die Einstellungen nennen weder eine Freigabe noch ein Verzeichnis.")
    datei = roh.get("kennwort_datei")
    return auftrag, (pfad.parent / datei if datei else None)


def lade_serverangaben(pfad: Path | str) -> Serverangaben:
    """Der Abschnitt `[server]` der Einstellungen für den Firmenbetrieb."""
    pfad = Path(pfad)
    try:
        roh = tomllib.loads(pfad.read_text(encoding="utf-8")).get("server", {})
    except (OSError, tomllib.TOMLDecodeError) as fehler:
        raise EinstellungsFehler(f"Einstellungen {pfad} nicht lesbar: {fehler}") from fehler
    bekannt = set(Serverangaben.__dataclass_fields__)
    fremd = sorted(set(roh) - bekannt)
    if fremd:
        raise EinstellungsFehler(f"Unbekannte Angaben im Abschnitt [server]: {', '.join(fremd)}")
    listen = ("rechner_namen", "verwalter", "verwalter_gruppen")
    try:
        werte = {k: (tuple(str(x) for x in v) if k in listen else v) for k, v in roh.items()}
        for name in ("tls_zertifikat", "tls_schluessel"):
            if werte.get(name):
                werte[name] = str(pfad.parent / werte[name])
        angaben = Serverangaben(**werte)
        float(angaben.abgleich_minuten), float(angaben.hoechstalter_stunden), int(angaben.port)
    except (TypeError, ValueError) as fehler:
        raise EinstellungsFehler(f"Abschnitt [server] ist fehlerhaft: {fehler}") from fehler
    if bool(angaben.tls_zertifikat) != bool(angaben.tls_schluessel):
        raise EinstellungsFehler("tls_zertifikat und tls_schluessel gehören zusammen.")
    if angaben.tls_zertifikat and angaben.ohne_tls:
        raise EinstellungsFehler("Entweder ein Zertifikat angeben oder ohne_tls = true, nicht beides.")
    if not angaben.verwalter and not angaben.verwalter_gruppen:
        raise EinstellungsFehler(
            "Im Abschnitt [server] fehlt, wer docnode verwalten darf (verwalter oder verwalter_gruppen).")
    return angaben


class Rechtetakt:
    """Wiederholt den Rechteabgleich im Hintergrund, solange der Dienst läuft."""

    def __init__(self, db_pfad: Path | str, auftrag: Abgleichsauftrag, kennwort: str, minuten: float, *,
                 abgleich=None):
        self._db_pfad = str(db_pfad)
        self._auftrag = auftrag
        self._kennwort = kennwort
        self._sekunden = minuten * 60
        self._abgleich = abgleich or gleiche_ab
        self._stopp = threading.Event()
        self._wecker = threading.Event()
        self._faden: threading.Thread | None = None
        self._sperre = threading.Lock()
        self._stand: dict = {"zeit": None, "fehler": [], "freigaben": {}, "konten": 0, "laeuft": False}

    def starten(self) -> None:
        if self._faden is None and self._sekunden > 0:
            self._faden = threading.Thread(target=self._laufe, name="docnode-rechte", daemon=True)
            self._faden.start()

    def jetzt(self) -> bool:
        """Zieht den nächsten Abgleich vor. Falsch, wenn kein Takt läuft oder schon einer arbeitet."""
        with self._sperre:
            if self._faden is None or self._stand["laeuft"]:
                return False
            self._stand["laeuft"] = True
        self._wecker.set()
        return True

    def stoppen(self) -> None:
        self._stopp.set()
        self._wecker.set()
        if self._faden is not None:
            self._faden.join(timeout=10)

    def stand(self) -> dict:
        with self._sperre:
            return dict(self._stand)

    def einmal(self) -> Abgleichsergebnis:
        """Ein Abgleich mit eigener Verbindung zum Index."""
        with self._sperre:
            self._stand["laeuft"] = True
        speicher = Speicher(self._db_pfad)
        try:
            ergebnis = self._abgleich(speicher, self._auftrag, self._kennwort)
        except Exception as fehler:  # der Dienst läuft weiter, der Fehler steht im Stand
            ergebnis = Abgleichsergebnis(fehler=[f"Abgleich abgebrochen ({type(fehler).__name__}: {fehler})"])
        finally:
            speicher.schliessen()
        with self._sperre:
            self._stand = {"zeit": time.time(), "fehler": list(ergebnis.fehler),
                           "freigaben": dict(ergebnis.freigaben), "konten": ergebnis.konten,
                           "laeuft": False}
        return ergebnis

    def _laufe(self) -> None:
        while not self._stopp.is_set():
            self._wecker.clear()
            self.einmal()
            self._wecker.wait(self._sekunden)


def lies_kennwort(kennwort_datei: Path | None) -> str:
    """Kennwort des Dienstkontos aus der Umgebung oder aus der Kennwortdatei."""
    kennwort = os.environ.get(KENNWORT_VARIABLE, "")
    if not kennwort and kennwort_datei is not None:
        try:
            kennwort = kennwort_datei.read_text(encoding="utf-8").strip()
        except OSError as fehler:
            raise EinstellungsFehler(f"Kennwortdatei {kennwort_datei} nicht lesbar: {fehler}") from fehler
    if not kennwort:
        raise EinstellungsFehler(
            f"Kein Kennwort für das Dienstkonto. Bitte {KENNWORT_VARIABLE} setzen oder in den "
            "Einstellungen kennwort_datei angeben.")
    return kennwort


def _offen() -> bytes:
    from . import acl

    return acl.baue("S-1-5-32-544", [(acl.ERLAUBEN, 0, 0x1200A9, _SID_JEDER)])


def gleiche_ab(speicher: Speicher, auftrag: Abgleichsauftrag, kennwort: str, *,
               befehl: list[str] | None = None, uhr=time.time) -> Abgleichsergebnis:
    """Startet den Hilfsprozess und schreibt, was er liest, in den Index.

    `befehl` ersetzt in Tests den Hilfsprozess."""
    ergebnis = Abgleichsergebnis()
    quellen = {f.kennung: f for f in auftrag.freigaben}
    umgebung = dict(os.environ)
    umgebung[KENNWORT_VARIABLE] = kennwort
    umgebung["PYTHONIOENCODING"] = "utf-8"
    prozess = subprocess.Popen(
        befehl or [sys.executable, "-m", "docnode.rechte_leser"], env=umgebung,
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    eingabe = json.dumps(asdict(auftrag)).encode("utf-8")
    try:
        prozess.stdin.write(eingabe)
        prozess.stdin.close()
    except BrokenPipeError:
        pass

    lauf = uhr()  # ein Zeitstempel für alles, was dieser Lauf liest
    stapel: dict[str, dict[str, bytes]] = {}
    freigaberechte: dict[str, bytes] = {}
    gesehen: dict[str, int] = {}
    konten: list[str] = []

    def leere(kennung: str) -> None:
        if stapel.get(kennung):
            speicher.merke_pfadrechte(lauf, {f"{kennung}/{p}": d for p, d in stapel[kennung].items()})
            stapel[kennung] = {}

    speicher.beginne_rechteabgleich(lauf)
    try:
        for roh in prozess.stdout:
            try:
                zeile = json.loads(roh)
                art = zeile["art"]
                if art == "pfad" and zeile["kennung"] in quellen:
                    kennung = zeile["kennung"]
                    stapel.setdefault(kennung, {})[zeile["pfad"]] = base64.b64decode(zeile["daten"])
                    gesehen[kennung] = gesehen.get(kennung, 0) + 1
                    if len(stapel[kennung]) >= _STAPEL:
                        leere(kennung)
                elif art == "freigaberechte" and zeile["kennung"] in quellen:
                    freigaberechte[zeile["kennung"]] = base64.b64decode(zeile["daten"])
                elif art == "freigabe_ende" and zeile["kennung"] in quellen:
                    kennung = zeile["kennung"]
                    leere(kennung)
                    zahlen = speicher.uebernimm_pfadrechte(kennung + "/", lauf)
                    zahlen.update(sekunden=zeile.get("sekunden", 0.0), nicht_lesbar=zeile.get("fehler", 0))
                    if quellen[kennung].freigaberechte == "jeder":
                        speicher.setze_freigaberechte(kennung, _offen(), lauf)
                        zahlen["freigaberechte"] = "von Hand: jeder"
                    elif kennung in freigaberechte:
                        speicher.setze_freigaberechte(kennung, freigaberechte[kennung], lauf)
                        zahlen["freigaberechte"] = "vom Server gelesen"
                    else:
                        zahlen["freigaberechte"] = "nicht gelesen"
                    ergebnis.freigaben[kennung] = zahlen
                elif art == "konto":
                    benutzer = Benutzer(name=str(zeile["name"]).lower(), gruppen=tuple(zeile["gruppen"]),
                                        herkunft="domaene", sid=str(zeile["sid"]))
                    speicher.setze_verzeichniskonto(benutzer, bool(zeile["aktiv"]), lauf)
                    konten.append(benutzer.name)
                    ergebnis.konten += 1
                    ergebnis.konten_gesperrt += not zeile["aktiv"]
                elif art == "konten_ende":
                    if zeile.get("vollstaendig"):
                        ergebnis.konten_entfernt = speicher.sperre_andere_verzeichniskonten(konten, lauf)
                elif art == "fehler":
                    ergebnis.fehler.append(f"{zeile.get('bereich', '?')}: {zeile.get('meldung', '')}")
            except (ValueError, KeyError, TypeError) as fehler:
                ergebnis.fehler.append(f"Zeile des Hilfsprozesses nicht lesbar ({type(fehler).__name__})")
        meldungen = prozess.stderr.read().decode("utf-8", "replace").strip()
        code = prozess.wait()
    finally:
        if prozess.poll() is None:
            prozess.kill()
        speicher.verwirf_rechteabgleich(lauf)  # Reste nicht fertig gelesener Freigaben
    if code != 0:
        letzte = meldungen.splitlines()[-1][-400:] if meldungen else f"Code {code}"
        ergebnis.fehler.append(f"Hilfsprozess: {letzte}")
    for kennung in quellen:
        if kennung not in ergebnis.freigaben and not any(f.startswith(kennung + ":") for f in ergebnis.fehler):
            ergebnis.fehler.append(f"{kennung}: nicht vollständig gelesen, der alte Stand bleibt")
    return ergebnis
