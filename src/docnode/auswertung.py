"""Auswertung: liest fragen.csv und misst Trefferquote und Durchsatz.

fragen.csv hat die Spalten `frage` und `erwartete_datei` (Pfad relativ zum
Quellordner oder nur der Dateiname). Eine dritte Spalte `art` ist freiwillig
(z. B. wortgleich / umschrieben) und führt zu einer getrennten Auswertung.
Trennzeichen Komma oder Semikolon, eine Kopfzeile ist freiwillig.
"""

from __future__ import annotations

import csv
import statistics
import time
from dataclasses import dataclass, field
from pathlib import Path

from .einbettung import Einbetter
from .speicher import Speicher
from .suche import suche_dokumente

STUFEN = (1, 5, 10)


@dataclass
class Frage:
    frage: str
    erwartete_datei: str
    art: str = ""


@dataclass
class Ergebnis:
    modus: str
    raenge: list[int | None]  # Rang des erwarteten Dokuments je Frage, None = nicht in Top 10
    millisekunden: list[float] = field(default_factory=list)

    def quote(self, stufe: int, auswahl: list[int] | None = None) -> float:
        raenge = self.raenge if auswahl is None else [self.raenge[i] for i in auswahl]
        if not raenge:
            return 0.0
        return sum(1 for r in raenge if r is not None and r <= stufe) / len(raenge)


def lies_fragen(pfad: Path) -> list[Frage]:
    with open(pfad, "r", encoding="utf-8-sig", newline="") as f:
        inhalt = f.read()
    erste_zeile = inhalt.split("\n", 1)[0]
    trenner = ";" if erste_zeile.count(";") > erste_zeile.count(",") else ","
    zeilen = [z for z in csv.reader(inhalt.splitlines(), delimiter=trenner) if any(s.strip() for s in z)]
    if not zeilen:
        return []
    kopf = [s.strip().lower() for s in zeilen[0]]
    if "frage" in kopf:
        i_frage = kopf.index("frage")
        i_datei = next((i for i, s in enumerate(kopf) if "datei" in s), 1)
        i_art = kopf.index("art") if "art" in kopf else None
        zeilen = zeilen[1:]
    else:
        i_frage, i_datei, i_art = 0, 1, (2 if len(kopf) > 2 else None)
    fragen = []
    for nummer, z in enumerate(zeilen, start=2):
        if len(z) <= max(i_frage, i_datei):
            raise ValueError(f"{pfad}, Zeile {nummer}: erwartet werden Frage und erwartete Datei")
        art = z[i_art].strip() if i_art is not None and len(z) > i_art else ""
        fragen.append(Frage(z[i_frage].strip(), z[i_datei].strip().replace("\\", "/"), art))
    return fragen


def _passt(rel_pfad: str, erwartet: str) -> bool:
    a, b = rel_pfad.lower(), erwartet.lower().lstrip("./")
    return a == b or a.endswith("/" + b) or a.rsplit("/", 1)[-1] == b


def werte_aus(
    speicher: Speicher,
    einbetter: Einbetter | None,
    fragen: list[Frage],
    modi: tuple[str, ...] | None = None,
) -> list[Ergebnis]:
    if modi is None:
        modi = ("volltext", "vektor", "hybrid") if (einbetter and speicher.dimension) else ("volltext",)
    ergebnisse = []
    for modus in modi:
        raenge: list[int | None] = []
        zeiten: list[float] = []
        for frage in fragen:
            t0 = time.perf_counter()
            treffer = suche_dokumente(speicher, einbetter, frage.frage, k=max(STUFEN), modus=modus)
            zeiten.append((time.perf_counter() - t0) * 1000)
            rang = next((i for i, t in enumerate(treffer, start=1)
                         if _passt(t.rel_pfad, frage.erwartete_datei)), None)
            raenge.append(rang)
        ergebnisse.append(Ergebnis(modus, raenge, zeiten))
    return ergebnisse


def fehlende_dateien(speicher: Speicher, fragen: list[Frage]) -> list[str]:
    """Erwartete Dateien, die gar nicht im Index sind (Tippfehler in fragen.csv
    oder Datei nicht eingelesen)."""
    vorhanden = speicher.alle_dateien()
    return sorted({f.erwartete_datei for f in fragen
                   if not any(_passt(p, f.erwartete_datei) for p in vorhanden)})


def _pm(menge: float, sekunden: float) -> str:
    return f"{menge / sekunden * 60:,.0f}".replace(",", ".") if sekunden > 0 and menge else "–"


