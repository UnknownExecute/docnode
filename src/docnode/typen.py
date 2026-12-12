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
    gruppen: tuple[str, ...] = ()  # im Domänenbetrieb die SIDs aller Gruppen, auch der verschachtelten
    herkunft: str = "einzelplatz"  # oder 'domaene'
    sid: str = ""  # eigene SID in der Domäne

    @property
    def sids(self) -> frozenset[str]:
        """Alles, womit ein ACL-Eintrag auf diesen Benutzer passen kann."""
        return frozenset(self.gruppen) | ({self.sid} if self.sid else frozenset())


@dataclass(frozen=True)
class AclEintrag:
    """Ein Eintrag (ACE) einer Windows-Zugriffsliste."""

    art: int  # 0 = erlauben, 1 = verweigern, andere Werte siehe acl.py
    schalter: int  # u. a. 0x08 = gilt nur für Kinder, 0x10 = geerbt
    maske: int  # Rechte als Bitmaske
    sid: str


@dataclass(frozen=True)
class Sicherheitsbeschreibung:
    """Besitzer und Zugriffsliste einer Datei, eines Ordners oder einer Freigabe.

    `eintraege is None` heißt: keine Zugriffsliste vorhanden (Windows erlaubt dann
    alles). Eine leere Liste erlaubt niemandem etwas."""

    besitzer: str
    eintraege: tuple[AclEintrag, ...] | None


@dataclass(frozen=True)
class Rechtestand:
    """Gespeicherte Rechte eines Indexpfads: die Beschreibung im Windows-Format,
    ihre Prüfsumme und der Zeitpunkt, zu dem sie zuletzt gelesen wurde."""

    sha256: str
    daten: bytes
    gelesen: float


@dataclass(frozen=True)
class Verzeichniskonto:
    """Ein Konto aus dem Verzeichnisdienst, wie es der letzte Abgleich gesehen hat."""

    benutzer: Benutzer
    aktiv: bool
    gelesen: float
