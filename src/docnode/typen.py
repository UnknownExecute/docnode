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


@dataclass
class Rechtebaum:
    """Rechte aller Ordner und Dateien einer Freigabe: Pfade relativ zur Freigabe mit '/'
    als Trenner, Ordner mit '/' am Ende, die Wurzel als leerer Text."""

    rechte: dict[str, bytes] = field(default_factory=dict)
    fehler: dict[str, str] = field(default_factory=dict)
    sekunden: float = 0.0


@dataclass(frozen=True)
class Freigabequelle:
    """Woher die Rechte eines Quellordners kommen: Freigabe auf einem Dateiserver.

    `freigaberechte`: "lesen" liest die Rechte der Freigabe vom Server (braucht dort
    Verwaltungsrechte). "jeder" trägt von Hand ein, dass die Freigabe allen offensteht
    und nur die Dateirechte zählen."""

    kennung: str  # Kennung des Quellordners im Index
    server: str
    freigabe: str
    freigaberechte: str = "lesen"
    port: int = 445


@dataclass(frozen=True)
class Verzeichnisquelle:
    """Der Verzeichnisdienst (Active Directory über LDAPS)."""

    server: str
    basis: str  # z. B. "DC=firma,DC=local"
    zertifikat_pruefen: bool = True
    ca_datei: str | None = None
    konten: tuple[str, ...] = ()  # leer heißt: alle Benutzerkonten
    zusatz_sids: tuple[str, ...] = ()  # SIDs, die jedes Konto zusätzlich trägt
    port: int = 636


@dataclass(frozen=True)
class Abgleichsauftrag:
    """Was der Rechteabgleich lesen soll. Das Kennwort steht nie hier und nie im Index."""

    konto: str  # Dienstkonto ohne Domäne
    domaene: str  # z. B. "firma.local"
    freigaben: tuple[Freigabequelle, ...] = ()
    verzeichnis: Verzeichnisquelle | None = None


@dataclass(frozen=True)
class Serverangaben:
    """Einstellungen des Firmenbetriebs (`docnode dienst --firmenbetrieb`)."""

    adresse: str = "127.0.0.1"  # worauf der Dienst lauscht
    port: int = 8443
    tls_zertifikat: str | None = None
    tls_schluessel: str | None = None
    ohne_tls: bool = False  # nur hinter einem Proxy, der selbst verschlüsselt
    rechner_namen: tuple[str, ...] = ()  # Namen, unter denen die Benutzer den Dienst aufrufen
    verwalter: tuple[str, ...] = ()  # Anmeldenamen mit Verwaltungsrechten in docnode
    verwalter_gruppen: tuple[str, ...] = ()  # SIDs von Gruppen mit Verwaltungsrechten
    abgleich_minuten: float = 15.0  # Abstand des Rechteabgleichs, 0 schaltet ihn aus
    hoechstalter_stunden: float = 24.0  # ältere Rechte gelten nicht mehr
    sitzung_stunden: float = 10.0


@dataclass(frozen=True)
class Sitzung:
    """Ein angemeldeter Benutzer im Firmenbetrieb."""

    benutzer: Benutzer
    verwalter: bool
    bis: float  # Zeitpunkt, zu dem die Sitzung endet


@dataclass
class Abgleichsergebnis:
    """Was ein Rechteabgleich in den Index geschrieben hat."""

    freigaben: dict[str, dict] = field(default_factory=dict)  # Kennung -> Zahlen
    konten: int = 0
    konten_gesperrt: int = 0
    konten_entfernt: int = 0
    fehler: list[str] = field(default_factory=list)

    @property
    def in_ordnung(self) -> bool:
        return not self.fehler


# --- Phase 2: Klassifizierung, personenbezogene Daten, Duplikate, Bericht ----------


@dataclass(frozen=True)
class Stufe:
    """Eine Klassifizierungsstufe. Der Name ist frei wählbar, die Kennung bleibt
    beim Umbenennen gleich, damit Regeln und Bestätigungen weiter gelten."""

    kennung: str
    name: str


@dataclass(frozen=True)
class Regel:
    """Eine Regel für den Vorschlag: Trifft sie zu, stimmt sie für `stufe`.

    art 'pfad': ein Wort im Indexpfad ist eines der `woerter`.
    art 'text': eines der `woerter` steht im Text.
    Bei beiden lässt ein Stern am Anfang oder Ende des Wortes dort Buchstaben zu.
    art 'personendaten': ein Fund, dessen Art oder Schwere in `woerter` steht.
    `ab` ist die Mindestzahl der Fundstellen (Text) oder Funde (personendaten)."""

    art: str
    woerter: tuple[str, ...]
    stufe: str
    ab: int = 1


