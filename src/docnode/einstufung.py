"""Die Entscheidung des Menschen: eine Stufe für Dateien oder Ordner festlegen.

Die Software schlägt nur vor. Erst diese Entscheidung macht aus dem Vorschlag
eine Klassifizierung. Jede Entscheidung wird mit Benutzer, Zeit, dem Stand der
Datei und dem damaligen Vorschlag angefügt und nie überschrieben.
"""

from __future__ import annotations

import time

from . import analyse, bericht, klassifizierung
from .speicher import Speicher
from .typen import Benutzer, Einstufung

HOECHSTENS = 5000  # so viele Ziele nimmt ein Aufruf


class EinstufungsFehler(ValueError):
    """Die Einstufung geht so nicht. Der Text ist für Menschen."""


def finde_stufe(schema, angabe: str) -> str:
    """Kennung zu einer Angabe, die Kennung oder Name sein darf."""
    gesucht = " ".join(angabe.casefold().split())
    for stufe in schema.stufen:
        if gesucht in (stufe.kennung, stufe.name.casefold()):
            return stufe.kennung
    namen = ", ".join(s.name for s in schema.stufen)
    raise EinstufungsFehler(f"Die Stufe „{angabe}“ gibt es nicht. Möglich sind: {namen}.")


def setze(
    speicher: Speicher,
    benutzer: Benutzer,
    ziel: str,
    pfade: list[str],
    stufe: str | None = None,
    *,
    vorschlag_uebernehmen: bool = False,
    anmerkung: str = "",
    jetzt: float | None = None,
    herkunft: str = "docnode",
) -> int:
    """Legt für die genannten Dateien oder Ordner eine Stufe fest.

    `stufe` None nimmt eine Einstufung zurück. Mit `vorschlag_uebernehmen`
    bekommt jedes Ziel die Stufe, die die Software dafür vorschlägt. Entweder
    alle Ziele sind gültig, oder es wird nichts geschrieben. Liefert die Zahl
    der geschriebenen Entscheidungen."""
    if ziel not in ("datei", "ordner"):
        raise EinstufungsFehler("Das Ziel muss „datei“ oder „ordner“ sein.")
    pfade = list(dict.fromkeys(p.strip().strip("/") if ziel == "ordner" else p.strip() for p in pfade))
    if not pfade or not all(pfade):
        raise EinstufungsFehler("Bitte mindestens eine Datei oder einen Ordner nennen.")
    if len(pfade) > HOECHSTENS:
        raise EinstufungsFehler(f"Höchstens {HOECHSTENS} Ziele auf einmal.")
    anmerkung = " ".join(anmerkung.split())[:500]
    schema = klassifizierung.lies(speicher)
    if stufe is not None and schema.rang(stufe) < 0:
        raise EinstufungsFehler(f"Die Stufe „{stufe}“ gibt es nicht.")
    if vorschlag_uebernehmen and stufe is not None:
        raise EinstufungsFehler("Entweder eine Stufe nennen oder den Vorschlag übernehmen, nicht beides.")

    analyse.analysiere(speicher)
    stand = bericht.erstelle(speicher)
    if ziel == "datei":
        bekannt = {d.pfad: d.vorschlag for d in stand.dokumente}
        pruefsummen = {e.rel_pfad: e.sha256 for e in speicher.inventar()}
    else:
        bekannt = {o.pfad: o.vorschlag for o in stand.ordner}
        pruefsummen = {}
    fremd = [p for p in pfade if p not in bekannt]
    if fremd:
        wort = "Diese Datei steht" if ziel == "datei" else "Diesen Ordner gibt es"
        raise EinstufungsFehler(f"{wort} nicht im Index: {fremd[0]}")
    gueltig = {(e.ziel, e.pfad): e.stufe for e in speicher.einstufungen()}
    zeit = jetzt or time.time()
    geschrieben = 0
    for pfad in pfade:
        neu = bekannt[pfad] if vorschlag_uebernehmen else stufe
        if vorschlag_uebernehmen and neu is None:
            continue  # ohne Text gibt es keinen Vorschlag
        if gueltig.get((ziel, pfad)) == neu:
            continue  # nichts zu ändern, der Verlauf soll keine Wiederholungen sammeln
        speicher.schreibe_einstufung(Einstufung(
            ziel=ziel, pfad=pfad, stufe=neu, von=benutzer.name, am=zeit,
            sha256=pruefsummen.get(pfad), vorschlag=bekannt[pfad], anmerkung=anmerkung,
            herkunft=herkunft))
        geschrieben += 1
    return geschrieben


def geltende_stufen(speicher: Speicher, pfade: list[str]) -> dict[str, str | None]:
    """Die bestätigte Stufe je Datei: die eigene, sonst die des nächsten Ordners darüber,
    sonst None. Vorschläge der Software zählen hier nicht."""
    schema = klassifizierung.lies(speicher)
    alle = [e for e in speicher.einstufungen() if schema.rang(e.stufe) >= 0]
    dateien = {e.pfad: e.stufe for e in alle if e.ziel == "datei"}
    ordner = {e.pfad: e.stufe for e in alle if e.ziel == "ordner"}
    ergebnis: dict[str, str | None] = {}
    for pfad in pfade:
        if pfad in dateien:
            ergebnis[pfad] = dateien[pfad]
        else:
            ergebnis[pfad] = next((ordner[o] for o in bericht._ordner_von(pfad) if o in ordner), None)
    return ergebnis


def cloud_stufen(speicher: Speicher, angaben: list[str] | tuple[str, ...]) -> tuple[str, ...]:
    """Kennungen zu den Stufen, die für ein Cloud-Modell freigegeben werden sollen
    (Angabe als Name oder Kennung). Fehler, wenn es eine Stufe nicht gibt."""
    schema = klassifizierung.lies(speicher)
    return tuple(dict.fromkeys(finde_stufe(schema, a) for a in angaben if a.strip()))


def fuer_cloud_frei(speicher: Speicher, pfade: list[str], stufen: tuple[str, ...]) -> set[str]:
    """Die Dateien, deren bestätigte Stufe für die Cloud freigegeben ist. Dateien ohne
    bestätigte Stufe gehören nie dazu."""
    if not stufen:
        return set()
    return {pfad for pfad, stufe in geltende_stufen(speicher, pfade).items() if stufe in stufen}
