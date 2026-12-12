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


# --- Windows-Rechte aus dem Index (Phase 3) ---------------------------------------

import pytest

from docnode import acl
from docnode.rechte import AclPruefung, AlleRegeln, verzeichnis_benutzer

ADMINS = "S-1-5-32-544"
JEDER = "S-1-1-0"
S_ANNA, S_DORA = "S-1-5-21-1-2-3-1103", "S-1-5-21-1-2-3-1106"
S_BUCH, S_PERSONAL = "S-1-5-21-1-2-3-1109", "S-1-5-21-1-2-3-1111"
LESEN = 0x1200A9
ANNA = Benutzer("anna", (S_BUCH, JEDER), "domaene", S_ANNA)
DORA = Benutzer("dora", (JEDER,), "domaene", S_DORA)


def _nur(*sids: str) -> bytes:
    return acl.baue(ADMINS, [(acl.ERLAUBEN, 0, LESEN, sid) for sid in sids])


@pytest.fixture
def rechte_index(tmp_path: Path) -> Speicher:
    """Index nur mit Rechten: Freigabe `daten` für alle, Ordner Buchhaltung nur für die
    Buchhaltung, und eine Datei mit weiten Rechten im verschlossenen Ordner Personal."""
    speicher = Speicher(tmp_path / "rechte.db", einbetter_name="keiner", mehrere_threads=True)
    speicher.setze_freigaberechte("daten", _nur(JEDER), 1000.0)
    speicher.setze_pfadrechte("daten/", {
        "daten/": _nur(JEDER),
        "daten/Allgemein/": _nur(JEDER),
        "daten/Allgemein/Hausordnung.txt": _nur(JEDER),
        "daten/Buchhaltung/": _nur(S_BUCH),
        "daten/Buchhaltung/Bilanz.txt": _nur(S_BUCH),
        "daten/Personal/": _nur(S_PERSONAL),
        "daten/Personal/Umzug.txt": _nur(JEDER),
    }, 1000.0)
    yield speicher
    speicher.schliessen()


def test_aclpruefung_filtert_nach_gruppe(rechte_index: Speicher):
    regel = AclPruefung(rechte_index)
    assert regel.darf_lesen(ANNA, "daten/Buchhaltung/Bilanz.txt")
    assert not regel.darf_lesen(DORA, "daten/Buchhaltung/Bilanz.txt")
    assert regel.darf_lesen(DORA, "daten/Allgemein/Hausordnung.txt")


def test_aclpruefung_im_zweifel_nein(rechte_index: Speicher):
    regel = AclPruefung(rechte_index)
    assert not regel.darf_lesen(ANNA, "daten/Allgemein/ohne_rechte.txt")  # nichts gespeichert
    assert not regel.darf_lesen(ANNA, "andere/Datei.txt")                 # Freigabe unbekannt
    assert not regel.darf_lesen(ANNA, "daten")
    assert not regel.darf_lesen(Benutzer("ich"), "daten/Allgemein/Hausordnung.txt")  # ohne SID
    rechte_index.setze_pfadrechte("kaputt/", {"kaputt/": _nur(JEDER), "kaputt/x.txt": b"Unsinn"}, 1000.0)
    rechte_index.setze_freigaberechte("kaputt", _nur(JEDER), 1000.0)
    assert not regel.darf_lesen(ANNA, "kaputt/x.txt")


def test_aclpruefung_streng_verlangt_lesbare_ordner(rechte_index: Speicher):
    assert not AclPruefung(rechte_index).darf_lesen(DORA, "daten/Personal/Umzug.txt")
    assert AclPruefung(rechte_index, streng=False).darf_lesen(DORA, "daten/Personal/Umzug.txt")


def test_aclpruefung_freigaberechte_begrenzen(rechte_index: Speicher):
    rechte_index.setze_freigaberechte("daten", _nur(S_BUCH), 1000.0)
    regel = AclPruefung(rechte_index)
    assert regel.darf_lesen(ANNA, "daten/Allgemein/Hausordnung.txt")
    assert not regel.darf_lesen(DORA, "daten/Allgemein/Hausordnung.txt")


