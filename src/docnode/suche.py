"""Schritt 6: Hybridsuche. Volltext (BM25) und Vektorsuche, zusammengeführt
mit Reciprocal Rank Fusion (RRF)."""

from __future__ import annotations

import re
from collections.abc import Callable

from .einbettung import Einbetter
from .speicher import Speicher
from .typen import Treffer

MODI = ("hybrid", "volltext", "vektor")
RRF_K = 60
# Dokumentsuche: Gewicht je Teilsuche und wie viele Dokumente je Teilsuche in die Fusion gehen.
# "volltext_alle" gilt für Dokumente, in denen ein Abschnitt alle Suchwörter enthält. Das ist ein
# sicherer Treffer und zählt mehr als die Vektorsuche. "volltext" gilt für die übrigen
# Volltexttreffer (nur einzelne Wörter): Sie zählen in der Fusion nicht, bleiben aber als
# Auffüllung hinter den anderen Treffern stehen (gemessen in docs/messung_synthetisch_hart.md).
GEWICHTE = {"volltext_alle": 3.0, "volltext": 0.0, "vektor": 2.0}
FUSIONSTIEFE = 10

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


def fts_anfrage(frage: str, *, alle: bool = False) -> str:
    """Baut aus einer Frage eine FTS5-Anfrage: Wörter mit ODER verknüpft,
    mit `alle=True` mit UND (jedes Wort muss im selben Abschnitt stehen).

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
    return (" AND " if alle else " OR ").join(teile)


def suche(
    speicher: Speicher,
    einbetter: Einbetter | None,
    frage: str,
    *,
    k: int = 10,
    modus: str = "hybrid",
    kandidaten: int = 60,
    erlaubt: Callable[[str], bool] | None = None,
) -> list[Treffer]:
    """Gibt die besten k Abschnitte zurück.

    `erlaubt` bekommt einen Indexpfad und sagt, ob die Datei in die Rangfolge darf
    (Rechteprüfung). Gefiltert wird vor der Rangfusion."""
    if modus not in MODI:
        raise ValueError(f"Unbekannter Modus: {modus}")
    kandidaten = max(kandidaten, k)
    listen: dict[str, list[int]] = {}
    if modus in ("hybrid", "volltext"):
        listen["volltext"] = [i for i, _ in speicher.volltext_suche(fts_anfrage(frage), kandidaten)]
    if modus in ("hybrid", "vektor") and einbetter is not None and speicher.dimension:
        vektor = einbetter.einbetten([frage])[0]
        listen["vektor"] = [i for i, _ in speicher.vektor_suche(vektor, kandidaten)]
    if erlaubt is not None:
        pfade = speicher.abschnitte(sorted({i for ids in listen.values() for i in ids}))
        listen = {name: [i for i in ids if i in pfade and erlaubt(pfade[i][0])]
                  for name, ids in listen.items()}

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
    gewichte: dict[str, float] | None = None,
    tiefe: int = FUSIONSTIEFE,
    erlaubt: Callable[[str], bool] | None = None,
) -> list[Treffer]:
    """Die besten k Dokumente, je Dokument mit seiner besten Fundstelle.

    Anders als `suche` wird hier auf Dokumentebene zusammengeführt: Jede Teilsuche
    liefert zuerst ihre besten `tiefe` Dokumente, erst dann kommt die Rangfusion.
    Die Volltextsuche zählt nur dort, wo ein Abschnitt alle Suchwörter enthält, dann
    aber mehr als die Vektorsuche (`GEWICHTE`): So findet eine Rechnungsnummer ihr
    Dokument, auch wenn die Vektorsuche mit der Nummer nichts anfangen kann. Treffer
    auf einzelne Wörter liefert die ODER-Suche fast immer. Zählen sie mit, verdrängt
    ein Dokument, das in beiden Listen mittelmäßig steht, den klaren ersten Platz der
    Vektorsuche (gemessen in docs/messung_synthetisch_bge-m3.md und
    docs/messung_synthetisch_hart.md).

    `erlaubt` bekommt einen Indexpfad und sagt, ob die Datei in die Rangfolge darf
    (Rechteprüfung). Nicht erlaubte Dateien zählen nicht mit, auch nicht beim Rang.
    """
    if modus not in MODI:
        raise ValueError(f"Unbekannter Modus: {modus}")
    gewichte = GEWICHTE if gewichte is None else gewichte
    tiefe = max(tiefe, k)
    kandidaten = max(60, tiefe * 8)
    ids: dict[str, list[int]] = {}
    vollstaendig: set[int] = set()  # Abschnitte, die alle Suchwörter enthalten
    if modus in ("hybrid", "volltext"):
        mit_allen = [i for i, _ in speicher.volltext_suche(fts_anfrage(frage, alle=True), kandidaten)]
        vollstaendig = set(mit_allen)
        einzelne = [i for i, _ in speicher.volltext_suche(fts_anfrage(frage), kandidaten)]
        ids["volltext"] = mit_allen + [i for i in einzelne if i not in vollstaendig]
    if modus in ("hybrid", "vektor") and einbetter is not None and speicher.dimension:
        vektor = einbetter.einbetten([frage])[0]
        ids["vektor"] = [i for i, _ in speicher.vektor_suche(vektor, kandidaten)]
    daten = speicher.abschnitte(sorted({i for liste in ids.values() for i in liste}))

    punkte: dict[str, float] = {}
    quellen: dict[str, dict[str, int]] = {}
    fundstelle: dict[str, tuple[float, int]] = {}  # je Dokument: (Beitrag, Abschnitt) der besten Stelle
    for name, liste in ids.items():
        rang = 0
        gesehen: set[str] = set()
        for abschnitt_id in liste:
            if abschnitt_id not in daten:
                continue
            pfad = daten[abschnitt_id][0]
            if pfad in gesehen:
                continue
            if erlaubt is not None and not erlaubt(pfad):
                continue
            gesehen.add(pfad)
            rang += 1
            schluessel = "volltext_alle" if name == "volltext" and abschnitt_id in vollstaendig else name
            gewicht = gewichte.get(schluessel, gewichte.get(name, 1.0))
            beitrag = gewicht / (RRF_K + rang)
            punkte[pfad] = punkte.get(pfad, 0.0) + beitrag
            quellen.setdefault(pfad, {})[name] = rang
            if pfad not in fundstelle or beitrag > fundstelle[pfad][0]:
                fundstelle[pfad] = (beitrag, abschnitt_id)
            if rang == tiefe:
                break
    # Bei gleichen Punkten (etwa Volltexttreffer, die nur auffüllen) entscheidet der Volltextrang.
    beste = sorted(punkte, key=lambda p: (-punkte[p], quellen[p].get("volltext", 10**9), p))[:k]
    ergebnis = []
    for pfad in beste:
        abschnitt_id = fundstelle[pfad][1]
        _, seite, text = daten[abschnitt_id]
        ergebnis.append(Treffer(abschnitt_id, pfad, seite, text, punkte[pfad], quellen[pfad]))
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
