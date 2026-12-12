"""Schritt 5: SQLite mit Volltextindex (FTS5) und Vektorindex (sqlite-vec).

Die Speicherschicht ist bewusst die einzige Stelle mit SQL, damit später ein
Wechsel auf Postgres mit pgvector möglich bleibt.
"""

from __future__ import annotations

import hashlib
import json
import re
import sqlite3
from dataclasses import replace
from pathlib import Path

import numpy as np
import sqlite_vec

from .typen import (
    Abschnitt,
    Befund,
    Benutzer,
    DateiEintrag,
    DateiInfo,
    Einstufung,
    IndexAbschnitt,
    Inventareintrag,
    Lenkung,
    Personenfund,
    Rechtestand,
    Verzeichniskonto,
)

_SCHEMA = """
CREATE TABLE IF NOT EXISTS meta (schluessel TEXT PRIMARY KEY, wert TEXT);
CREATE TABLE IF NOT EXISTS dateien (
    id INTEGER PRIMARY KEY,
    rel_pfad TEXT UNIQUE NOT NULL,
    groesse INTEGER, geaendert REAL, sha256 TEXT, rechte TEXT, besitzer TEXT,
    seiten INTEGER DEFAULT 0, zeichen INTEGER DEFAULT 0,
    quelle TEXT,                 -- 'text', 'ocr' oder 'gemischt'
    -- ocr_quelle TEXT ('lokal' oder 'claude') wird im Konstruktor ergänzt
    ocr_seiten INTEGER DEFAULT 0,
    text_sekunden REAL DEFAULT 0, ocr_sekunden REAL DEFAULT 0,
    einbett_sekunden REAL DEFAULT 0,
    fehler TEXT
);
CREATE TABLE IF NOT EXISTS abschnitte (
    id INTEGER PRIMARY KEY,
    datei_id INTEGER NOT NULL REFERENCES dateien(id) ON DELETE CASCADE,
    seite INTEGER, position INTEGER, text TEXT
);
CREATE INDEX IF NOT EXISTS abschnitte_datei ON abschnitte(datei_id);
-- Phase 2: Ergebnis der Analyse je Datei. Abgeleitet, verschwindet mit der Datei.
CREATE TABLE IF NOT EXISTS befunde (
    datei_id INTEGER PRIMARY KEY REFERENCES dateien(id) ON DELETE CASCADE,
    regelstand TEXT NOT NULL, vorschlag TEXT NOT NULL,
    gruende TEXT, personendaten TEXT,      -- JSON
    kennzeichnung TEXT, text_hash TEXT, signatur BLOB, vektor BLOB, analysiert REAL
);
-- Entscheidungen von Menschen. Es wird nur angefügt, nie geändert oder gelöscht:
-- Gültig ist die letzte Zeile je Ziel, die Zeilen davor sind der Verlauf (Nachweis).
-- Der Pfad ist der Schlüssel, damit die Entscheidung ein erneutes Einlesen überlebt.
-- Weitere Angaben zur Lenkung (etwa Verantwortlicher, Prüfdatum) kämen als neue Spalten dazu.
CREATE TABLE IF NOT EXISTS einstufungen (
    id INTEGER PRIMARY KEY,
    ziel TEXT NOT NULL,          -- 'datei' oder 'ordner'
    pfad TEXT NOT NULL,
    stufe TEXT,                  -- NULL: Einstufung zurückgenommen
    von TEXT NOT NULL, am REAL NOT NULL,
    sha256 TEXT, vorschlag TEXT, anmerkung TEXT
);
CREATE INDEX IF NOT EXISTS einstufungen_ziel ON einstufungen(ziel, pfad, id);
-- Lenkung: Freigabe und Prüfdatum je Datei oder Ordner. Ebenfalls nur angefügt.
-- `herkunft` ist 'docnode' oder der Name der Quelle, aus der eingelesen wurde.
CREATE TABLE IF NOT EXISTS lenkung (
    id INTEGER PRIMARY KEY,
    ziel TEXT NOT NULL, pfad TEXT NOT NULL,
    freigegeben_von TEXT, freigegeben_am REAL,
    pruefdatum TEXT,             -- JJJJ-MM-TT
    von TEXT NOT NULL, am REAL NOT NULL,
    sha256 TEXT, herkunft TEXT NOT NULL DEFAULT 'docnode', anmerkung TEXT
);
CREATE INDEX IF NOT EXISTS lenkung_ziel ON lenkung(ziel, pfad, id);
-- Windows-Rechte (Phase 3). Viele Dateien teilen sich dieselbe Beschreibung, sie steht
-- deshalb nur einmal da. `rel_pfad` ist ein Indexpfad, bei Ordnern mit '/' am Ende.
CREATE TABLE IF NOT EXISTS rechte_beschreibungen (
    id INTEGER PRIMARY KEY, sha256 TEXT UNIQUE NOT NULL, daten BLOB NOT NULL
);
CREATE TABLE IF NOT EXISTS pfad_rechte (
    rel_pfad TEXT PRIMARY KEY,
    beschreibung_id INTEGER NOT NULL REFERENCES rechte_beschreibungen(id),
    gelesen REAL NOT NULL
);
-- Zwischenablage eines laufenden Rechteabgleichs. Erst wenn eine Freigabe vollständig
-- gelesen ist, ersetzt ihr Inhalt die Zeilen in pfad_rechte.
CREATE TABLE IF NOT EXISTS pfad_rechte_neu (
    lauf REAL NOT NULL, rel_pfad TEXT NOT NULL, sha256 TEXT NOT NULL, daten BLOB NOT NULL,
    PRIMARY KEY (lauf, rel_pfad)
);
CREATE TABLE IF NOT EXISTS freigabe_rechte (
    kennung TEXT PRIMARY KEY, daten BLOB NOT NULL, gelesen REAL NOT NULL
);
CREATE TABLE IF NOT EXISTS verzeichnis_konten (
    name TEXT PRIMARY KEY,       -- Anmeldename, klein geschrieben
    sid TEXT NOT NULL, gruppen TEXT NOT NULL,  -- Gruppen-SIDs als JSON-Liste
    aktiv INTEGER NOT NULL, gelesen REAL NOT NULL
);
CREATE VIRTUAL TABLE IF NOT EXISTS volltext USING fts5(
    text, dateiname, tokenize = "unicode61 remove_diacritics 2"
);
"""