@dataclass(frozen=True)
class Klassifizierungsschema:
    """Stufen (aufsteigend nach Schutzbedarf), Standardstufe und Regeln."""

    stufen: tuple[Stufe, ...]
    standard: str  # Kennung der Stufe, wenn keine Regel greift
    regeln: tuple[Regel, ...]

    def rang(self, kennung: str | None) -> int:
        """Stelle der Stufe in der Reihenfolge, -1 für unbekannt oder None."""
        for stelle, stufe in enumerate(self.stufen):
            if stufe.kennung == kennung:
                return stelle
        return -1

    def name(self, kennung: str | None) -> str:
        for stufe in self.stufen:
            if stufe.kennung == kennung:
                return stufe.name
        return kennung or ""


@dataclass(frozen=True)
class Personenfund:
    """Eine Art personenbezogener (oder sonst schutzbedürftiger) Angaben in einem
    Dokument. Das Beispiel ist unkenntlich gemacht, der Klartext steht nur im Dokument."""

    art: str
    anzahl: int  # verschiedene Werte
    seiten: tuple[int, ...]
    beispiel: str


@dataclass(frozen=True)
class Befund:
    """Was die Analyse über eine Datei herausgefunden hat. Abgeleitet aus dem Index
    und jederzeit neu berechenbar."""

    rel_pfad: str
    regelstand: str  # Fingerabdruck von Schema und Regeln, mit denen analysiert wurde
    vorschlag: str  # Kennung der Stufe laut Regeln
    gruende: tuple[str, ...]
    personendaten: tuple[Personenfund, ...] = ()
    kennzeichnung: str | None = None  # Stufe, deren Name im Dokument steht
    text_hash: str | None = None  # Prüfsumme des vereinheitlichten Textes
    signatur: bytes | None = None  # MinHash für ähnliche Dokumente
    vektor: bytes | None = None  # mittlerer Bedeutungsvektor (float32), falls vorhanden
    analysiert: float = 0.0


@dataclass(frozen=True)
class Inventareintrag:
    """Eine Datei im Index mit ihrem Befund (ohne Signatur und Vektor)."""

    rel_pfad: str
    groesse: int
    geaendert: float
    seiten: int
    quelle: str
    sha256: str
    fehler: str | None
    befund: Befund | None


@dataclass(frozen=True)
class Einstufung:
    """Eine Entscheidung eines Menschen: Diese Datei oder dieser Ordner hat diese
    Stufe. Jede Entscheidung bleibt als Zeile erhalten (Nachweis). Gültig ist die
    jeweils letzte je Ziel. `stufe` None nimmt die Einstufung zurück."""

    ziel: str  # 'datei' oder 'ordner'
    pfad: str  # Indexpfad der Datei oder des Ordners (ohne Schrägstrich am Ende)
    stufe: str | None
    von: str
    am: float
    sha256: str | None = None  # Stand der Datei bei der Entscheidung
    vorschlag: str | None = None  # was die Software zu dem Zeitpunkt vorschlug
    anmerkung: str = ""
    herkunft: str = "docnode"  # oder der Name der Quelle, aus der die Angabe eingelesen wurde


@dataclass(frozen=True)
class Lenkung:
    """Angaben zur Lenkung einer Datei oder eines Ordners: Freigabe und Prüfdatum.

    Wie bei der Einstufung bleibt jede Zeile erhalten, gültig ist die letzte je
    Ziel. `herkunft` sagt, ob die Angabe in docnode gemacht oder aus einer anderen
    Quelle (etwa dem Dokumentenprogramm des Kunden) eingelesen wurde."""

    ziel: str  # 'datei' oder 'ordner'
    pfad: str
    freigegeben_von: str | None  # None: nicht freigegeben
    freigegeben_am: float | None
    pruefdatum: str | None  # nächste Prüfung fällig am, JJJJ-MM-TT
    von: str  # wer die Angabe eingetragen hat
    am: float
    sha256: str | None = None  # Stand der Datei bei der Freigabe
    herkunft: str = "docnode"
    anmerkung: str = ""


@dataclass(frozen=True)
class Duplikatgruppe:
    """Dateien, die gleich oder fast gleich sind.

    art 'gleich': Byte für Byte gleich. 'inhaltsgleich': gleicher Text, andere Datei.
    'aehnlich': Text stimmt weitgehend überein (geschätzter Anteil in `aehnlichkeit`)."""

    art: str
    pfade: tuple[str, ...]
    aehnlichkeit: float
    ueberzaehlig: int  # Bytes, die Byte für Byte gleiche Dateien der Gruppe mehrfach belegen


