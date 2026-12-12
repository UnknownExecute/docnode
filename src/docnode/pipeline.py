"""Die Pipeline: einlesen -> Text -> OCR -> Abschnitte -> Einbettung -> Index."""

from __future__ import annotations

import json
import os
import platform
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Callable

from . import ocr as ocr_modul
from .abschnitte import bilde_abschnitte
from .einbettung import Einbetter
from .einlesen import durchlaufe, zaehle_nicht_unterstuetzt
from .speicher import Speicher
from .text import TextFehler, braucht_ocr, lies_text, sichtbare_zeichen
from .typen import DateiInfo, Seite

# So viele Dateien werden gemeinsam gelesen, per OCR erkannt und dann eingebettet.
# Begrenzt den Speicherbedarf und hält den Lauf fortsetzbar.
STAPEL = 32


@dataclass
class Laufbericht:
    dateien_gesamt: int = 0
    dateien_neu: int = 0
    dateien_unveraendert: int = 0
    dateien_entfernt: int = 0
    dateien_fehler: int = 0
    seiten: int = 0  # Seiten der in diesem Lauf verarbeiteten Dateien
    ocr_seiten: int = 0
    abschnitte: int = 0
    text_sekunden: float = 0.0
    ocr_sekunden: float = 0.0  # Summe der Laufzeiten je Datei (bei parallelem Lauf mehr als die Uhrzeit)
    ocr_wand_sekunden: float = 0.0  # tatsächlich vergangene Zeit in der OCR
    ocr_quelle: str = "lokal"
    ocr_kerne: int = 0
    einbett_sekunden: float = 0.0
    gesamt_sekunden: float = 0.0
    kerne: int = 0
    rechner: str = ""
    nicht_unterstuetzt: dict[str, int] = field(default_factory=dict)

    @staticmethod
    def _pro_minute(menge: float, sekunden: float) -> float | None:
        return round(menge / sekunden * 60, 1) if sekunden > 0 and menge else None

    @property
    def seiten_pro_minute(self) -> float | None:
        return self._pro_minute(self.seiten, self.gesamt_sekunden)

    @property
    def ocr_seiten_pro_minute(self) -> float | None:
        return self._pro_minute(self.ocr_seiten, self.ocr_wand_sekunden)

    @property
    def einbett_seiten_pro_minute(self) -> float | None:
        return self._pro_minute(self.seiten, self.einbett_sekunden)

    @property
    def einbett_abschnitte_pro_minute(self) -> float | None:
        return self._pro_minute(self.abschnitte, self.einbett_sekunden)


def pruefe_trennung(quelle: Path, *ziele: Path) -> None:
    """Regel: Im Quellordner wird nichts abgelegt. Index und Modelle müssen
    außerhalb liegen."""
    quelle = Path(quelle).resolve()
    for ziel in ziele:
        ziel = Path(ziel).resolve()
        if ziel == quelle or quelle in ziel.parents:
            raise ValueError(
                f"{ziel} liegt im Quellordner {quelle}. "
                "Der Quellordner wird nur gelesen, bitte einen Ort außerhalb wählen."
            )