class Speicher:
    def __init__(
        self,
        pfad: Path | str,
        *,
        einbetter_name: str | None = None,
        dimension: int | None = None,
        modellpfad: str | None = None,
        mehrere_threads: bool = False,
        nur_lesen: bool = False,
    ):
        """Öffnet oder erstellt den Index.

        Mit `einbetter_name` (Indexieren) wird geprüft, dass ein bestehender Index
        mit demselben Einbetter gebaut wurde. Ohne (Suchen) gilt, was im Index steht.

        `mehrere_threads` erlaubt, die Verbindung aus mehreren Threads zu benutzen.
        Der Aufrufer muss die Zugriffe dann selbst nacheinander ordnen (der Dienst
        hält dafür eine Sperre).

        `nur_lesen` öffnet einen bestehenden Index, ohne irgendetwas daran zu ändern
        (für die Claude-Anbindung, die neben dem Dienst auf denselben Index schaut).
        """
        self.pfad = str(pfad)
        self.nur_lesen = nur_lesen
        if nur_lesen:
            self._oeffne_nur_lesend(mehrere_threads)
            return
        if self.pfad != ":memory:":
            Path(self.pfad).parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(self.pfad, check_same_thread=not mehrere_threads, timeout=30)
        self.db.execute("PRAGMA foreign_keys = ON")
        if self.pfad != ":memory:":
            # WAL: Suchanfragen lesen weiter, während der Dienst im Hintergrund indexiert.
            self.db.execute("PRAGMA journal_mode = WAL")
            self.db.execute("PRAGMA busy_timeout = 30000")
        self.db.enable_load_extension(True)
        sqlite_vec.load(self.db)
        self.db.enable_load_extension(False)
        self.db.executescript(_SCHEMA)
        # Ältere Indexdateien kennen die Spalte noch nicht.
        if "ocr_quelle" not in {z[1] for z in self.db.execute("PRAGMA table_info(dateien)")}:
            self.db.execute("ALTER TABLE dateien ADD COLUMN ocr_quelle TEXT")
        if "herkunft" not in {z[1] for z in self.db.execute("PRAGMA table_info(einstufungen)")}:
            self.db.execute("ALTER TABLE einstufungen ADD COLUMN herkunft TEXT NOT NULL DEFAULT 'docnode'")

        vorhanden = self.meta("einbetter")
        if einbetter_name is not None:
            if vorhanden is not None and vorhanden != einbetter_name:
                raise ValueError(
                    f"Der Index {self.pfad} wurde mit dem Einbetter '{vorhanden}' gebaut, "
                    f"verlangt ist '{einbetter_name}'. Bitte eine neue Indexdatei verwenden."
                )
            self.setze_meta("einbetter", einbetter_name)
            self.setze_meta("dimension", str(dimension or 0))
            if modellpfad:
                self.setze_meta("modellpfad", modellpfad)
        self.einbetter_name = self.meta("einbetter") or "keiner"
        self.dimension = int(self.meta("dimension") or 0)
        if self.dimension:
            self.db.execute(
                "CREATE VIRTUAL TABLE IF NOT EXISTS vektoren USING vec0("
                f"abschnitt_id INTEGER PRIMARY KEY, vektor FLOAT[{self.dimension}] "
                "distance_metric=cosine)"
            )
        self.db.commit()

    def _oeffne_nur_lesend(self, mehrere_threads: bool) -> None:
        if not Path(self.pfad).is_file():
            raise FileNotFoundError(f"Index {self.pfad} nicht gefunden.")
        adresse = Path(self.pfad).resolve().as_uri() + "?mode=ro"
        self.db = sqlite3.connect(adresse, uri=True, check_same_thread=not mehrere_threads,
                                  timeout=30)
        self.db.execute("PRAGMA busy_timeout = 30000")
        self.db.enable_load_extension(True)
        sqlite_vec.load(self.db)
        self.db.enable_load_extension(False)
        self.db.execute("PRAGMA query_only = ON")
        self.einbetter_name = self.meta("einbetter") or "keiner"
        self.dimension = int(self.meta("dimension") or 0)

    # --- Metadaten -------------------------------------------------------
    def meta(self, schluessel: str) -> str | None:
        zeile = self.db.execute(
            "SELECT wert FROM meta WHERE schluessel = ?", (schluessel,)
        ).fetchone()
        return zeile[0] if zeile else None

    def setze_meta(self, schluessel: str, wert: str) -> None:
        self.db.execute(
            "INSERT INTO meta(schluessel, wert) VALUES (?, ?) "
            "ON CONFLICT(schluessel) DO UPDATE SET wert = excluded.wert",
            (schluessel, wert),
        )
        self.db.commit()

    # --- Schreiben -------------------------------------------------------
    def ist_aktuell(self, info: DateiInfo) -> bool:
        zeile = self.db.execute(
            "SELECT sha256, fehler FROM dateien WHERE rel_pfad = ?", (info.rel_pfad,)
        ).fetchone()
        return bool(zeile) and zeile[0] == info.sha256 and zeile[1] is None

    def entferne_datei(self, rel_pfad: str) -> None:
        zeile = self.db.execute(
            "SELECT id FROM dateien WHERE rel_pfad = ?", (rel_pfad,)
        ).fetchone()
        if not zeile:
            return
        ids = [z[0] for z in self.db.execute(
            "SELECT id FROM abschnitte WHERE datei_id = ?", (zeile[0],))]
        for abschnitt_id in ids:
            self.db.execute("DELETE FROM volltext WHERE rowid = ?", (abschnitt_id,))
            if self.dimension:
                self.db.execute(
                    "DELETE FROM vektoren WHERE abschnitt_id = ?", (abschnitt_id,))
        self.db.execute("DELETE FROM abschnitte WHERE datei_id = ?", (zeile[0],))
        self.db.execute("DELETE FROM befunde WHERE datei_id = ?", (zeile[0],))
        self.db.execute("DELETE FROM dateien WHERE id = ?", (zeile[0],))

    def speichere_datei(
        self,
        info: DateiInfo,
        abschnitte: list[Abschnitt],
        vektoren: np.ndarray | None,
        *,
        seiten: int = 0,
        quelle: str = "text",
        ocr_seiten: int = 0,
        ocr_quelle: str | None = None,
        text_sekunden: float = 0.0,
        ocr_sekunden: float = 0.0,
        einbett_sekunden: float = 0.0,
        fehler: str | None = None,
    ) -> int:
        """Ersetzt alle Daten zu einer Datei in einer Transaktion."""
        if vektoren is not None and len(vektoren) != len(abschnitte):
            raise ValueError("Anzahl Vektoren passt nicht zur Anzahl Abschnitte")
        with self.db:
            self.entferne_datei(info.rel_pfad)
            cur = self.db.execute(
                "INSERT INTO dateien(rel_pfad, groesse, geaendert, sha256, rechte, besitzer,"
                " seiten, zeichen, quelle, ocr_seiten, text_sekunden, ocr_sekunden,"
                " einbett_sekunden, fehler, ocr_quelle) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                (info.rel_pfad, info.groesse, info.geaendert, info.sha256, info.rechte,
                 info.besitzer, seiten, sum(len(a.text) for a in abschnitte), quelle,
                 ocr_seiten, text_sekunden, ocr_sekunden, einbett_sekunden, fehler, ocr_quelle),
            )
            datei_id = cur.lastrowid
            dateiname = re.sub(r"[\W_]+", " ", info.rel_pfad)
            for i, abschnitt in enumerate(abschnitte):
                cur = self.db.execute(
                    "INSERT INTO abschnitte(datei_id, seite, position, text) VALUES (?,?,?,?)",
                    (datei_id, abschnitt.seite, abschnitt.position, abschnitt.text),
                )
                self.db.execute(
                    "INSERT INTO volltext(rowid, text, dateiname) VALUES (?,?,?)",
                    (cur.lastrowid, abschnitt.text, dateiname),
                )
                if self.dimension and vektoren is not None:
                    self.db.execute(
                        "INSERT INTO vektoren(abschnitt_id, vektor) VALUES (?, ?)",
                        (cur.lastrowid, np.asarray(vektoren[i], dtype=np.float32).tobytes()),
                    )
        return datei_id

    def entferne_verschwundene(self, vorhandene: set[str]) -> int:
        """Löschkonzept: Was im Quellordner fehlt, verschwindet aus dem Index."""
        weg = [z[0] for z in self.db.execute("SELECT rel_pfad FROM dateien")
               if z[0] not in vorhandene]
        with self.db:
            for rel_pfad in weg:
                self.entferne_datei(rel_pfad)
        return len(weg)

    # --- Lesen -----------------------------------------------------------
    def volltext_suche(self, anfrage: str, k: int) -> list[tuple[int, float]]:
        """FTS5-Anfrage, bestes zuerst. Der Dateiname zählt halb so viel wie der Text."""
        if not anfrage:
            return []
        try:
            return self.db.execute(
                "SELECT rowid, bm25(volltext, 1.0, 0.5) AS rang FROM volltext "
                "WHERE volltext MATCH ? ORDER BY rang LIMIT ?",
                (anfrage, k),
            ).fetchall()
        except sqlite3.OperationalError:
            return []

    def vektor_suche(self, vektor: np.ndarray, k: int) -> list[tuple[int, float]]:
        if not self.dimension:
            return []
        return self.db.execute(
            "SELECT abschnitt_id, distance FROM vektoren "
            "WHERE vektor MATCH ? AND k = ? ORDER BY distance",
            (np.asarray(vektor, dtype=np.float32).tobytes(), k),
        ).fetchall()

    def abschnitte(self, ids: list[int]) -> dict[int, tuple[str, int, str]]:
        """Liefert je Abschnitt (rel_pfad, seite, text)."""
        if not ids:
            return {}
        platzhalter = ",".join("?" * len(ids))
        return {
            z[0]: (z[1], z[2], z[3])
            for z in self.db.execute(
                "SELECT a.id, d.rel_pfad, a.seite, a.text FROM abschnitte a "
                f"JOIN dateien d ON d.id = a.datei_id WHERE a.id IN ({platzhalter})",
                ids,
            )
        }

    def alle_dateien(self) -> list[str]:
        return [z[0] for z in self.db.execute("SELECT rel_pfad FROM dateien ORDER BY rel_pfad")]

    def statistik(self) -> dict:
        z = self.db.execute(
            "SELECT COUNT(*), COALESCE(SUM(seiten),0), COALESCE(SUM(ocr_seiten),0),"
            " COALESCE(SUM(text_sekunden),0), COALESCE(SUM(ocr_sekunden),0),"
            " COALESCE(SUM(einbett_sekunden),0), COALESCE(SUM(zeichen),0),"
            " COALESCE(SUM(fehler IS NOT NULL),0),"
            " COALESCE(SUM(CASE WHEN ocr_seiten > 0 THEN 1 ELSE 0 END),0),"
            " COALESCE(SUM(CASE WHEN ocr_quelle = 'claude' THEN 1 ELSE 0 END),0)"
            " FROM dateien"
        ).fetchone()
        abschnitte = self.db.execute("SELECT COUNT(*) FROM abschnitte").fetchone()[0]
        letzter = self.meta("letzter_lauf")
        return {
            "dateien": z[0], "seiten": z[1], "ocr_seiten": z[2],
            "text_sekunden": z[3], "ocr_sekunden": z[4], "einbett_sekunden": z[5],
            "zeichen": z[6], "fehler": z[7], "ocr_dateien": z[8],
            "cloud_dateien": z[9],  # Dateien, deren Seiten an die Anthropic-API gingen
            "abschnitte": abschnitte,
            "einbetter": self.einbetter_name,
            "letzter_lauf": json.loads(letzter) if letzter else None,
        }

    def fehlerliste(self) -> list[tuple[str, str]]:
        return self.db.execute(
            "SELECT rel_pfad, fehler FROM dateien WHERE fehler IS NOT NULL ORDER BY rel_pfad"
        ).fetchall()

    # --- Für Dienst und Oberfläche (Phase 1) ------------------------------
    @staticmethod
    def _eintrag(z) -> DateiEintrag:
        return DateiEintrag(z[0], z[1] or 0, z[2] or 0.0, z[3] or 0, z[4] or "text", z[5])

    _EINTRAG_SPALTEN = "rel_pfad, groesse, geaendert, seiten, quelle, fehler"

    def datei_eintraege(self, rel_pfade: list[str]) -> dict[str, DateiEintrag]:
        """Einträge zu den genannten Indexpfaden. Unbekannte Pfade fehlen im Ergebnis."""
        ergebnis: dict[str, DateiEintrag] = {}
        for start in range(0, len(rel_pfade), 500):
            stueck = rel_pfade[start : start + 500]
            platzhalter = ",".join("?" * len(stueck))
            for z in self.db.execute(
                f"SELECT {self._EINTRAG_SPALTEN} FROM dateien WHERE rel_pfad IN ({platzhalter})",
                stueck,
            ):
                ergebnis[z[0]] = self._eintrag(z)
        return ergebnis

    def eintraege_im_bereich(self, praefix: str) -> list[DateiEintrag]:
        """Alle Einträge, deren Indexpfad mit `praefix` beginnt (z. B. "korpus/")."""
        return [
            self._eintrag(z)
            for z in self.db.execute(
                f"SELECT {self._EINTRAG_SPALTEN} FROM dateien "
                "WHERE substr(rel_pfad, 1, ?) = ? ORDER BY rel_pfad",
                (len(praefix), praefix),
            )
        ]

    def zaehle_bereich(self, praefix: str) -> tuple[int, int]:
        """(Dateien, davon mit Fehler) im Bereich."""
        z = self.db.execute(
            "SELECT COUNT(*), COALESCE(SUM(fehler IS NOT NULL), 0) FROM dateien "
            "WHERE substr(rel_pfad, 1, ?) = ?",
            (len(praefix), praefix),
        ).fetchone()
        return z[0], z[1]

    def entferne_bereich(self, praefix: str) -> int:
        """Löscht alle Dateien eines Bereichs aus dem Index (Quellordner entfernt)."""
        weg = [e.rel_pfad for e in self.eintraege_im_bereich(praefix)]
        with self.db:
            for rel_pfad in weg:
                self.entferne_datei(rel_pfad)
        return len(weg)

    def setze_dateistand(self, praefix: str, stand: dict[str, tuple[int, float]]) -> int:
        """Trägt Größe und Änderungsdatum nach, ohne den Inhalt anzufassen.

        Gedacht für Dateien, die nur ein neues Datum bekommen haben (gleiche
        Prüfsumme): Sonst sähe der Abgleich sie jedes Mal wieder als geändert.
        `stand` hat Pfade relativ zum Quellordner."""
        geaendert = 0
        with self.db:
            for eintrag in self.eintraege_im_bereich(praefix):
                neu = stand.get(eintrag.rel_pfad[len(praefix):])
                if neu and (neu[0] != eintrag.groesse or neu[1] != eintrag.geaendert):
                    self.db.execute(
                        "UPDATE dateien SET groesse = ?, geaendert = ? WHERE rel_pfad = ?",
                        (neu[0], neu[1], eintrag.rel_pfad),
                    )
                    geaendert += 1
        return geaendert

    def abschnitte_der_datei(self, rel_pfad: str, seite: int | None = None) -> list[IndexAbschnitt]:
        """Abschnitte einer Datei in Lesereihenfolge, auf Wunsch nur einer Seite."""
        sql = ("SELECT a.id, a.seite, a.position, a.text FROM abschnitte a "
               "JOIN dateien d ON d.id = a.datei_id WHERE d.rel_pfad = ?")
        werte: list = [rel_pfad]
        if seite is not None:
            sql += " AND a.seite = ?"
            werte.append(seite)
        return [IndexAbschnitt(*z) for z in self.db.execute(sql + " ORDER BY a.position", werte)]

    def seite_des_abschnitts(self, abschnitt_id: int) -> tuple[str, int] | None:
        """(Indexpfad, Seite) zu einem Abschnitt, oder None."""
        z = self.db.execute(
            "SELECT d.rel_pfad, a.seite FROM abschnitte a JOIN dateien d ON d.id = a.datei_id "
            "WHERE a.id = ?", (abschnitt_id,),
        ).fetchone()
        return (z[0], z[1]) if z else None

    # --- Analyse und Bericht (Phase 2) --------------------------------------
    @staticmethod
    def _bereich_sql(praefix: str) -> tuple[str, tuple]:
        return ("substr(d.rel_pfad, 1, ?) = ?", (len(praefix), praefix)) if praefix else ("1 = 1", ())

    def ohne_befund(self, regelstand: str, praefix: str = "") -> list[str]:
        """Indexpfade, die noch nicht oder mit einem anderen Regelstand analysiert sind."""
        wo, werte = self._bereich_sql(praefix)
        return [z[0] for z in self.db.execute(
            "SELECT d.rel_pfad FROM dateien d LEFT JOIN befunde b ON b.datei_id = d.id "
            f"WHERE {wo} AND (b.datei_id IS NULL OR b.regelstand != ?) ORDER BY d.rel_pfad",
            (*werte, regelstand))]

    def mittlerer_vektor(self, rel_pfad: str) -> bytes | None:
        """Mittel der Abschnittsvektoren einer Datei, auf Länge 1 gebracht (float32)."""
        if not self.dimension:
            return None
        ids = [z[0] for z in self.db.execute(
            "SELECT a.id FROM abschnitte a JOIN dateien d ON d.id = a.datei_id WHERE d.rel_pfad = ?",
            (rel_pfad,))]
        vektoren = []
        for start in range(0, len(ids), 500):
            stueck = ids[start:start + 500]
            platzhalter = ",".join("?" * len(stueck))
            vektoren += [np.frombuffer(z[0], dtype=np.float32) for z in self.db.execute(
                f"SELECT vektor FROM vektoren WHERE abschnitt_id IN ({platzhalter})", stueck)]
        if not vektoren:
            return None
        mittel = np.mean(vektoren, axis=0)
        laenge = float(np.linalg.norm(mittel))
        if not laenge:
            return None
        return (mittel / laenge).astype(np.float32).tobytes()

    def speichere_befund(self, befund: Befund) -> None:
        with self.db:
            self.db.execute(
                "INSERT OR REPLACE INTO befunde(datei_id, regelstand, vorschlag, gruende, personendaten,"
                " kennzeichnung, text_hash, signatur, vektor, analysiert) "
                "SELECT id, ?, ?, ?, ?, ?, ?, ?, ?, ? FROM dateien WHERE rel_pfad = ?",
                (befund.regelstand, befund.vorschlag,
                 json.dumps(list(befund.gruende), ensure_ascii=False),
                 json.dumps([[f.art, f.anzahl, list(f.seiten), f.beispiel] for f in befund.personendaten],
                            ensure_ascii=False),
                 befund.kennzeichnung, befund.text_hash, befund.signatur, befund.vektor,
                 befund.analysiert, befund.rel_pfad))

    def inventar(self, praefix: str = "") -> list[Inventareintrag]:
        """Alle Dateien (eines Bereichs) mit ihrem Befund, ohne Signatur und Vektor."""
        wo, werte = self._bereich_sql(praefix)
        ergebnis = []
        for z in self.db.execute(
            "SELECT d.rel_pfad, d.groesse, d.geaendert, d.seiten, d.quelle, d.sha256, d.fehler,"
            " b.regelstand, b.vorschlag, b.gruende, b.personendaten, b.kennzeichnung, b.text_hash,"
            " b.analysiert FROM dateien d LEFT JOIN befunde b ON b.datei_id = d.id "
            f"WHERE {wo} ORDER BY d.rel_pfad", werte):
            befund = None
            if z[7] is not None:
                befund = Befund(
                    rel_pfad=z[0], regelstand=z[7], vorschlag=z[8],
                    gruende=tuple(json.loads(z[9] or "[]")),
                    personendaten=tuple(Personenfund(f[0], f[1], tuple(f[2]), f[3])
                                        for f in json.loads(z[10] or "[]")),
                    kennzeichnung=z[11], text_hash=z[12], analysiert=z[13] or 0.0)
            ergebnis.append(Inventareintrag(z[0], z[1] or 0, z[2] or 0.0, z[3] or 0, z[4] or "text",
                                            z[5] or "", z[6], befund))
        return ergebnis

    def duplikat_merkmale(self, praefix: str = "") -> list[tuple[str, str, int, str | None, bytes | None]]:
        """Je Datei (Pfad, SHA-256, Größe, Text-Prüfsumme, Signatur) für die Duplikatsuche."""
        wo, werte = self._bereich_sql(praefix)
        return [(z[0], z[1] or "", z[2] or 0, z[3], z[4]) for z in self.db.execute(
            "SELECT d.rel_pfad, d.sha256, d.groesse, b.text_hash, b.signatur FROM dateien d "
            f"LEFT JOIN befunde b ON b.datei_id = d.id WHERE {wo} AND d.fehler IS NULL "
            "ORDER BY d.rel_pfad", werte)]

    def befund_vektoren(self, praefix: str = "", nur: list[str] | None = None):
        """Liefert nach und nach (Pfad, Vektor) für Dateien mit gespeichertem
        Dokumentvektor. Mit `nur` genau für diese Pfade."""
        if nur is not None:
            for start in range(0, len(nur), 500):
                stueck = nur[start:start + 500]
                platzhalter = ",".join("?" * len(stueck))
                for z in self.db.execute(
                    "SELECT d.rel_pfad, b.vektor FROM dateien d JOIN befunde b ON b.datei_id = d.id "
                    f"WHERE b.vektor IS NOT NULL AND d.rel_pfad IN ({platzhalter})", stueck):
                    yield z[0], np.frombuffer(z[1], dtype=np.float32)
            return
        wo, werte = self._bereich_sql(praefix)
        zeiger = self.db.execute(
            "SELECT d.rel_pfad, b.vektor FROM dateien d JOIN befunde b ON b.datei_id = d.id "
            f"WHERE {wo} AND b.vektor IS NOT NULL ORDER BY d.rel_pfad", werte)
        for z in zeiger:
            yield z[0], np.frombuffer(z[1], dtype=np.float32)

    def schreibe_einstufung(self, einstufung: Einstufung) -> None:
        """Fügt eine Entscheidung an. Frühere Zeilen bleiben als Verlauf stehen."""
        if einstufung.ziel not in ("datei", "ordner"):
            raise ValueError(f"Unbekanntes Ziel: {einstufung.ziel}")
        with self.db:
            self.db.execute(
                "INSERT INTO einstufungen(ziel, pfad, stufe, von, am, sha256, vorschlag, anmerkung,"
                " herkunft) VALUES (?,?,?,?,?,?,?,?,?)",
                (einstufung.ziel, einstufung.pfad, einstufung.stufe, einstufung.von, einstufung.am,
                 einstufung.sha256, einstufung.vorschlag, einstufung.anmerkung, einstufung.herkunft))

    _EINSTUFUNG_SPALTEN = "ziel, pfad, stufe, von, am, sha256, vorschlag, anmerkung, herkunft"

    def einstufungen(self) -> list[Einstufung]:
        """Die gültigen Einstufungen: je Ziel die letzte Zeile, ohne zurückgenommene."""
        return [Einstufung(z[0], z[1], z[2], z[3], z[4], z[5], z[6], z[7] or "", z[8] or "docnode")
                for z in self.db.execute(
                    f"SELECT {self._EINSTUFUNG_SPALTEN} FROM einstufungen WHERE id IN "
                    "(SELECT MAX(id) FROM einstufungen GROUP BY ziel, pfad) AND stufe IS NOT NULL "
                    "ORDER BY pfad")]

    def einstufungsverlauf(self, pfad: str | None = None, hoechstens: int = 1000) -> list[Einstufung]:
        """Alle Entscheidungen, neueste zuerst, auf Wunsch nur zu einem Pfad."""
        sql = f"SELECT {self._EINSTUFUNG_SPALTEN} FROM einstufungen"
        werte: list = []
        if pfad is not None:
            sql += " WHERE pfad = ?"
            werte.append(pfad)
        werte.append(hoechstens)
        return [Einstufung(z[0], z[1], z[2], z[3], z[4], z[5], z[6], z[7] or "", z[8] or "docnode")
                for z in self.db.execute(sql + " ORDER BY id DESC LIMIT ?", werte)]

    # --- Lenkung: Freigabe und Prüfdatum ----------------------------------------
    _LENKUNG_SPALTEN = ("ziel, pfad, freigegeben_von, freigegeben_am, pruefdatum, von, am, sha256,"
                        " herkunft, anmerkung")

    @staticmethod
    def _lenkung(z) -> Lenkung:
        return Lenkung(z[0], z[1], z[2], z[3], z[4], z[5], z[6], z[7], z[8] or "docnode", z[9] or "")

    def schreibe_lenkung(self, lenkung: Lenkung) -> None:
        """Fügt eine Angabe an. Frühere Zeilen bleiben als Verlauf stehen."""
        if lenkung.ziel not in ("datei", "ordner"):
            raise ValueError(f"Unbekanntes Ziel: {lenkung.ziel}")
        with self.db:
            self.db.execute(
                f"INSERT INTO lenkung({self._LENKUNG_SPALTEN}) VALUES (?,?,?,?,?,?,?,?,?,?)",
                (lenkung.ziel, lenkung.pfad, lenkung.freigegeben_von, lenkung.freigegeben_am,
                 lenkung.pruefdatum, lenkung.von, lenkung.am, lenkung.sha256, lenkung.herkunft,
                 lenkung.anmerkung))

    def lenkungen(self) -> list[Lenkung]:
        """Die gültigen Angaben: je Ziel die letzte Zeile, ohne leere."""
        return [self._lenkung(z) for z in self.db.execute(
            f"SELECT {self._LENKUNG_SPALTEN} FROM lenkung WHERE id IN "
            "(SELECT MAX(id) FROM lenkung GROUP BY ziel, pfad) "
            "AND (freigegeben_von IS NOT NULL OR pruefdatum IS NOT NULL) ORDER BY pfad")]

    def lenkungsverlauf(self, pfad: str | None = None, hoechstens: int = 1000) -> list[Lenkung]:
        sql = f"SELECT {self._LENKUNG_SPALTEN} FROM lenkung"
        werte: list = []
        if pfad is not None:
            sql += " WHERE pfad = ?"
            werte.append(pfad)
        werte.append(hoechstens)
        return [self._lenkung(z) for z in self.db.execute(sql + " ORDER BY id DESC LIMIT ?", werte)]

    # --- Windows-Rechte (Phase 3) ---------------------------------------------
    def setze_pfadrechte(self, praefix: str, rechte: dict[str, bytes], gelesen: float) -> dict:
        """Ersetzt die gespeicherten Rechte aller Pfade unter `praefix` durch `rechte`
        (Indexpfad -> Sicherheitsbeschreibung, Ordner mit '/' am Ende).

        Pfade, die nicht mehr vorkommen, verlieren ihre Rechte und sind damit für
        niemanden mehr lesbar. Liefert Zahlen zum Abgleich."""
        vorher = {z[0]: z[1] for z in self.db.execute(
            "SELECT p.rel_pfad, b.sha256 FROM pfad_rechte p JOIN rechte_beschreibungen b "
            "ON b.id = p.beschreibung_id WHERE substr(p.rel_pfad, 1, ?) = ?",
            (len(praefix), praefix))}
        ids: dict[str, int] = {}
        geaendert = 0
        with self.db:
            for rel_pfad, daten in rechte.items():
                summe = hashlib.sha256(daten).hexdigest()
                if summe not in ids:
                    self.db.execute("INSERT OR IGNORE INTO rechte_beschreibungen(sha256, daten) "
                                    "VALUES (?, ?)", (summe, daten))
                    ids[summe] = self.db.execute(
                        "SELECT id FROM rechte_beschreibungen WHERE sha256 = ?", (summe,)).fetchone()[0]
                if vorher.get(rel_pfad) != summe:
                    geaendert += 1
                self.db.execute(
                    "INSERT INTO pfad_rechte(rel_pfad, beschreibung_id, gelesen) VALUES (?, ?, ?) "
                    "ON CONFLICT(rel_pfad) DO UPDATE SET beschreibung_id = excluded.beschreibung_id, "
                    "gelesen = excluded.gelesen", (rel_pfad, ids[summe], gelesen))
            weg = [p for p in vorher if p not in rechte]
            self.db.executemany("DELETE FROM pfad_rechte WHERE rel_pfad = ?", [(p,) for p in weg])
            self.db.execute("DELETE FROM rechte_beschreibungen WHERE id NOT IN "
                            "(SELECT beschreibung_id FROM pfad_rechte)")
        return {"pfade": len(rechte), "geaendert": geaendert, "entfernt": len(weg),
                "verschiedene": len(ids)}

    # Großer Abgleich in Stufen: merken (in Stapeln), dann je Freigabe in einem Zug übernehmen.
    def beginne_rechteabgleich(self, lauf: float) -> None:
        with self.db:
            self.db.execute("DELETE FROM pfad_rechte_neu")  # Reste abgebrochener Läufe

    def merke_pfadrechte(self, lauf: float, rechte: dict[str, bytes]) -> None:
        with self.db:
            self.db.executemany(
                "INSERT OR REPLACE INTO pfad_rechte_neu(lauf, rel_pfad, sha256, daten) VALUES (?, ?, ?, ?)",
                [(lauf, pfad, hashlib.sha256(daten).hexdigest(), daten) for pfad, daten in rechte.items()])

    def uebernimm_pfadrechte(self, praefix: str, lauf: float) -> dict:
        """Ersetzt die Rechte aller Pfade unter `praefix` durch die gemerkten dieses Laufs,
        in einer Transaktion. Liefert Zahlen wie `setze_pfadrechte`."""
        bereich = "substr(rel_pfad, 1, ?) = ?"
        wo = (len(praefix), praefix)
        with self.db:
            pfade, verschiedene = self.db.execute(
                f"SELECT COUNT(*), COUNT(DISTINCT sha256) FROM pfad_rechte_neu WHERE lauf = ? AND {bereich}",
                (lauf, *wo)).fetchone()
            geaendert = self.db.execute(
                f"SELECT COUNT(*) FROM pfad_rechte_neu n WHERE n.lauf = ? AND {bereich} AND NOT EXISTS ("
                "SELECT 1 FROM pfad_rechte p JOIN rechte_beschreibungen b ON b.id = p.beschreibung_id "
                "WHERE p.rel_pfad = n.rel_pfad AND b.sha256 = n.sha256)", (lauf, *wo)).fetchone()[0]
            entfernt = self.db.execute(
                f"SELECT COUNT(*) FROM pfad_rechte WHERE {bereich} AND rel_pfad NOT IN ("
                "SELECT rel_pfad FROM pfad_rechte_neu WHERE lauf = ?)", (*wo, lauf)).fetchone()[0]
            self.db.execute(
                "INSERT OR IGNORE INTO rechte_beschreibungen(sha256, daten) "
                f"SELECT sha256, daten FROM pfad_rechte_neu WHERE lauf = ? AND {bereich} GROUP BY sha256",
                (lauf, *wo))
            self.db.execute(f"DELETE FROM pfad_rechte WHERE {bereich}", wo)
            self.db.execute(
                "INSERT INTO pfad_rechte(rel_pfad, beschreibung_id, gelesen) "
                "SELECT n.rel_pfad, b.id, ? FROM pfad_rechte_neu n JOIN rechte_beschreibungen b "
                f"ON b.sha256 = n.sha256 WHERE n.lauf = ? AND substr(n.rel_pfad, 1, ?) = ?",
                (lauf, lauf, *wo))
            self.db.execute(f"DELETE FROM pfad_rechte_neu WHERE lauf = ? AND {bereich}", (lauf, *wo))
            self.db.execute("DELETE FROM rechte_beschreibungen WHERE id NOT IN "
                            "(SELECT beschreibung_id FROM pfad_rechte)")
        return {"pfade": pfade, "geaendert": geaendert, "entfernt": entfernt,
                "verschiedene": verschiedene}

    def verwirf_rechteabgleich(self, lauf: float) -> None:
        with self.db:
            self.db.execute("DELETE FROM pfad_rechte_neu WHERE lauf = ?", (lauf,))

    def sperre_andere_verzeichniskonten(self, namen: list[str], gelesen: float) -> int:
        """Konten, die das Verzeichnis nicht mehr kennt, gelten als gesperrt. Liefert ihre Zahl."""
        behalten = {n.lower() for n in namen}
        weg = [z[0] for z in self.db.execute("SELECT name FROM verzeichnis_konten WHERE aktiv = 1")
               if z[0] not in behalten]
        with self.db:
            self.db.executemany("UPDATE verzeichnis_konten SET aktiv = 0, gelesen = ? WHERE name = ?",
                                [(gelesen, n) for n in weg])
        return len(weg)

    def rechteuebersicht(self) -> dict:
        """Zahlen zum gespeicherten Stand der Rechte (für Meldungen)."""
        try:
            pfade, aeltester = self.db.execute("SELECT COUNT(*), MIN(gelesen) FROM pfad_rechte").fetchone()
            konten = self.db.execute("SELECT COUNT(*) FROM verzeichnis_konten WHERE aktiv = 1").fetchone()[0]
        except sqlite3.OperationalError:
            return {"pfade": 0, "aeltester": None, "konten": 0}
        return {"pfade": pfade, "aeltester": aeltester, "konten": konten}

    def rechtestand_je_ordner(self) -> dict:
        """Für die Verwaltung: je Quellordner (Kennung) wie viele Dateien im Index stehen, für wie
        viele davon Rechte gespeichert sind und von wann sie stammen. Dazu die Zahl der Konten."""
        ordner: dict[str, dict] = {}

        def eintrag(kennung: str) -> dict:
            return ordner.setdefault(kennung, {"kennung": kennung, "dateien": 0, "dateien_mit_rechten": 0,
                                               "pfade": 0, "gelesen": None, "freigaberechte": False})
        try:
            for kennung, dateien, mit in self.db.execute(
                    "SELECT substr(d.rel_pfad, 1, instr(d.rel_pfad, '/') - 1), COUNT(*), COUNT(p.rel_pfad) "
                    "FROM dateien d LEFT JOIN pfad_rechte p ON p.rel_pfad = d.rel_pfad "
                    "WHERE instr(d.rel_pfad, '/') > 0 GROUP BY 1"):
                eintrag(kennung).update(dateien=dateien, dateien_mit_rechten=mit)
            for kennung, pfade, gelesen in self.db.execute(
                    "SELECT CASE WHEN instr(rel_pfad, '/') > 0 THEN substr(rel_pfad, 1, instr(rel_pfad, '/') - 1) "
                    "ELSE rel_pfad END, COUNT(*), MIN(gelesen) FROM pfad_rechte GROUP BY 1"):
                eintrag(kennung).update(pfade=pfade, gelesen=gelesen)
            for (kennung,) in self.db.execute("SELECT kennung FROM freigabe_rechte"):
                eintrag(kennung)["freigaberechte"] = True
            aktiv, gesperrt = self.db.execute(
                "SELECT COALESCE(SUM(aktiv = 1), 0), COALESCE(SUM(aktiv = 0), 0) FROM verzeichnis_konten").fetchone()
        except sqlite3.OperationalError:  # älterer Index ohne Rechtetabellen
            return {"ordner": [], "konten": {"aktiv": 0, "gesperrt": 0}}
        return {"ordner": sorted(ordner.values(), key=lambda o: o["kennung"]),
                "konten": {"aktiv": aktiv, "gesperrt": gesperrt}}

    def pfadrechte(self, rel_pfade: list[str]) -> dict[str, Rechtestand]:
        """Gespeicherte Rechte je Indexpfad. Pfade ohne Eintrag fehlen im Ergebnis."""
        ergebnis: dict[str, Rechtestand] = {}
        try:
            for ab in range(0, len(rel_pfade), 500):
                teil = rel_pfade[ab:ab + 500]
                marken = ",".join("?" * len(teil))
                for z in self.db.execute(
                        "SELECT p.rel_pfad, b.sha256, b.daten, p.gelesen FROM pfad_rechte p "
                        "JOIN rechte_beschreibungen b ON b.id = p.beschreibung_id "
                        f"WHERE p.rel_pfad IN ({marken})", teil):
                    ergebnis[z[0]] = Rechtestand(z[1], bytes(z[2]), z[3])
        except sqlite3.OperationalError:  # älterer Index ohne Rechtetabellen
            return {}
        return ergebnis

    def setze_freigaberechte(self, kennung: str, daten: bytes, gelesen: float) -> None:
        with self.db:
            self.db.execute("INSERT OR REPLACE INTO freigabe_rechte(kennung, daten, gelesen) "
                            "VALUES (?, ?, ?)", (kennung, daten, gelesen))

    def freigaberechte(self, kennung: str) -> Rechtestand | None:
        try:
            z = self.db.execute("SELECT daten, gelesen FROM freigabe_rechte WHERE kennung = ?",
                                (kennung,)).fetchone()
        except sqlite3.OperationalError:
            return None
        if z is None:
            return None
        daten = bytes(z[0])
        return Rechtestand(hashlib.sha256(daten).hexdigest(), daten, z[1])

    def setze_verzeichniskonto(self, benutzer: Benutzer, aktiv: bool, gelesen: float) -> None:
        with self.db:
            self.db.execute(
                "INSERT OR REPLACE INTO verzeichnis_konten(name, sid, gruppen, aktiv, gelesen) "
                "VALUES (?, ?, ?, ?, ?)",
                (benutzer.name.lower(), benutzer.sid, json.dumps(sorted(benutzer.gruppen)),
                 int(aktiv), gelesen))

    def verzeichniskonto(self, name: str) -> Verzeichniskonto | None:
        try:
            z = self.db.execute("SELECT name, sid, gruppen, aktiv, gelesen FROM verzeichnis_konten "
                                "WHERE name = ?", (name.lower(),)).fetchone()
        except sqlite3.OperationalError:
            return None
        if z is None:
            return None
        benutzer = Benutzer(name=z[0], gruppen=tuple(json.loads(z[2])), herkunft="domaene", sid=z[1])
        return Verzeichniskonto(benutzer, bool(z[3]), z[4])

    def schliessen(self) -> None:
        self.db.close()


