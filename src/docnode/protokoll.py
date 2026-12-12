"""Protokoll der Abfragen von außen (Claude-Anbindung).

Je Abfrage eine Zeile JSON: wann, wer, welches Werkzeug, welche Frage und welche
Dateien in der Antwort standen. Der Inhalt der Dokumente wird nicht mitgeschrieben.
So lässt sich später nachvollziehen, welche Dateien an Claude gegangen sind.
Die Datei liegt neben dem Index, nie in einem Quellordner.
"""

from __future__ import annotations

import json
import threading
from datetime import datetime, timezone
from pathlib import Path

from .typen import Benutzer


def standardpfad(db_pfad: Path | str) -> Path:
    """`index/dienst.db` ergibt `index/dienst.claude-protokoll.jsonl`."""
    db = Path(db_pfad)
    return db.with_name(db.stem + ".claude-protokoll.jsonl")


class Protokoll:
    def __init__(self, pfad: Path | str | None):
        """`None` schaltet das Protokoll aus (nur für Tests gedacht)."""
        self.pfad = Path(pfad) if pfad is not None else None
        self._sperre = threading.Lock()

    def schreibe(self, benutzer: Benutzer, werkzeug: str, *, frage: str | None = None,
                 dateien: list[str] | None = None, zeichen: int = 0,
                 abgelehnt: str | None = None, sprachmodell: str | None = None) -> None:
        if self.pfad is None:
            return
        eintrag = {
            "zeit": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "benutzer": benutzer.name,
            "herkunft": benutzer.herkunft,
            "werkzeug": werkzeug,
            "frage": frage,
            "dateien": dateien or [],
            "zeichen": zeichen,  # so viel Dokumenttext stand in der Antwort
        }
        if abgelehnt:
            eintrag["abgelehnt"] = abgelehnt
        if sprachmodell:  # Assistent: an dieses Modell gingen Frage und Fundstellen
            eintrag["sprachmodell"] = sprachmodell
        zeile = json.dumps(eintrag, ensure_ascii=False)
        with self._sperre:
            self.pfad.parent.mkdir(parents=True, exist_ok=True)
            with open(self.pfad, "a", encoding="utf-8") as datei:
                datei.write(zeile + "\n")

    def lies(self) -> list[dict]:
        if self.pfad is None or not self.pfad.exists():
            return []
        with open(self.pfad, encoding="utf-8") as datei:
            return [json.loads(zeile) for zeile in datei if zeile.strip()]

    def lies_letzte(self, anzahl: int = 200, *, benutzer: str | None = None) -> list[dict]:
        """Die jüngsten Einträge, neueste zuerst. Kaputte Zeilen werden übersprungen."""
        if self.pfad is None or not self.pfad.exists():
            return []
        gesucht = benutzer.strip().lower() if benutzer else None
        treffer: list[dict] = []
        with self._sperre, open(self.pfad, encoding="utf-8") as datei:
            for zeile in datei:
                try:
                    eintrag = json.loads(zeile)
                except ValueError:
                    continue
                if not isinstance(eintrag, dict):
                    continue
                if gesucht and str(eintrag.get("benutzer", "")).lower() != gesucht:
                    continue
                treffer.append(eintrag)
                if len(treffer) > 4 * anzahl:
                    del treffer[:-anzahl]
        return treffer[-anzahl:][::-1]
