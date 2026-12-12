"""Erkennung personenbezogener Daten: Muster, Prüfziffern, Unkenntlichmachen."""

from datetime import date

import pytest

from docnode import personendaten
from docnode.typen import Seite


def arten(text: str) -> dict[str, int]:
    return {f.art: f.anzahl for f in personendaten.finde([Seite(1, text)], heute=date(2026, 1, 1))}


@pytest.mark.parametrize("text, art", [
    ("Rückfragen an office@lindmoser-haustechnik.example bitte.", "email"),
    ("Tel. 07243 555 01-0", "telefon"),
    ("Mobil: +43 664 555 12 34", "telefon"),
    ("Stockinger Maria | 0664 555 62 40 | Gastherme", "telefon"),
    ("IBAN AT61 9999 0000 0481 2200", "iban"),
    ("Herr Lukas Reisinger, geboren am 14.07.1996", "geburtsdatum"),
    ("*17.06.1998 in Wels, ledig", "geburtsdatum"),
    ("SV-Nr. 1234 140796", "sozialversicherung"),
    ("Versicherungsnummer 65 170839 J 008", "sozialversicherung"),
    ("Steuer-ID: 48 205 917 364", "steuer_id"),
    ("Reisepass Nr. P1234567", "ausweis"),
    ("Der monatliche Bruttolohn beträgt 3.120,00 EUR.", "entgelt"),
    ("Frau Sommer erhält 4.100 Euro brutto im Monat.", "entgelt"),
    ("wohnhaft Mühlbachstraße 22, 4633 Oberweidach", "wohnanschrift"),
    ("Passwort: Kupfer-Fitting-28mm!", "zugangsdaten"),
    ("Bereitschaftshandy SIM-PIN 7731", "zugangsdaten"),
    ("Krankmeldung vom 03.03.2024, arbeitsunfähig bis 10.03.", "gesundheit"),
    ("Gewerkschaftsbeitrag wird einbehalten", "weltanschauung"),
])
def test_erkennt(text, art):
    assert art in arten(text)


@pytest.mark.parametrize("text", [
    "Rechnungsnummer 2024-03187 vom 12.03.2024, zahlbar binnen 14 Tagen.",
    "Artikel 4410 220815 Kupferrohr 15 mm, 120 Stk.",  # zehn Ziffern, aber keine gültige Prüfziffer
    "Die PIN hat nur Gerhard im Kopf.",
    "Lohnkosten laut Kalkulation 1.200,00 EUR",
    "Das Angebot gilt bis 31.12.2024.",
])
def test_erkennt_nichts(text):
    assert arten(text) == {}


def test_svnr_pruefziffer():
    # 123 + Prüfziffer + 140796: 1*3 + 2*7 + 3*9 + 1*5 + 4*8 + 0*4 + 7*2 + 9*1 + 6*6 = 140, 140 % 11 = 8
    assert personendaten.svnr_gueltig("1238140796")
    assert not personendaten.svnr_gueltig("1237140796")
    assert "sozialversicherung" in arten("Achleitner | 1238 140796 | Büro")  # ohne Stichwort
    assert "sozialversicherung" not in arten("Achleitner | 1237 140796 | Büro")


def test_geburtsdaten_in_einer_spalte():
    text = "Name | Geburtsdatum | Eintritt\nA | 18.04.1971 | 01.07.2015\nB | 27.09.1978 | 01.03.2024"
    # Die Eintrittsdaten zählen nicht: Wer 2015 geboren wäre, ist 2026 noch keine 14.
    assert arten(text)["geburtsdatum"] == 2


def test_spalten_fuer_entgelt_und_zugangsdaten():
    assert "entgelt" in arten("Name | Brutto | Netto\nA | 3450 | 2407.58")
    assert "zugangsdaten" in arten("Kennzeichen | Karte | PIN\nTF-482 KT | 7001 | 3906")


def test_gleiche_werte_zaehlen_einmal_und_seiten_werden_genannt():
    seiten = [Seite(1, "IBAN AT61 9999 0000 0481 2200"), Seite(2, "nichts"),
              Seite(3, "IBAN AT619999000004812200 und IBAN DE02 9999 0000 0532 0130 00")]
    fund = next(f for f in personendaten.finde(seiten) if f.art == "iban")
    assert (fund.anzahl, fund.seiten) == (2, (1, 3))


def test_beispiel_ist_unkenntlich():
    fund = personendaten.finde([Seite(1, "IBAN AT61 9999 0000 0481 2200, max.muster@firma.example")])
    beispiele = {f.art: f.beispiel for f in fund}
    assert beispiele["iban"] == "AT•• •••• •••• •••• ••00"
    assert beispiele["email"] == "m•••@firma.example"
    assert "9999" not in beispiele["iban"]


def test_schwere_und_bezeichnung():
    assert personendaten.schwere("gesundheit") == "besonders"
    assert personendaten.schwere("email") == "normal"
    assert personendaten.bezeichnung("iban").startswith("Bankverbindung")
    assert set(personendaten.SCHWEREN) == {s for _, s in personendaten.ARTEN.values()}


def test_namen_und_anschriften_kommen_dazu():
    gefunden = arten("Herrn\nLukas Reisinger\nMühlbachstraße 22\n4633 Oberweidach\n\nSehr geehrter Herr Reisinger,")
    assert gefunden["wohnanschrift"] == 1
    assert gefunden["name"] == 2  # „Lukas Reisinger“ und „Reisinger“ sind verschiedene Schreibweisen
    fund = next(f for f in personendaten.finde([Seite(1, "Frau Maria Stockinger")]) if f.art == "name")
    assert "Stockinger" not in fund.beispiel and personendaten.schwere("name") == "normal"


def test_abrechnung_ohne_waehrung_und_steuer_id_in_spalte():
    text = ("Lohnabrechnung Oktober 2026\nLohnart Bezeichnung Betrag\n1000 Gehalt Werkstattleiter 4.620,00\n"
            "Steuer-ID SV-Nummer\n41256390970 13 150872 H 198")
    gefunden = arten(text)
    assert "entgelt" in gefunden and "steuer_id" in gefunden
    assert "entgelt" not in arten("Lohnabrechnung: Bitte bis Freitag die Stunden melden.")
    assert "steuer_id" not in arten("Kundennummer 41256390970")