class Bereich:
    """Sicht auf den Teil des Index, der zu einem Quellordner gehört.

    Der Dienst hält mehrere Quellordner in einem Index. Jeder Indexpfad beginnt
    mit der Kennung des Ordners (`<kennung>/...`). Die Pipeline kennt nur Pfade
    relativ zum Quellordner. Diese Sicht setzt beim Schreiben die Kennung davor
    und beschränkt das Löschen verschwundener Dateien auf den eigenen Bereich.
    Alles andere reicht sie an den Speicher durch.
    """

    def __init__(self, speicher: Speicher, kennung: str):
        if not kennung or "/" in kennung:
            raise ValueError(f"Ungültige Kennung: {kennung!r}")
        self._speicher = speicher
        self.kennung = kennung
        self.praefix = kennung + "/"

    def _mit_praefix(self, info: DateiInfo) -> DateiInfo:
        return replace(info, rel_pfad=self.praefix + info.rel_pfad)

    def ist_aktuell(self, info: DateiInfo) -> bool:
        return self._speicher.ist_aktuell(self._mit_praefix(info))

    def speichere_datei(self, info: DateiInfo, *args, **kwargs) -> int:
        return self._speicher.speichere_datei(self._mit_praefix(info), *args, **kwargs)

    def entferne_datei(self, rel_pfad: str) -> None:
        self._speicher.entferne_datei(self.praefix + rel_pfad)

    def entferne_verschwundene(self, vorhandene: set[str]) -> int:
        weg = [e.rel_pfad for e in self._speicher.eintraege_im_bereich(self.praefix)
               if e.rel_pfad[len(self.praefix):] not in vorhandene]
        with self._speicher.db:
            for rel_pfad in weg:
                self._speicher.entferne_datei(rel_pfad)
        return len(weg)

    def alle_dateien(self) -> list[str]:
        return [e.rel_pfad[len(self.praefix):]
                for e in self._speicher.eintraege_im_bereich(self.praefix)]

    def __getattr__(self, name: str):
        return getattr(self._speicher, name)