@dataclass(frozen=True)
class Dokumentzeile:
    """Ein Dokument im Bericht."""

    pfad: str
    groesse: int
    geaendert: float
    seiten: int
    fehler: str | None
    vorschlag: str | None  # Stufe laut Regeln und Modell
    gruende: tuple[str, ...]
    stufe: str | None  # geltende Stufe (bestätigt oder vom Ordner geerbt), sonst None
    status: str  # 'bestaetigt', 'geerbt' oder 'offen'
    bestaetigt_von: str | None
    bestaetigt_am: float | None
    geerbt_von: str | None  # Ordner, von dem die Stufe stammt
    abweichung: str | None  # Hinweis, wenn Vorschlag und geltende Stufe nicht passen
    kennzeichnung: str | None
    personendaten: tuple[Personenfund, ...]
    duplikat: int | None  # Nummer der Duplikatgruppe im Bericht
    freigegeben_von: str | None = None
    freigegeben_am: float | None = None
    pruefdatum: str | None = None  # JJJJ-MM-TT
    lenkung_von: str | None = None  # Ordner, von dem Freigabe und Prüfdatum stammen
    herkunft: str | None = None  # Quellen der Angaben, wenn nicht alles aus docnode stammt


@dataclass(frozen=True)
class Ordnerzeile:
    """Ein Ordner im Bericht, mit allem, was darunter liegt."""

    pfad: str
    dokumente: int
    je_stufe: dict[str, int]  # Vorschläge der Dokumente je Stufe
    vorschlag: str | None  # höchste vorgeschlagene Stufe im Ordner
    stufe: str | None  # bestätigte Stufe des Ordners (auch geerbt)
    status: str  # 'bestaetigt', 'geerbt' oder 'offen'
    bestaetigt_von: str | None
    bestaetigt_am: float | None
    mit_personendaten: int
    offen: int  # Dokumente ohne geltende Stufe
    abweichungen: int
    freigegeben_von: str | None = None  # Freigabe des Ordners (auch geerbt)
    freigegeben_am: float | None = None
    pruefdatum: str | None = None
    lenkung_von: str | None = None  # Ordner darüber, von dem Freigabe und Prüfdatum stammen


@dataclass
class Bericht:
    """Der Klassifizierungsbericht: Inventar und Nachweis zu einem Zeitpunkt."""

    erstellt: float
    version: str
    index: str
    bereich: str | None  # Kennung des Quellordners oder None für alles
    quellordner: list[Quellordner]
    schema: Klassifizierungsschema
    regelstand: str
    einbetter: str
    dokumente: list[Dokumentzeile]
    ordner: list[Ordnerzeile]
    duplikate: list[Duplikatgruppe]
    verlauf: list[Einstufung] = field(default_factory=list)  # Entscheidungen, neueste zuerst
    lenkungsverlauf: list[Lenkung] = field(default_factory=list)
    kennzeichnung_daten: str = ""  # z. B. "synthetischer Korpus"


@dataclass(frozen=True)
class Fundstelle:
    """Ein Abschnitt, den der Assistent dem Sprachmodell als Grundlage gibt. Die Nummer
    ist die, mit der das Modell die Stelle in seiner Antwort belegt ([1], [2], ...)."""

    nummer: int
    pfad: str  # Indexpfad
    seite: int
    text: str
    abschnitt_id: int = 0
    seitenwort: str | None = "Seite"  # None: Dateiart ohne Seitenzählung


@dataclass
class Antwort:
    """Antwort des Assistenten auf eine Frage.

    `vorgelegt` sind die Fundstellen, die das Sprachmodell bekommen hat, `quellen` nur
    die davon, auf die sich der Text mit [n] beruft. `belegt` ist falsch, wenn der Text
    keine gültige Quelle nennt. `zurueckgehalten` zählt, wie viele Fundstellen wegen
    ihrer Stufe nicht an ein Cloud-Modell gegangen sind."""

    frage: str
    text: str
    quellen: list[Fundstelle] = field(default_factory=list)
    belegt: bool = False
    gefunden: bool = True  # falsch: In den Fundstellen steht dazu nichts
    ort: str = "lokal"  # 'lokal' oder 'claude': wo das Sprachmodell läuft
    modell: str = ""
    vorgelegt: list[Fundstelle] = field(default_factory=list)
    zurueckgehalten: int = 0
    hinweise: list[str] = field(default_factory=list)
    sekunden: float = 0.0

    @property
    def gelesen(self) -> int:
        return len(self.vorgelegt)
