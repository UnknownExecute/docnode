"""Abgleich: Hat sich im Quellordner etwas geändert?

Der Vergleich ist billig. Er liest keine Datei, sondern nur Größe und
Änderungsdatum (stat) und hält sie gegen den Index. Erst wenn sich etwas
unterscheidet, startet der Dienst die Pipeline, die dann mit Prüfsummen arbeitet.
Netzlaufwerke melden Änderungen nicht zuverlässig, deshalb läuft dieser Abgleich
regelmäßig und nicht nur nach einer Meldung der Dateiüberwachung.
"""

from __future__ import annotations

import os
import stat
from pathlib import Path

from .einlesen import UNTERSTUETZT
from .typen import Abgleichsbefund, DateiEintrag


def stand_im_ordner(ordner: Path) -> dict[str, tuple[int, float]]:
    """Relativer Pfad -> (Größe, Änderungsdatum) für alle unterstützten Dateien.

    Gleiche Auslassregeln wie `einlesen.durchlaufe`: keine versteckten Dateien und
    Ordner, keine Office-Sperrdateien, keine Verknüpfungen.
    """
    ordner = Path(ordner).resolve()
    if not ordner.is_dir():
        raise NotADirectoryError(f"Quellordner nicht gefunden: {ordner}")
    stand: dict[str, tuple[int, float]] = {}
    for wurzel, unterordner, dateien in os.walk(ordner, followlinks=False):
        unterordner[:] = [u for u in unterordner if not u.startswith(".")]
        for name in dateien:
            if name.startswith(".") or name.startswith("~$"):
                continue
            pfad = Path(wurzel) / name
            if pfad.suffix.lower() not in UNTERSTUETZT:
                continue
            try:
                st = pfad.lstat()
            except OSError:
                continue
            if not stat.S_ISREG(st.st_mode):
                continue
            stand[pfad.relative_to(ordner).as_posix()] = (st.st_size, st.st_mtime)
    return stand


def vergleiche(stand: dict[str, tuple[int, float]], eintraege: list[DateiEintrag],
               praefix: str = "") -> Abgleichsbefund:
    """Hält den Stand im Ordner gegen die Einträge des Index.

    Eine Datei mit vermerktem Fehler zählt nur dann als geändert, wenn sich Größe
    oder Datum geändert haben. So löst eine dauerhaft unlesbare Datei nicht bei
    jedem Abgleich einen neuen Lauf aus.
    """
    im_index = {e.rel_pfad[len(praefix):]: e for e in eintraege}
    neu = sum(1 for pfad in stand if pfad not in im_index)
    entfernt = sum(1 for pfad in im_index if pfad not in stand)
    geaendert = 0
    for pfad, (groesse, datum) in stand.items():
        eintrag = im_index.get(pfad)
        if eintrag and (eintrag.groesse != groesse or abs(eintrag.geaendert - datum) > 1e-6):
            geaendert += 1
    return Abgleichsbefund(len(stand), neu, geaendert, entfernt)


def pruefe(ordner: Path, eintraege: list[DateiEintrag], praefix: str = "") -> Abgleichsbefund:
    return vergleiche(stand_im_ordner(ordner), eintraege, praefix)
