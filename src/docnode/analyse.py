"""Analyse nach dem Einlesen: personenbezogene Daten, Vorschlag der Stufe und
Merkmale für die Duplikatsuche, je Datei aus dem Text im Index.

Die Analyse liest nur den Index, nie den Quellordner, und braucht kein Netz. Sie
ist fortsetzbar: Analysiert wird, was noch keinen Befund hat oder mit einem
anderen Stand der Regeln analysiert wurde.
"""

from __future__ import annotations

import time
from itertools import groupby
from typing import Callable

from . import duplikate, klassifizierung, personendaten, vorschau
from .speicher import Speicher
from .typen import Befund, Klassifizierungsschema, Seite


def seiten_der_datei(speicher: Speicher, rel_pfad: str) -> list[Seite]:
    """Der Text einer Datei je Seite, aus den überlappenden Abschnitten zusammengesetzt."""
    abschnitte = speicher.abschnitte_der_datei(rel_pfad)
    return [Seite(nummer, vorschau.setze_zusammen(list(gruppe))[0])
            for nummer, gruppe in groupby(abschnitte, key=lambda a: a.seite)]


def analysiere_datei(speicher: Speicher, schema: Klassifizierungsschema, rel_pfad: str,
                     regelstand: str | None = None) -> Befund:
    seiten = seiten_der_datei(speicher, rel_pfad)
    funde = personendaten.finde(seiten)
    kennzeichnung = klassifizierung.finde_kennzeichnung(schema, seiten)
    stufe, gruende = klassifizierung.schlage_vor(schema, rel_pfad, seiten, funde, kennzeichnung)
    wortliste = duplikate.woerter("\n".join(s.text for s in seiten))
    return Befund(
        rel_pfad=rel_pfad,
        regelstand=regelstand or klassifizierung.regelstand(schema),
        vorschlag=stufe,
        gruende=tuple(gruende),
        personendaten=tuple(funde),
        kennzeichnung=kennzeichnung[0] if kennzeichnung else None,
        text_hash=duplikate.text_hash(wortliste),
        signatur=duplikate.signatur(wortliste),
        vektor=speicher.mittlerer_vektor(rel_pfad),
        analysiert=time.time(),
    )


def analysiere(speicher: Speicher, praefix: str = "",
               fortschritt: Callable[[int, int, str], None] | None = None) -> int:
    """Analysiert alle Dateien (eines Bereichs), deren Befund fehlt oder veraltet
    ist. Liefert die Zahl der analysierten Dateien."""
    schema = klassifizierung.lies(speicher)
    stand = klassifizierung.regelstand(schema)
    offen = speicher.ohne_befund(stand, praefix)
    for nummer, rel_pfad in enumerate(offen, start=1):
        speicher.speichere_befund(analysiere_datei(speicher, schema, rel_pfad, stand))
        if fortschritt:
            fortschritt(nummer, len(offen), rel_pfad)
    return len(offen)