def test_aclpruefung_ohne_freigaberechte(tmp_path: Path):
    speicher = Speicher(tmp_path / "r.db", einbetter_name="keiner")
    speicher.setze_pfadrechte("daten/", {"daten/": _nur(JEDER), "daten/a.txt": _nur(JEDER)}, 1000.0)
    assert not AclPruefung(speicher).darf_lesen(DORA, "daten/a.txt")
    assert AclPruefung(speicher, freigabe_pflicht=False).darf_lesen(DORA, "daten/a.txt")
    speicher.schliessen()


def test_aclpruefung_zu_alte_rechte_gelten_nicht(rechte_index: Speicher):
    frisch = AclPruefung(rechte_index, hoechstalter=3600, uhr=lambda: 1000.0 + 600)
    alt = AclPruefung(rechte_index, hoechstalter=3600, uhr=lambda: 1000.0 + 7200)
    assert frisch.darf_lesen(DORA, "daten/Allgemein/Hausordnung.txt")
    assert not alt.darf_lesen(DORA, "daten/Allgemein/Hausordnung.txt")


def test_abgleich_ersetzt_rechte_und_entfernt_verschwundene(rechte_index: Speicher):
    regel = AclPruefung(rechte_index)
    zahlen = rechte_index.setze_pfadrechte("daten/", {
        "daten/": _nur(JEDER),
        "daten/Buchhaltung/": _nur(S_BUCH),
        "daten/Buchhaltung/Bilanz.txt": _nur(ADMINS),  # der Buchhaltung entzogen
    }, 2000.0)
    assert zahlen == {"pfade": 3, "geaendert": 1, "entfernt": 4, "verschiedene": 3}
    assert not regel.darf_lesen(ANNA, "daten/Buchhaltung/Bilanz.txt")
    assert not regel.darf_lesen(DORA, "daten/Allgemein/Hausordnung.txt")
    assert rechte_index.pfadrechte(["daten/", "daten/Allgemein/"]).keys() == {"daten/"}


def test_gleiche_beschreibung_steht_nur_einmal_im_index(rechte_index: Speicher):
    staende = rechte_index.pfadrechte(["daten/", "daten/Allgemein/", "daten/Personal/Umzug.txt"])
    assert len({s.sha256 for s in staende.values()}) == 1
    assert rechte_index.db.execute("SELECT COUNT(*) FROM rechte_beschreibungen").fetchone()[0] == 3


def test_verzeichnis_benutzer_aus_dem_index(rechte_index: Speicher):
    rechte_index.setze_verzeichniskonto(ANNA, True, 1000.0)
    rechte_index.setze_verzeichniskonto(DORA, False, 1000.0)
    gelesen = verzeichnis_benutzer(rechte_index, "Anna")
    assert (gelesen.name, gelesen.sid, gelesen.sids, gelesen.herkunft) == ("anna", S_ANNA, ANNA.sids, "domaene")
    assert not verzeichnis_benutzer(rechte_index, "dora").sid       # gesperrt
    assert not verzeichnis_benutzer(rechte_index, "niemand").sid    # unbekannt
    assert not verzeichnis_benutzer(rechte_index, "anna", hoechstalter=60, uhr=lambda: 5000.0).sid


def test_index_ohne_rechtetabellen_zeigt_nichts(tmp_path: Path):
    import sqlite3

    pfad = tmp_path / "alt.db"
    Speicher(pfad, einbetter_name="keiner").schliessen()
    db = sqlite3.connect(pfad)
    for tabelle in ("pfad_rechte", "rechte_beschreibungen", "freigabe_rechte", "verzeichnis_konten"):
        db.execute(f"DROP TABLE {tabelle}")
    db.commit()
    db.close()
    speicher = Speicher(pfad, nur_lesen=True)
    assert not AclPruefung(speicher).darf_lesen(ANNA, "daten/a.txt")
    assert not verzeichnis_benutzer(speicher, "anna").sid
    speicher.schliessen()


def test_alle_regeln_verlangt_jede(rechte_index: Speicher):
    regel = AlleRegeln(OrdnerFreigabe(["andere"]), AclPruefung(rechte_index))
    assert not regel.darf_lesen(DORA, "daten/Allgemein/Hausordnung.txt")
    regel = AlleRegeln(OrdnerFreigabe(["daten"]), AclPruefung(rechte_index))
    assert regel.darf_lesen(DORA, "daten/Allgemein/Hausordnung.txt")
    assert not regel.darf_lesen(DORA, "daten/Buchhaltung/Bilanz.txt")
