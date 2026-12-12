"""Duplikate finden: gleiche Dateien, gleicher Text, fast gleicher Text.

Gleiche Dateien erkennt die Prüfsumme aus dem Index. Für gleichen Text wird der
Text vereinheitlicht (Kleinschreibung, nur Wörter) und geprüft. Fast gleiche
Texte (Fassungen eines Vertrags, Scan und Original) findet ein MinHash über
Wortfolgen: Er schätzt, welcher Anteil der Wortfolgen in beiden Texten steht,
ohne jedes Paar von Dokumenten zu vergleichen.
"""

from __future__ import annotations

import hashlib
import re
import zlib

import numpy as np

from .typen import Duplikatgruppe

WORTFOLGE = 4  # so viele Wörter bilden eine Wortfolge
HASHES = 128
BAENDER = 32  # je 4 Hashes: Dokumente mit einem gleichen Band werden verglichen
SCHWELLE = 0.5  # ab diesem geschätzten Anteil gemeinsamer Wortfolgen gelten Texte als ähnlich
MIN_WOERTER = 30  # darunter ist ein Text zu kurz für eine Aussage

_WORT = re.compile(r"[^\W_]+")
_PRIM = (1 << 31) - 1
_zufall = np.random.default_rng(20241212)
_A = _zufall.integers(1, _PRIM, size=HASHES, dtype=np.uint64)
_B = _zufall.integers(0, _PRIM, size=HASHES, dtype=np.uint64)


def woerter(text: str) -> list[str]:
    return [w.casefold() for w in _WORT.findall(text)]


def text_hash(wortliste: list[str]) -> str | None:
    """Prüfsumme des vereinheitlichten Textes. None bei zu wenig Text."""
    if len(wortliste) < MIN_WOERTER:
        return None
    return hashlib.sha256(" ".join(wortliste).encode("utf-8")).hexdigest()


def signatur(wortliste: list[str]) -> bytes | None:
    """MinHash über alle Folgen von `WORTFOLGE` Wörtern. None bei zu wenig Text."""
    if len(wortliste) < MIN_WOERTER:
        return None
    folgen = {zlib.crc32(" ".join(wortliste[i:i + WORTFOLGE]).encode("utf-8")) & 0x7FFFFFFF
              for i in range(len(wortliste) - WORTFOLGE + 1)}
    werte = np.fromiter(folgen, dtype=np.uint64, count=len(folgen))
    kleinste = np.full(HASHES, _PRIM, dtype=np.uint64)
    for start in range(0, len(werte), 4096):  # stückweise, damit der Speicherbedarf klein bleibt
        stueck = werte[start:start + 4096]
        kleinste = np.minimum(kleinste, ((_A[:, None] * stueck[None, :] + _B[:, None]) % _PRIM).min(axis=1))
    return kleinste.astype(np.uint32).tobytes()


def aehnlichkeit(a: bytes, b: bytes) -> float:
    """Geschätzter Anteil gemeinsamer Wortfolgen (0 bis 1)."""
    x = np.frombuffer(a, dtype=np.uint32)
    y = np.frombuffer(b, dtype=np.uint32)
    return float(np.count_nonzero(x == y)) / HASHES


class _Mengen:
    """Vereinigt Dateien zu Gruppen (Union-Find)."""

    def __init__(self):
        self.eltern: dict[str, str] = {}

    def wurzel(self, x: str) -> str:
        self.eltern.setdefault(x, x)
        while self.eltern[x] != x:
            self.eltern[x] = self.eltern[self.eltern[x]]
            x = self.eltern[x]
        return x

    def vereine(self, a: str, b: str) -> None:
        wa, wb = self.wurzel(a), self.wurzel(b)
        if wa != wb:
            self.eltern[max(wa, wb)] = min(wa, wb)


def finde_gruppen(
    eintraege: list[tuple[str, str, int, str | None, bytes | None]],
    schwelle: float = SCHWELLE,
) -> list[Duplikatgruppe]:
    """`eintraege`: je Datei (Pfad, SHA-256, Größe, Text-Prüfsumme, Signatur).

    Liefert Gruppen ab zwei Dateien, die größten Verschwendungen zuerst. Die Art
    einer Gruppe richtet sich nach dem schwächsten Zusammenhang darin."""
    mengen = _Mengen()
    kanten: dict[tuple[str, str], float] = {}
    info = {e[0]: e for e in eintraege}

    def nach(schluessel_nr: int) -> dict:
        gruppen: dict = {}
        for e in eintraege:
            if e[schluessel_nr]:
                gruppen.setdefault(e[schluessel_nr], []).append(e[0])
        return gruppen

    for pfade in list(nach(1).values()) + list(nach(3).values()):
        for anderer in pfade[1:]:
            mengen.vereine(pfade[0], anderer)

    mit_signatur = [e for e in eintraege if e[4]]
    kandidaten: set[tuple[str, str]] = set()
    breite = HASHES // BAENDER
    for band in range(BAENDER):
        faecher: dict[bytes, list[str]] = {}
        for e in mit_signatur:
            faecher.setdefault(e[4][band * breite * 4:(band + 1) * breite * 4], []).append(e[0])
        for pfade in faecher.values():
            if 1 < len(pfade) <= 200:  # sehr volle Fächer sind Vordrucke, keine Duplikate
                for i, a in enumerate(pfade):
                    for b in pfade[i + 1:]:
                        kandidaten.add((a, b) if a < b else (b, a))
    for a, b in kandidaten:
        wert = aehnlichkeit(info[a][4], info[b][4])
        if wert >= schwelle:
            kanten[(a, b)] = wert
            mengen.vereine(a, b)

    gruppen: dict[str, list[str]] = {}
    for e in eintraege:
        if e[0] in mengen.eltern:
            gruppen.setdefault(mengen.wurzel(e[0]), []).append(e[0])
    kanten_je_gruppe: dict[str, list[float]] = {}
    for (a, _), wert in kanten.items():
        kanten_je_gruppe.setdefault(mengen.wurzel(a), []).append(wert)
    ergebnis = []
    for wurzel, pfade in gruppen.items():
        if len(pfade) < 2:
            continue
        pfade = sorted(pfade)
        # Platz, den Byte für Byte gleiche Dateien in der Gruppe mehrfach belegen
        je_pruefsumme: dict[str, list[int]] = {}
        for pfad in pfade:
            je_pruefsumme.setdefault(info[pfad][1], []).append(info[pfad][2])
        ueberzaehlig = sum(sum(groessen[1:]) for groessen in je_pruefsumme.values())
        if len(je_pruefsumme) == 1:
            art, wert = "gleich", 1.0
        elif len({info[p][3] for p in pfade}) == 1 and info[pfade[0]][3]:
            art, wert = "inhaltsgleich", 1.0
        else:
            art = "aehnlich"
            werte = kanten_je_gruppe.get(wurzel, [])
            wert = min(werte) if werte else 1.0
        ergebnis.append(Duplikatgruppe(art, tuple(pfade), round(wert, 2), ueberzaehlig))
    ordnung = {"gleich": 0, "inhaltsgleich": 1, "aehnlich": 2}
    ergebnis.sort(key=lambda g: (ordnung[g.art], -g.ueberzaehlig, g.pfade))
    return ergebnis
