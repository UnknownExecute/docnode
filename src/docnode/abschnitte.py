"""Schritt 3: Text in Abschnitte teilen, mit Verweis auf die Seite."""

from __future__ import annotations

import re

from .typen import Abschnitt, Seite

MAX_ZEICHEN = 1200
UEBERLAPPUNG = 200

_ABSATZ = re.compile(r"\n\s*\n")
_SATZENDE = re.compile(r"(?<=[.!?;:])\s+")
_LEERRAUM = re.compile(r"[ \t ]+")
_TRENNSTRICH = re.compile(r"(\w)-\n(\w)")


def bereinige(text: str) -> str:
    """Silbentrennung am Zeilenende auflösen und Leerraum vereinheitlichen."""
    text = text.replace("\r\n", "\n").replace("\r", "\n").replace("\x00", "")
    text = _TRENNSTRICH.sub(r"\1\2", text)
    zeilen = [_LEERRAUM.sub(" ", z).strip() for z in text.split("\n")]
    return "\n".join(zeilen).strip()


def _einheiten(text: str, max_zeichen: int) -> list[str]:
    """Zerlegt in Stücke, die jeweils höchstens max_zeichen lang sind:
    zuerst Absätze, zu lange Absätze in Sätze, zu lange Sätze in Wörter."""
    einheiten: list[str] = []
    for absatz in _ABSATZ.split(text):
        absatz = absatz.strip()
        if not absatz:
            continue
        if len(absatz) <= max_zeichen:
            einheiten.append(absatz)
            continue
        for satz in _SATZENDE.split(absatz):
            satz = satz.strip()
            if not satz:
                continue
            if len(satz) <= max_zeichen:
                einheiten.append(satz)
                continue
            stueck = ""
            for wort in satz.split():
                while len(wort) > max_zeichen:  # Zeichenketten ohne Leerzeichen
                    if stueck:
                        einheiten.append(stueck)
                        stueck = ""
                    einheiten.append(wort[:max_zeichen])
                    wort = wort[max_zeichen:]
                if stueck and len(stueck) + 1 + len(wort) > max_zeichen:
                    einheiten.append(stueck)
                    stueck = wort
                else:
                    stueck = f"{stueck} {wort}".strip()
            if stueck:
                einheiten.append(stueck)
    return einheiten


def bilde_abschnitte(
    seiten: list[Seite],
    max_zeichen: int = MAX_ZEICHEN,
    ueberlappung: int = UEBERLAPPUNG,
) -> list[Abschnitt]:
    """Bildet je Seite Abschnitte von höchstens max_zeichen Zeichen.

    Aufeinanderfolgende Abschnitte einer Seite überlappen sich um bis zu
    `ueberlappung` Zeichen, damit Aussagen an der Schnittkante auffindbar bleiben.
    """
    if ueberlappung >= max_zeichen:
        raise ValueError("ueberlappung muss kleiner als max_zeichen sein")
    abschnitte: list[Abschnitt] = []
    for seite in seiten:
        einheiten = _einheiten(bereinige(seite.text), max_zeichen)
        aktuell: list[str] = []
        laenge = 0
        neu_seit_schnitt = 0

        def abschliessen() -> None:
            abschnitte.append(Abschnitt(seite.nummer, len(abschnitte), "\n".join(aktuell)))

        for einheit in einheiten:
            if aktuell and laenge + 1 + len(einheit) > max_zeichen:
                abschliessen()
                # Überlappung: so viele letzte Einheiten mitnehmen, wie passen
                mitnahme: list[str] = []
                summe = 0
                for alt in reversed(aktuell):
                    if summe + len(alt) + 1 > ueberlappung:
                        break
                    mitnahme.insert(0, alt)
                    summe += len(alt) + 1
                if summe + len(einheit) > max_zeichen:
                    mitnahme, summe = [], 0
                aktuell = mitnahme
                laenge = max(summe - 1, 0)
                neu_seit_schnitt = 0
            aktuell.append(einheit)
            laenge += len(einheit) + (1 if laenge else 0)
            neu_seit_schnitt += 1
        if aktuell and neu_seit_schnitt:
            abschliessen()
    return abschnitte