def indexiere(
    quelle: Path,
    speicher: Speicher,
    einbetter: Einbetter | None,
    *,
    mit_ocr: bool = True,
    ocr_jobs: int | None = None,
    ocr_quelle: str = "lokal",
    ocr_modell: str = ocr_modul.CLAUDE_MODELL,
    fortschritt: Callable[[int, DateiInfo, str], None] | None = None,
) -> Laufbericht:
    """Indexiert den Ordner. Unveränderte Dateien (gleiche Prüfsumme) werden
    übersprungen, verschwundene aus dem Index entfernt. Fehler an einzelnen
    Dateien werden vermerkt und stoppen den Lauf nicht.

    Die Dateien laufen in Stapeln: erst Text lesen, dann OCR für den ganzen Stapel
    gleichzeitig (`ocr_jobs` Kerne, Standard alle), dann Einbettung und Index.
    `ocr_quelle` ist "lokal" (Standard) oder "claude" (Cloud, nur auf Verlangen)."""
    ocr_modul.pruefe_quelle(ocr_quelle)
    quelle = Path(quelle)
    if speicher.pfad != ":memory:":
        pruefe_trennung(quelle, Path(speicher.pfad))
    bericht = Laufbericht(kerne=os.cpu_count() or 0, rechner=platform.processor() or platform.machine(),
                          ocr_quelle=ocr_quelle, ocr_kerne=ocr_jobs or os.cpu_count() or 1)
    start = time.perf_counter()
    gesehen: set[str] = set()

    stapel: list[tuple[int, DateiInfo]] = []

    def verarbeite_stapel() -> None:
        # 1. Text lesen (schnell, nacheinander)
        stand = []
        for nummer, info in stapel:
            fehler: str | None = None
            seiten: list[Seite] = []
            t0 = time.perf_counter()
            try:
                seiten = lies_text(info.pfad)
            except TextFehler as f:
                fehler = f"Text: {f}"
            t_text = time.perf_counter() - t0
            will_ocr = fehler is None and braucht_ocr(info.pfad, seiten)
            if will_ocr and not mit_ocr:
                fehler = "OCR nötig, aber abgeschaltet"
                will_ocr = False
            stand.append([nummer, info, seiten, fehler, t_text, will_ocr])

        # 2. OCR für alle Dateien des Stapels gleichzeitig
        offen = [e for e in stand if e[5]]
        t0 = time.perf_counter()
        ergebnisse = ocr_modul.ocr_parallel(
            [(e[1].pfad, e[2]) for e in offen],
            quelle=ocr_quelle, kerne=ocr_jobs, claude_modell=ocr_modell,
        )
        if offen:
            bericht.ocr_wand_sekunden += time.perf_counter() - t0
        ocr_zu = {id(e): r for e, r in zip(offen, ergebnisse)}

        # 3. Abschnitte, Einbettung, Index
        for eintrag in stand:
            nummer, info, seiten, fehler, t_text, _ = eintrag
            quelle_art = "text"
            ocr_seiten = 0
            t_ocr = t_einbett = 0.0
            ergebnis = ocr_zu.get(id(eintrag))
            if ergebnis is not None:
                t_ocr = ergebnis.sekunden
                if ergebnis.fehler:
                    fehler = f"OCR: {ergebnis.fehler}"
                else:
                    hatte_text = any(sichtbare_zeichen(s.text) > 0 for s in seiten)
                    seiten, ocr_seiten = ergebnis.seiten, ergebnis.ocr_seiten
                    quelle_art = "gemischt" if hatte_text and ocr_seiten < len(seiten) else "ocr"

            abschnitte = bilde_abschnitte(seiten) if seiten else []
            vektoren = None
            if einbetter is not None and abschnitte:
                t0 = time.perf_counter()
                try:
                    vektoren = einbetter.einbetten([a.text for a in abschnitte])
                except Exception as f:  # Modellfehler an einer Datei vermerken
                    fehler = f"Einbettung: {type(f).__name__}: {f}"
                    abschnitte = []
                t_einbett = time.perf_counter() - t0

            speicher.speichere_datei(
                info, abschnitte, vektoren,
                seiten=len(seiten), quelle=quelle_art, ocr_seiten=ocr_seiten,
                ocr_quelle=ocr_quelle if ocr_seiten else None,
                text_sekunden=t_text, ocr_sekunden=t_ocr, einbett_sekunden=t_einbett,
                fehler=fehler,
            )
            bericht.dateien_neu += 1
            bericht.dateien_fehler += fehler is not None
            bericht.seiten += len(seiten)
            bericht.ocr_seiten += ocr_seiten
            bericht.abschnitte += len(abschnitte)
            bericht.text_sekunden += t_text
            bericht.ocr_sekunden += t_ocr
            bericht.einbett_sekunden += t_einbett
            if fortschritt:
                fortschritt(nummer, info, fehler or quelle_art)
        stapel.clear()

    for nummer, info in enumerate(durchlaufe(quelle), start=1):
        gesehen.add(info.rel_pfad)
        bericht.dateien_gesamt += 1
        if speicher.ist_aktuell(info):
            bericht.dateien_unveraendert += 1
            if fortschritt:
                fortschritt(nummer, info, "unverändert")
            continue
        stapel.append((nummer, info))
        if len(stapel) >= STAPEL:
            verarbeite_stapel()
    if stapel:
        verarbeite_stapel()

    bericht.dateien_entfernt = speicher.entferne_verschwundene(gesehen)
    bericht.gesamt_sekunden = time.perf_counter() - start
    bericht.nicht_unterstuetzt = zaehle_nicht_unterstuetzt(quelle)
    if bericht.dateien_neu:  # nur Läufe mit echter Arbeit sind als Messung brauchbar
        speicher.setze_meta("letzter_lauf", json.dumps(asdict(bericht)))
    return bericht
