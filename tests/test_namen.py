"""Namen natürlicher Personen: Anrede, Titel, Vornamen, Tabellen, Firmen und Straßen."""

import pytest

from docnode import namen


@pytest.mark.parametrize("zeile, erwartet", [
    ("Dr. Helga Stadlbauer, Am Sonnenhang 3, 4633 Oberweidach", ["Helga Stadlbauer"]),
    ("Karin und Johann Wiesinger", ["Karin und Johann Wiesinger"]),
    ("Sehr geehrte Frau Aigner,", ["Aigner"]),
    ("z. Hd. Herrn Ing. Josef Dallinger", ["Josef Dallinger"]),
    ("gez. Hans-Peter Huber", ["Hans-Peter Huber"]),
    ("Reisinger, Lukas | Monteur", ["Reisinger, Lukas"]),
    ("20311 | Stockinger Maria | Fliederweg 12", ["Stockinger Maria"]),
    ("00001 | Achleitner | Georg | Hochplattenstr. 3", ["Georg Achleitner"]),
    ("Familienname | Thaler", ["Thaler"]),
    ("Vorname Magdalena", ["Magdalena"]),
    ("Betreuer: Christoph Leeb · Tel. 0732 555 730-41", ["Christoph Leeb"]),
])
def test_erkennt_namen(zeile, erwartet):
    assert namen.finde_in_zeile(zeile) == erwartet


@pytest.mark.parametrize("zeile", [
    "Elektro Brandner GmbH",
    "Franz Kreuzmayr e.U.",
    "Sägewerk Franz Kogler",
    "Hans-Sachs-Straße 4",
    "Treffpunkt am Josef-Egger-Platz",
    "| Nachname | Vorname | Straße | PLZ | Ort",
    "Wimmer, ab 10/2024 Oltmanns",
    "Die Rechnung ist binnen 14 Tagen zu bezahlen.",
    "Maria Himmelfahrt ist der Betrieb geschlossen.",
])
def test_erkennt_keinen_namen(zeile):
    assert namen.finde_in_zeile(zeile) == []


def test_firma_und_anrede():
    assert namen.nennt_firma("Bäckerei Holzinger GmbH")
    assert namen.nennt_firma("Zahnarztpraxis")
    assert namen.nennt_firma("Bezirkshauptmannschaft Traunfeld")
    # Firmenwörter in E-Mail- und Webadressen zählen nicht
    assert not namen.nennt_firma("07243 555 01-0 · office@lindmoser-haustechnik.example")
    assert not namen.nennt_firma("Karin und Johann Wiesinger")
    assert namen.ist_anrede("Herrn") and namen.ist_anrede("Herrn Ing.") and not namen.ist_anrede("Herrn Huber")


def test_gleiche_person_in_anderer_schreibweise():
    assert namen.schluessel("Reisinger, Lukas") == namen.schluessel("Lukas Reisinger")


def test_verbindet_zeilen_nach_abkuerzungen():
    assert namen.verbinde_zeilen("Jahnstr.\n6 · 84489 Burghausen") == "Jahnstr. 6 · 84489 Burghausen"
    assert namen.verbinde_zeilen("Bernau a.\nChiemsee") == "Bernau a. Chiemsee"
    assert namen.verbinde_zeilen("Der Vertrag endet.\nNeuer Absatz") == "Der Vertrag endet.\nNeuer Absatz"
