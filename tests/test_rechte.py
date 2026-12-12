"""Rechteprüfung für Abfragen von außen und der Filter in der Suche."""

from __future__ import annotations

from pathlib import Path

from docnode.einbettung import HashEinbetter
from docnode.rechte import OrdnerFreigabe, angemeldeter_benutzer
from docnode.speicher import Speicher
from docnode.suche import suche, suche_dokumente
from docnode.typen import Benutzer

ICH = Benutzer("ich")


def test_ordnerfreigabe_ohne_einschraenkung_erlaubt_alles():
    regel = OrdnerFreigabe()
    assert regel.darf_lesen(ICH, "korpus/a.pdf") and regel.darf_lesen(ICH, "a.pdf")


def test_ordnerfreigabe_laesst_nur_genannte_ordner_durch():
    regel = OrdnerFreigabe(["korpus"])
    assert regel.darf_lesen(ICH, "korpus/vertraege/a.pdf")
    assert not regel.darf_lesen(ICH, "privat/gehalt.txt")
    assert not regel.darf_lesen(ICH, "korpus-2/a.pdf")
    assert not regel.darf_lesen(ICH, "korpus")  # kein Pfad in einem Ordner
    assert not regel.darf_lesen(ICH, "a.pdf")
    assert not OrdnerFreigabe([]).darf_lesen(ICH, "korpus/a.pdf")


def test_angemeldeter_benutzer_hat_namen():
    benutzer = angemeldeter_benutzer()
    assert benutzer.name and benutzer.herkunft == "einzelplatz"


def test_suche_filtert_vor_der_rangfolge(dienst_index: Path):
    speicher = Speicher(dienst_index, nur_lesen=True)
    einbetter = HashEinbetter()
    try:
        for funktion in (suche, suche_dokumente):
            alle = funktion(speicher, einbetter, "Gehaltsliste Sommer brutto", k=5)
            assert alle[0].rel_pfad == "privat/gehalt.txt"
            gefiltert = funktion(speicher, einbetter, "Gehaltsliste Sommer brutto", k=5,
                                 erlaubt=lambda pfad: pfad.startswith("korpus/"))
            assert gefiltert and all(t.rel_pfad.startswith("korpus/") for t in gefiltert)
            # Ohne Filter bleibt alles wie bisher.
            assert [t.abschnitt_id for t in funktion(speicher, einbetter, "Kupferrohr", k=5)] == \
                   [t.abschnitt_id for t in funktion(speicher, einbetter, "Kupferrohr", k=5,
                                                     erlaubt=lambda pfad: True)]
    finally:
        speicher.schliessen()
