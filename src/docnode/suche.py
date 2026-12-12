"""Schritt 6: Hybridsuche. Volltext (BM25) und Vektorsuche, zusammengeführt
mit Reciprocal Rank Fusion (RRF)."""

from __future__ import annotations

import re

from .einbettung import Einbetter
from .speicher import Speicher
from .typen import Treffer

MODI = ("hybrid", "volltext", "vektor")
RRF_K = 60

STOPPWOERTER = frozenset("""
aber als am an auch auf aus bei bin bis bist da damit dann das dass dem den der des
die dies diese diesem diesen dieser dieses doch dort du durch ein eine einem einen
einer eines er es euer für gegen hat hatte haben hier ich ihr ihre im in ist ja kann
kein keine man mein mit muss nach nicht noch nun nur ob oder sein seine sich sie sind
so über um und uns unser unter vom von vor war was wann warum welche welcher welches
wenn wer werden wie wieviel wir wird wo wurde zu zum zur
a an and are as at be by for from how in is it of on or that the this to was what
when where which who why with
""".split())


def fts_anfrage(frage: str) -> str:
    """Baut aus einer Frage eine FTS5-Anfrage: Wörter mit ODER verknüpft.

    FTS5 kennt keine deutsche Stammformbildung. Als einfacher Ersatz suchen Wörter
    ab vier Buchstaben als Wortanfang ("rechnung*" findet auch "Rechnungsnummer").
    """
    woerter = [w.lower() for w in re.findall(r"\w+", frage)]
    inhalt = [w for w in woerter if w not in STOPPWOERTER and len(w) >= 2] or woerter
    teile = []
    for wort in dict.fromkeys(inhalt):  # Reihenfolge behalten, Doppelte entfernen
        wort = wort.replace('"', "")
        if not wort:
            continue
        teile.append(f'"{wort}"*' if len(wort) >= 4 and not wort.isdigit() else f'"{wort}"')
    return " OR ".join(teile)


def suche(
    speicher: Speicher,
    einbetter: Einbetter | None,
    frage: str,
    *,
    k: int = 10,
    modus: str = "hybrid",
    kandidaten: int = 60,
) -> list[Treffer]:
    """Gibt die besten k Abschnitte zurück."""
    if modus not in MODI:
        raise ValueError(f"Unbekannter Modus: {modus}")
    kandidaten = max(kandidaten, k)
    listen: dict[str, list[int]] = {}
    if modus in ("hybrid", "volltext"):
        listen["volltext"] = [i for i, _ in speicher.volltext_suche(fts_anfrage(frage), kandidaten)]
    if modus in ("hybrid", "vektor") and einbetter is not None and speicher.dimension:
        vektor = einbetter.einbetten([frage])[0]
        listen["vektor"] = [i for i, _ in speicher.vektor_suche(vektor, kandidaten)]

    punkte: dict[int, float] = {}
    quellen: dict[int, dict[str, int]] = {}
    for name, ids in listen.items():
        for rang, abschnitt_id in enumerate(ids, start=1):
            punkte[abschnitt_id] = punkte.get(abschnitt_id, 0.0) + 1.0 / (RRF_K + rang)
            quellen.setdefault(abschnitt_id, {})[name] = rang
    beste = sorted(punkte, key=lambda i: (-punkte[i], i))[:k]
    daten = speicher.abschnitte(beste)
    return [
        Treffer(i, daten[i][0], daten[i][1], daten[i][2], punkte[i], quellen[i])
        for i in beste if i in daten
    ]


def suche_dokumente(
    speicher: Speicher,
    einbetter: Einbetter | None,
    frage: str,
    *,
    k: int = 10,
    modus: str = "hybrid",
) -> list[Treffer]:
    """Wie `suche`, aber je Dokument nur die beste Fundstelle."""
    treffer = suche(speicher, einbetter, frage, k=k * 8, modus=modus, kandidaten=max(60, k * 8))
    gesehen: set[str] = set()
    ergebnis: list[Treffer] = []
    for t in treffer:
        if t.rel_pfad in gesehen:
            continue
        gesehen.add(t.rel_pfad)
        ergebnis.append(t)
        if len(ergebnis) == k:
            break
    return ergebnis


def ausschnitt(text: str, frage: str, laenge: int = 240) -> str:
    """Kurzer Textausschnitt um das erste Suchwort herum, für die Anzeige."""
    flach = " ".join(text.split())
    woerter = [w for w in re.findall(r"\w+", frage.lower())
               if w not in STOPPWOERTER and len(w) >= 3]
    stelle = min((p for p in (flach.lower().find(w) for w in woerter) if p >= 0), default=0)
    start = max(0, stelle - laenge // 3)
    stueck = flach[start : start + laenge]
    return ("…" if start else "") + stueck + ("…" if start + laenge < len(flach) else "")
