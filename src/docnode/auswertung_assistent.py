"""Messung des Assistenten gegen fragen.csv (`docnode assistent-auswerten`).

fragen.csv nennt je Frage nur das erwartete Dokument, nicht die richtige Antwort.
Gemessen wird deshalb, was sich daran prüfen lässt:

- vorgelegt: Das erwartete Dokument war unter den Fundstellen für das Sprachmodell.
- beantwortet: Das Modell hat eine Antwort gegeben (nicht „steht nicht in den Dokumenten“).
- belegt: Die Antwort nennt mindestens eine gültige Quelle.
- richtig belegt: Unter den genannten Quellen ist das erwartete Dokument.

Ob die Antwort inhaltlich stimmt, sagt das nicht. Dafür stehen die Antworten im Bericht.
"""

from __future__ import annotations

import statistics
from collections.abc import Callable
from dataclasses import dataclass, field

from .auskunft import Auskunft
from .auswertung import Frage, _passt
from .sprachmodell import Sprachmodell, SprachmodellFehler
from .typen import Benutzer


@dataclass
class Antwortmessung:
    frage: Frage
    vorgelegt: bool = False
    beantwortet: bool = False
    belegt: bool = False
    richtig_belegt: bool = False
    sekunden: float = 0.0
    text: str = ""
    quellen: list[str] = field(default_factory=list)  # "Pfad, Seite 3"
    fehler: str | None = None


def werte_aus(auskunft: Auskunft, benutzer: Benutzer, fragen: list[Frage], modell: Sprachmodell, *,
              cloud_stufen: tuple[str, ...] = (),
              fortschritt: Callable[[int, Antwortmessung], None] | None = None) -> list[Antwortmessung]:
    messungen = []
    for nummer, frage in enumerate(fragen, start=1):
        m = Antwortmessung(frage)
        try:
            antwort = auskunft.frage(benutzer, frage.frage, modell, cloud_stufen=cloud_stufen)
        except SprachmodellFehler as fehler:
            m.fehler = str(fehler)
        else:
            m.vorgelegt = any(_passt(f.pfad, frage.erwartete_datei) for f in antwort.vorgelegt)
            m.beantwortet, m.belegt = antwort.gefunden, antwort.belegt
            m.richtig_belegt = any(_passt(q.pfad, frage.erwartete_datei) for q in antwort.quellen)
            m.sekunden, m.text = antwort.sekunden, antwort.text
            m.quellen = [q.pfad + (f", {q.seitenwort} {q.seite}" if q.seitenwort else "")
                         for q in antwort.quellen]
        messungen.append(m)
        if fortschritt:
            fortschritt(nummer, m)
    return messungen


def kennzahlen(messungen: list[Antwortmessung]) -> dict:
    gueltig = [m for m in messungen if m.fehler is None]
    n = len(gueltig)
    anteil = lambda merkmal: sum(getattr(m, merkmal) for m in gueltig) / n if n else 0.0  # noqa: E731
    return {
        "fragen": len(messungen), "fehler": len(messungen) - n,
        "vorgelegt": anteil("vorgelegt"), "beantwortet": anteil("beantwortet"),
        "belegt": anteil("belegt"), "richtig_belegt": anteil("richtig_belegt"),
        "sekunden_median": statistics.median(m.sekunden for m in gueltig) if n else 0.0,
        "sekunden_max": max((m.sekunden for m in gueltig), default=0.0),
    }


def bericht_text(messungen: list[Antwortmessung], modell: Sprachmodell, *, kennzeichnung: str = "",
                 umgebung: str = "") -> str:
    k = kennzahlen(messungen)
    z = ["# Messung des Assistenten\n"]
    woher = "lokal" if modell.ort == "lokal" else "Cloud (Anthropic)"
    z.append(f"Sprachmodell: {modell.name} ({woher}). Fragen: {k['fragen']}"
             + (f", davon {k['fehler']} mit Fehler des Modells" if k["fehler"] else "") + "."
             + (f" {umgebung}" if umgebung else "") + "\n")
    if kennzeichnung:
        z.append(f"**Datengrundlage: {kennzeichnung}.**\n")
    z.append("| Messgröße | Anteil |")
    z.append("| --- | --- |")
    z.append(f"| Erwartetes Dokument unter den vorgelegten Fundstellen | {k['vorgelegt']:.0%} |")
    z.append(f"| Frage beantwortet | {k['beantwortet']:.0%} |")
    z.append(f"| Antwort mit gültiger Quelle | {k['belegt']:.0%} |")
    z.append(f"| Antwort mit dem erwarteten Dokument als Quelle | {k['richtig_belegt']:.0%} |")
    z.append(f"\nZeit je Antwort: Median {k['sekunden_median']:.0f} s, längste {k['sekunden_max']:.0f} s.\n")
    z.append("Die Messung prüft die Quelle, nicht den Inhalt der Antwort. Die Antworten stehen "
             "deshalb unten zum Nachlesen.\n")
    z.append("## Antworten\n")
    for nummer, m in enumerate(messungen, start=1):
        z.append(f"**{nummer}. {m.frage.frage}**" + (f" ({m.frage.art})" if m.frage.art else "") + "\n")
        if m.fehler:
            z.append(f"Fehler: {m.fehler}\n")
            continue
        z.append(" ".join(m.text.split()) + "\n")
        urteil = ("erwartetes Dokument als Quelle" if m.richtig_belegt else
                  "andere Quelle" if m.belegt else
                  "ohne Quelle" if m.beantwortet else "keine Antwort")
        z.append(f"Quellen: {'; '.join(m.quellen) or 'keine'}. Erwartet: {m.frage.erwartete_datei} "
                 f"({urteil}{'' if m.vorgelegt else ', Dokument war nicht unter den Fundstellen'}). "
                 f"{m.sekunden:.0f} s.\n")
    return "\n".join(z)
