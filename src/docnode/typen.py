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


@dataclass(frozen=True)
class Quellordner:
    """Ein vom Dienst überwachter Ordner. Die Kennung ist der erste Teil jedes
    Indexpfads (`<kennung>/<Pfad relativ zum Quellordner>`)."""

    kennung: str
    pfad: str  # absoluter Pfad auf dem Rechner


@dataclass(frozen=True)
class DateiEintrag:
    """Was der Index über eine Datei weiß (ohne Inhalt)."""

    rel_pfad: str  # Pfad im Index
    groesse: int
    geaendert: float
    seiten: int
    quelle: str  # 'text', 'ocr' oder 'gemischt'
    fehler: str | None = None


@dataclass(frozen=True)
class IndexAbschnitt:
    """Ein gespeicherter Abschnitt mit seiner Nummer im Index, für die Vorschau."""

    id: int
    seite: int
    position: int
    text: str


@dataclass(frozen=True)
class Abgleichsbefund:
    """Ergebnis des billigen Vergleichs zwischen Quellordner und Index."""

    dateien: int  # unterstützte Dateien im Ordner
    neu: int
    geaendert: int
    entfernt: int

    @property
    def noetig(self) -> bool:
        return bool(self.neu or self.geaendert or self.entfernt)


@dataclass
class OcrErgebnis:
    """Ergebnis der OCR für eine Datei. Bei `fehler` sind die Seiten leer."""

    seiten: list[Seite]
    ocr_seiten: int = 0
    sekunden: float = 0.0
    fehler: str | None = None


@dataclass(frozen=True)
class Benutzer:
    """Wer eine Abfrage stellt. Am Einzelplatz der am Rechner angemeldete Benutzer.

    Im domänenweiten Betrieb (Phase 3) kommen Name und Gruppen aus der Anmeldung
    an der Domäne. Jede Abfrage von außen (Claude-Anbindung) trägt einen Benutzer,
    damit sie nach dessen Dateirechten gefiltert und ihm zugeordnet werden kann."""

    name: str
    gruppen: tuple[str, ...] = ()
    herkunft: str = "einzelplatz"  # später 'domaene'
