"""Wohnanschriften: Adressblock, eine Zeile, Tabelle, Formular. Firmen zählen nicht."""

import pytest

from docnode import anschriften


@pytest.mark.parametrize("text, erwartet", [
    # Adressblock ohne jedes Stichwort
    ("Herrn\nLukas Reisinger\nMühlbachstraße 22\n4633 Oberweidach", "Mühlbachstraße 22, 4633 Oberweidach"),
    ("Familie\nKarin und Johann Wiesinger\nObstgartenweg 7\n4633 Oberweidach", "Obstgartenweg 7, 4633 Oberweidach"),
    # Absenderzeile der Firma darüber gehört nicht zum Empfänger
    ("Lindmoser GmbH, Gewerbepark 14, 4633 Oberweidach\nHerrn\nLukas Reisinger\nMühlbachstraße 22\n4633 Oberweidach",
     "Mühlbachstraße 22, 4633 Oberweidach"),
    ("07243 555 01-0 · office@lindmoser-haustechnik.example\nFamilie\nKarin Wiesinger\nObstgartenweg 7\n4633 Oberweidach",
     "Obstgartenweg 7, 4633 Oberweidach"),
    # in einer Zeile
    ("Dr. Helga Stadlbauer, Am Sonnenhang 3, 4633 Oberweidach (im Folgenden: Vermieterin)",
     "Am Sonnenhang 3, 4633 Oberweidach"),
    ("Frau Anna Gruber, Hauptstraße 5, Stiege 2/Tür 5, 6330 Kufstein", "Hauptstraße 5, 6330 Kufstein"),
    ("Daniel Wiesinger\nJahnstr.\n6 · 84489 Burghausen", "Jahnstr. 6, 84489 Burghausen"),
    # c/o
    ("Christine Neumayr\nc/o Fam.\nWeber\nTannenweg 12\n83098 Brannenburg", "Tannenweg 12, 83098 Brannenburg"),
    # Tabellen: Name in derselben Zeile oder Personenspalten im Kopf
    ("Kd.-Nr. | Name | Straße | Ort\n20311 | Stockinger Maria | Fliederweg 12 | 4633 Oberweidach",
     "Fliederweg 12, 4633 Oberweidach"),
    ("Nr. | Nachname | Vorname | Straße | PLZ | Ort\n7 | Thaler | Xenia | Dorf 18 | 6342 | Niederndorf",
     "Dorf 18, 6342 Niederndorf"),
    # Formulare mit Feldnamen
    ("Kontoinhaberin Maria Stockinger\nStraße Fliederweg 12\nPLZ und Ort 4633 Oberweidach",
     "Fliederweg 12, 4633 Oberweidach"),
    ("Geburtsdatum | 02.02.1988\nAnschrift | Welser Straße 41/3, 4633 Oberweidach",
     "Welser Straße 41/3, 4633 Oberweidach"),
    # Stichwort
    ("wohnhaft in Hofmark 31, 4633 Oberweidach", "Hofmark 31, 4633 Oberweidach"),
])
def test_erkennt_wohnanschrift(text, erwartet):
    assert erwartet in anschriften.finde(text)


@pytest.mark.parametrize("text", [
    "Lindmoser Haustechnik GmbH\nHeizung · Sanitär · Lüftung · Elektro\nGewerbepark 14, 4633 Oberweidach",
    "Bäckerei Holzinger GmbH\nz. Hd. Herrn Paul Holzinger\nMarktplatz 11\n4633 Oberweidach",
    "Gasthof Zur Linde\nFranz Kreuzmayr e.U.\nKirchenplatz 2\n4634 Thalberg an der Traun",
    "Zahnarztpraxis\nDr. med. dent. Bernhard Aigner\nStadtplatz 4\n4633 Oberweidach",
    "Stögmüller IT e.U., Inhaber Clemens Stögmüller, Bahnhofstraße 8, 4633 Oberweidach",
    "Arbeitgeber: Elektro Stelzhammer GmbH\nRottfeldstraße 9, 94060 Pocking",
    "Firma | Ansprechpartner | Straße | PLZ | Ort\nHolz Reiter | Sepp Reiter | Industriestr. 4 | 83022 | Rosenheim",
    "Lieferung an Baustelle Am Anger 3, 83224 Grassau",
    "Bezirkshauptmannschaft Traunfeld\nAnlagenabteilung\nSchlossplatz 1, 4630 Traunfeld",
    # Aufzählung in einem Merkblatt, keine Anschrift
    "Dazu gehören Wohnanschrift, Telefonnummer, Geburtsdatum und Bankverbindung.",
    "Rechnung 2024, zahlbar bis 12.03.2024 Skonto 2 %",
])
def test_firmen_und_behoerden_zaehlen_nicht(text):
    assert anschriften.finde(text) == []


def test_dieselbe_anschrift_einer_firma_zaehlt_nirgends():
    text = ("Tischlerei Huber GmbH, Dorfstraße 5, 83224 Grassau\n\n"
            "Mit freundlichen Grüßen\n\nMax Huber\nDorfstraße 5\n83224 Grassau")
    assert anschriften.finde(text) == []
