"""Schritt 1: Ordner durchlaufen und je Datei Metadaten erfassen.

Regel: Der Quellordner wird nur gelesen. Dateien werden ausschließlich im
Modus "rb" geöffnet, es wird nichts angelegt, umbenannt oder gelöscht.
"""

from __future__ import annotations

import hashlib
import os
import stat
from pathlib import Path
from typing import Iterator

from .typen import DateiInfo

PDF = {".pdf"}
BILDER = {".jpg", ".jpeg", ".png", ".tif", ".tiff", ".bmp"}
OFFICE = {".docx", ".xlsx", ".pptx"}
TEXT = {".txt", ".md"}
UNTERSTUETZT = PDF | BILDER | OFFICE | TEXT


def pruefsumme(pfad: Path, block: int = 1 << 20) -> str:
    h = hashlib.sha256()
    with open(pfad, "rb") as f:
        while stueck := f.read(block):
            h.update(stueck)
    return h.hexdigest()


def durchlaufe(ordner: Path, endungen: set[str] | None = None) -> Iterator[DateiInfo]:
    """Liefert alle unterstützten Dateien unter `ordner`, stabil sortiert.

    Versteckte Dateien und Ordner (Punkt am Anfang), Office-Sperrdateien (~$...)
    und symbolische Verknüpfungen werden übersprungen.
    """
    ordner = Path(ordner).resolve()
    if not ordner.is_dir():
        raise NotADirectoryError(f"Quellordner nicht gefunden: {ordner}")
    endungen = UNTERSTUETZT if endungen is None else endungen
    for wurzel, unterordner, dateien in os.walk(ordner, followlinks=False):
        unterordner[:] = sorted(u for u in unterordner if not u.startswith("."))
        for name in sorted(dateien):
            if name.startswith(".") or name.startswith("~$"):
                continue
            pfad = Path(wurzel) / name
            if pfad.suffix.lower() not in endungen or pfad.is_symlink():
                continue
            try:
                st = pfad.stat()
                if not stat.S_ISREG(st.st_mode):
                    continue
                summe = pruefsumme(pfad)
            except OSError:
                continue  # nicht lesbar: überspringen, nie abbrechen
            yield DateiInfo(
                pfad=pfad,
                rel_pfad=pfad.relative_to(ordner).as_posix(),
                groesse=st.st_size,
                geaendert=st.st_mtime,
                sha256=summe,
                rechte=stat.filemode(st.st_mode),
                besitzer=f"{st.st_uid}:{st.st_gid}",
            )


def zaehle_nicht_unterstuetzt(ordner: Path) -> dict[str, int]:
    """Zählt Dateien mit nicht unterstützter Endung, für den Laufbericht."""
    zaehler: dict[str, int] = {}
    for wurzel, unterordner, dateien in os.walk(Path(ordner), followlinks=False):
        unterordner[:] = [u for u in unterordner if not u.startswith(".")]
        for name in dateien:
            if name.startswith(".") or name.startswith("~$"):
                continue
            endung = Path(name).suffix.lower()
            if endung not in UNTERSTUETZT:
                zaehler[endung or "(ohne)"] = zaehler.get(endung or "(ohne)", 0) + 1
    return zaehler
