"""Die Liste der Quellordner des Dienstes.

Sie steht als JSON in den Metadaten des Index, damit ein Index eine Datei bleibt.
Jeder Ordner bekommt eine Kennung, mit der seine Dateien im Index beginnen.
Quellordner werden hier nur geprüft, nie verändert.
"""

from __future__ import annotations

import json
import os
import re
from pathlib import Path

from .pipeline import pruefe_trennung
from .speicher import Speicher
from .typen import Quellordner

META_SCHLUESSEL = "quellordner"


class QuellenFehler(ValueError):
    """Ein Ordner kann nicht aufgenommen oder entfernt werden. Der Text ist für Menschen."""


def lies(speicher: Speicher) -> list[Quellordner]:
    roh = speicher.meta(META_SCHLUESSEL)
    if not roh:
        return []
    return [Quellordner(e["kennung"], e["pfad"]) for e in json.loads(roh)]


def _schreibe(speicher: Speicher, ordner: list[Quellordner]) -> None:
    speicher.setze_meta(
        META_SCHLUESSEL,
        json.dumps([{"kennung": o.kennung, "pfad": o.pfad} for o in ordner], ensure_ascii=False),
    )


def bilde_kennung(pfad: Path, vergeben: set[str]) -> str:
    """Kennung aus dem Ordnernamen, eindeutig und ohne Schrägstriche."""
    name = pfad.name or re.sub(r"[^\w]+", "", pfad.anchor) or "Ordner"
    name = re.sub(r"[/\\]+", "-", name).strip() or "Ordner"
    kennung, nummer = name, 1
    klein = {v.lower() for v in vergeben}
    while kennung.lower() in klein:
        nummer += 1
        kennung = f"{name}-{nummer}"
    return kennung


def _liegt_in(innen: Path, aussen: Path) -> bool:
    return innen == aussen or aussen in innen.parents


def fuege_hinzu(speicher: Speicher, pfad: str | os.PathLike, *geschuetzt: Path) -> Quellordner:
    """Nimmt einen Ordner auf. `geschuetzt` sind Orte (Index, Modelle), die nicht
    im Quellordner liegen dürfen."""
    text = str(pfad).strip()
    if not text:
        raise QuellenFehler("Bitte einen Ordner angeben.")
    roh = Path(text).expanduser()
    if not roh.is_absolute():
        raise QuellenFehler(f"Bitte einen vollständigen Pfad angeben, nicht „{text}“.")
    try:
        ordner = roh.resolve()
        ist_ordner = ordner.is_dir()
    except OSError:
        ist_ordner = False
    if not ist_ordner:
        raise QuellenFehler(f"„{text}“ ist kein Ordner oder nicht erreichbar.")
    vorhandene = lies(speicher)
    for anderer in vorhandene:
        anderer_pfad = Path(anderer.pfad)
        if ordner == anderer_pfad:
            raise QuellenFehler(f"Der Ordner {ordner} ist schon enthalten.")
        if _liegt_in(ordner, anderer_pfad):
            raise QuellenFehler(
                f"Der Ordner {ordner} liegt in {anderer_pfad}, der schon durchsucht wird.")
        if _liegt_in(anderer_pfad, ordner):
            raise QuellenFehler(
                f"Der Ordner {ordner} enthält {anderer_pfad}, der schon durchsucht wird. "
                "Bitte zuerst den inneren Ordner entfernen.")
    ziele = [Path(g) for g in geschuetzt]
    if speicher.pfad != ":memory:":
        ziele.append(Path(speicher.pfad))
    try:
        pruefe_trennung(ordner, *ziele)
    except ValueError as fehler:
        raise QuellenFehler(str(fehler)) from fehler
    neu = Quellordner(bilde_kennung(ordner, {o.kennung for o in vorhandene}), str(ordner))
    _schreibe(speicher, vorhandene + [neu])
    return neu


def entferne(speicher: Speicher, kennung: str) -> Quellordner:
    """Nimmt den Ordner aus der Liste und seine Dateien aus dem Index."""
    vorhandene = lies(speicher)
    treffer = [o for o in vorhandene if o.kennung == kennung]
    if not treffer:
        raise KeyError(kennung)
    _schreibe(speicher, [o for o in vorhandene if o.kennung != kennung])
    speicher.entferne_bereich(kennung + "/")
    return treffer[0]
