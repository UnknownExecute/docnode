"""Ordner auflisten für die Ordnerwahl in der Oberfläche.

Der Browser kennt keine echten Pfade, deshalb blättert die Oberfläche über den
Dienst. Geliefert werden nur Ordnernamen, keine Dateien und keine Inhalte.
"""

from __future__ import annotations

import os
import string
from pathlib import Path


class VerzeichnisFehler(ValueError):
    pass


def _eintrag(name: str, pfad: Path | str) -> dict:
    return {"name": name, "pfad": str(pfad)}


def laufwerke() -> list[Path]:
    """Unter Windows die vorhandenen Laufwerke, sonst die Wurzel."""
    if os.name == "nt":
        return [Path(f"{b}:\\") for b in string.ascii_uppercase if os.path.exists(f"{b}:\\")]
    return [Path("/")]


def startorte() -> list[dict]:
    """Persönlicher Ordner, übliche Unterordner und die Laufwerke."""
    orte: list[dict] = []
    try:
        zuhause = Path.home()
    except (RuntimeError, OSError):
        zuhause = None
    if zuhause and zuhause.is_dir():
        orte.append(_eintrag("Persönlicher Ordner", zuhause))
        for anzeige, namen in (("Dokumente", ("Documents", "Dokumente")),
                               ("Schreibtisch", ("Desktop", "Schreibtisch")),
                               ("Downloads", ("Downloads",))):
            for name in namen:
                if (zuhause / name).is_dir():
                    orte.append(_eintrag(anzeige, zuhause / name))
                    break
    for laufwerk in laufwerke():
        orte.append(_eintrag(str(laufwerk), laufwerk))
    return orte


def unterordner(ordner: Path) -> list[dict]:
    """Sichtbare Unterordner, nach Namen sortiert. Unlesbares wird übersprungen."""
    eintraege = []
    with os.scandir(ordner) as inhalt:
        for e in inhalt:
            if e.name.startswith(".") or e.name.startswith("$"):
                continue
            try:
                if not e.is_dir():
                    continue
            except OSError:
                continue
            eintraege.append(_eintrag(e.name, Path(ordner) / e.name))
    return sorted(eintraege, key=lambda e: e["name"].lower())


def liste(pfad: str | None) -> dict:
    """Antwort für GET /api/verzeichnisse."""
    start = startorte()
    if pfad is None or not pfad.strip():
        return {"pfad": None, "eltern": None, "eintraege": start, "start": start}
    roh = Path(pfad.strip()).expanduser()
    if not roh.is_absolute():
        raise VerzeichnisFehler(f"Bitte einen vollständigen Pfad angeben, nicht „{pfad}“.")
    try:
        ordner = roh.resolve()
        if not ordner.is_dir():
            raise VerzeichnisFehler(f"„{pfad}“ ist kein Ordner.")
        eintraege = unterordner(ordner)
    except OSError as fehler:
        raise VerzeichnisFehler(f"„{pfad}“ lässt sich nicht lesen.") from fehler
    eltern = ordner.parent if ordner.parent != ordner else None
    return {"pfad": str(ordner), "eltern": str(eltern) if eltern else None,
            "eintraege": eintraege, "start": start}
