"""Gemeinsame Datentypen. Das ist die feste Schnittstelle zwischen den Modulen."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path


@dataclass(frozen=True)
class DateiInfo:
    """Eine Datei im Quellordner mit den Metadaten aus Schritt 1 (Einlesen)."""

    pfad: Path  # absoluter Pfad
    rel_pfad: str  # Pfad relativ zum Quellordner, immer mit "/"
    groesse: int
    geaendert: float  # mtime als Unix-Zeit
    sha256: str
    rechte: str  # z. B. "-rw-r--r--"
    besitzer: str  # "uid:gid"


@dataclass
class Seite:
    """Text einer Seite. Bei Office-Dateien: Blatt, Folie oder das ganze Dokument."""

    nummer: int  # ab 1
    text: str


@dataclass
class Abschnitt:
    """Ein Textabschnitt mit Verweis auf die Seite."""

    seite: int
    position: int  # laufende Nummer innerhalb der Datei, ab 0
    text: str


@dataclass
class Treffer:
    """Ein Suchtreffer auf Abschnittsebene."""

    abschnitt_id: int
    rel_pfad: str
    seite: int
    text: str
    punkte: float
    quellen: dict[str, int] = field(default_factory=dict)  # Rang je Teilsuche


@dataclass
class OcrErgebnis:
    """Ergebnis der OCR für eine Datei. Bei `fehler` sind die Seiten leer."""

    seiten: list[Seite]
    ocr_seiten: int = 0
    sekunden: float = 0.0
    fehler: str | None = None
