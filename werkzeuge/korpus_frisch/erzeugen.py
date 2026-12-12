# -*- coding: utf-8 -*-
"""Erzeugt den frischen Testbestand (korpus_frisch/) und die Erwartung (einstufung_frisch.csv).

Aufruf: python werkzeuge/korpus_frisch/erzeugen.py [ZIELORDNER]   (Standard: testdaten/)
Deterministisch im Inhalt (fester Startwert in geruest.SAAT). Die Hüllen von DOCX, XLSX und PPTX
tragen Zeitstempel, die Dateien sind nach einem neuen Lauf also nicht bytegleich.

Dieser Bestand wurde geschrieben, ohne die Erkennung von docnode zu kennen. Wer ihn ändert,
nimmt ihm diese Eigenschaft: lieber einen neuen unabhängigen Bestand schreiben lassen.
Die Inhalte stehen in inhalt_1.py (öffentlich, intern), inhalt_2.py (vertraulich), inhalt_3.py (streng vertraulich).
Die Spalte personendaten entsteht aus den Hilfsfunktionen in geruest.py, durch die jede Personenangabe läuft.
"""
import csv
import os
import shutil
import sys

SKRIPTE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SKRIPTE)
HIER = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(SKRIPTE, "..", "..", "testdaten")
HIER = os.path.normpath(HIER)
import geruest  # noqa: E402
import inhalt_1, inhalt_2, inhalt_3  # noqa: E402,F401,E401

REIHENFOLGE = ["name", "wohnanschrift", "email", "telefon", "iban", "geburtsdatum", "sozialversicherung",
               "steuer_id", "ausweis", "entgelt", "gesundheit", "weltanschauung", "zugangsdaten"]
ORDNER = "korpus_frisch"


def main():
    wurzel = os.path.join(HIER, ORDNER)
    if os.path.isdir(wurzel):
        shutil.rmtree(wurzel)
    zeilen = []
    for pfad, stufe, anmerkung, f, opt in geruest.DOKS:
        geruest.ARTEN.clear()
        inhalt = f()
        arten = [a for a in REIHENFOLGE if a in geruest.ARTEN]
        assert set(arten) == geruest.ARTEN
        geruest.schreibe(wurzel, pfad, inhalt, opt)
        zeilen.append([f"{ORDNER}/{pfad}", stufe, ";".join(arten), "", "", anmerkung])
    zeilen.sort()
    with open(os.path.join(HIER, "einstufung_frisch.csv"), "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["datei", "stufe", "personendaten", "duplikat_gruppe", "duplikat_art", "anmerkung"])
        w.writerows(zeilen)
    # Gegenprobe: jede Zeile hat eine Datei und umgekehrt
    vorhanden = set()
    for d, _, dateien in os.walk(wurzel):
        for n in dateien:
            vorhanden.add(os.path.relpath(os.path.join(d, n), HIER).replace(os.sep, "/"))
    erwartet = {z[0] for z in zeilen}
    assert vorhanden == erwartet, (vorhanden ^ erwartet)
    assert len(erwartet) == len(zeilen), "doppelte Pfade"
    print(f"{len(zeilen)} Dokumente geschrieben")


if __name__ == "__main__":
    main()