def bericht_text(speicher: Speicher, fragen: list[Frage], ergebnisse: list[Ergebnis],
                 ziel_top5: float = 0.8, kennzeichnung: str = "") -> str:
    """Bericht als Markdown (auch im Terminal gut lesbar)."""
    s = speicher.statistik()
    z: list[str] = []
    z.append("# Auswertung docnode Phase 0\n")
    z.append(f"Index: {s['dateien']} Dateien, {s['seiten']} Seiten, {s['abschnitte']} Abschnitte, "
             f"Einbetter: {s['einbetter']}. Fragen: {len(fragen)}.\n")
    if kennzeichnung:
        z.append(f"**Datengrundlage: {kennzeichnung}.**\n")

    z.append("## Trefferquote (richtiges Dokument unter den ersten N)\n")
    z.append("| Suche | Top 1 | Top 5 | Top 10 | Antwortzeit Median |")
    z.append("| --- | --- | --- | --- | --- |")
    for e in ergebnisse:
        z.append(f"| {e.modus} | " + " | ".join(f"{e.quote(n):.0%}" for n in STUFEN)
                 + f" | {statistics.median(e.millisekunden):.0f} ms |" if e.millisekunden
                 else f"| {e.modus} | – | – | – | – |")
    bestes = next((e for e in ergebnisse if e.modus == "hybrid"), ergebnisse[-1])
    erreicht = bestes.quote(5) >= ziel_top5
    z.append(f"\nZiel der Phase 0: mindestens {ziel_top5:.0%} in den Top 5 "
             f"({bestes.modus}: {bestes.quote(5):.0%}, "
             f"{'erreicht' if erreicht else 'nicht erreicht'}).\n")

    arten = sorted({f.art for f in fragen if f.art})
    if arten:
        z.append("## Top 5 nach Art der Frage\n")
        z.append("| Art | Fragen | " + " | ".join(e.modus for e in ergebnisse) + " |")
        z.append("| --- | --- | " + " | ".join("---" for _ in ergebnisse) + " |")
        for art in arten:
            auswahl = [i for i, f in enumerate(fragen) if f.art == art]
            z.append(f"| {art} | {len(auswahl)} | "
                     + " | ".join(f"{e.quote(5, auswahl):.0%}" for e in ergebnisse) + " |")
        z.append("")

    z.append("## Durchsatz\n")
    lauf = s["letzter_lauf"]
    z.append("| Schritt | Menge | Dauer | Pro Minute |")
    z.append("| --- | --- | --- | --- |")
    if lauf and lauf.get("ocr_wand_sekunden"):
        # Dateien laufen gleichzeitig, deshalb zählt die vergangene Zeit des letzten Laufs.
        woher = "Claude, Cloud" if lauf.get("ocr_quelle") == "claude" else f"lokal, {lauf.get('ocr_kerne')} Kerne"
        z.append(f"| OCR (nur Seiten ohne Textschicht; {woher}) | {lauf['ocr_seiten']} Seiten im letzten Lauf "
                 f"| {lauf['ocr_wand_sekunden']:.1f} s | {_pm(lauf['ocr_seiten'], lauf['ocr_wand_sekunden'])} Seiten |")
    else:
        z.append(f"| OCR (nur Seiten ohne Textschicht) | {s['ocr_seiten']} Seiten in {s['ocr_dateien']} Dateien "
                 f"| {s['ocr_sekunden']:.1f} s | {_pm(s['ocr_seiten'], s['ocr_sekunden'])} Seiten |")
    z.append(f"| Text lesen (PDF/Office) | {s['seiten']} Seiten | {s['text_sekunden']:.1f} s "
             f"| {_pm(s['seiten'], s['text_sekunden'])} Seiten |")
    if s["einbett_sekunden"] > 0:
        z.append(f"| Einbettung ({s['einbetter']}) | {s['abschnitte']} Abschnitte, {s['seiten']} Seiten "
                 f"| {s['einbett_sekunden']:.1f} s | {_pm(s['seiten'], s['einbett_sekunden'])} Seiten, "
                 f"{_pm(s['abschnitte'], s['einbett_sekunden'])} Abschnitte |")
    else:
        z.append("| Einbettung | nicht gemessen (Index ohne Einbetter) | – | – |")
    if lauf:
        z.append(f"| Gesamter letzter Lauf | {lauf['seiten']} Seiten, {lauf['dateien_neu']} Dateien "
                 f"| {lauf['gesamt_sekunden']:.1f} s | {_pm(lauf['seiten'], lauf['gesamt_sekunden'])} Seiten |")
        z.append(f"\nGemessen auf {lauf['kerne']} Prozessorkernen ({lauf['rechner'] or 'unbekannt'}), "
                 "ohne Grafikkarte.")
    if s.get("cloud_dateien"):
        z.append(f"\n**Cloud:** Die Seiten ohne Textschicht von {s['cloud_dateien']} Dateien wurden zur "
                 "Texterkennung an die Anthropic-API gesendet.")
    if s["fehler"]:
        z.append(f"\n{s['fehler']} Dateien mit Fehler:")
        z.extend(f"- {p}: {f}" for p, f in speicher.fehlerliste())

    fehlend = fehlende_dateien(speicher, fragen)
    if fehlend:
        z.append("\n## Erwartete Dateien, die nicht im Index sind\n")
        z.extend(f"- {p}" for p in fehlend)

    daneben = [(f, r) for f, r in zip(fragen, bestes.raenge) if r is None or r > 5]
    z.append(f"\n## Nicht in den Top 5 ({bestes.modus}): {len(daneben)} von {len(fragen)}\n")
    for f, r in daneben:
        rang = f"Rang {r}" if r else "nicht in Top 10"
        art = f" [{f.art}]" if f.art else ""
        z.append(f"- {f.frage}{art} -> {f.erwartete_datei} ({rang})")
    return "\n".join(z) + "\n"
