"""Schritt 5: SQLite mit Volltextindex (FTS5) und Vektorindex (sqlite-vec).

Die Speicherschicht ist bewusst die einzige Stelle mit SQL, damit später ein
Wechsel auf Postgres mit pgvector möglich bleibt.
"""

from __future__ import annotations

import json
import re
import sqlite3
from pathlib import Path

import numpy as np
import sqlite_vec

from .typen import Abschnitt, DateiInfo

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
    ):
        """Öffnet oder erstellt den Index.

        Mit `einbetter_name` (Indexieren) wird geprüft, dass ein bestehender Index
        mit demselben Einbetter gebaut wurde. Ohne (Suchen) gilt, was im Index steht.
        """
        self.pfad = str(pfad)
        if self.pfad != ":memory:":
            Path(self.pfad).parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(self.pfad)
        self.db.execute("PRAGMA foreign_keys = ON")
        self.db.enable_load_extension(True)
        sqlite_vec.load(self.db)
        self.db.enable_load_extension(False)
        self.db.executescript(_SCHEMA)
        # Ältere Indexdateien kennen die Spalte noch nicht.
        if "ocr_quelle" not in {z[1] for z in self.db.execute("PRAGMA table_info(dateien)")}:
            self.db.execute("ALTER TABLE dateien ADD COLUMN ocr_quelle TEXT")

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

    def schliessen(self) -> None:
        self.db.close()
