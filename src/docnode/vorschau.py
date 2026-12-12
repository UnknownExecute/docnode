"""Vorschau: Seitentext aus dem Index zusammensetzen und Fundstellen markieren.

Die Vorschau zeigt den Text, den die Suche kennt, also genau das, worin gefunden
wurde. Bereiche sind immer `[von, bis)` in Zeichen des gelieferten Textes.
"""

from __future__ import annotations

import re
import unicodedata

from .suche import STOPPWOERTER
from .typen import IndexAbschnitt

AUSSCHNITT_ZEICHEN = 280
_WORT = re.compile(r"\w+")

_SEITENWORT = {"pdf": "Seite", "xlsx": "Blatt", "pptx": "Folie",
               "jpg": "Seite", "jpeg": "Seite", "png": "Seite", "tif": "Seite",
               "tiff": "Seite", "bmp": "Seite"}
# Was der Browser selbst anzeigen kann. TIFF kann kein gängiger Browser.
_ORIGINAL = {"pdf": "pdf", "jpg": "bild", "jpeg": "bild", "png": "bild", "bmp": "bild"}


def dateiart(pfad: str) -> str:
    """Endung ohne Punkt, klein. Ohne Endung leer."""
    name = pfad.rsplit("/", 1)[-1]
    return name.rsplit(".", 1)[-1].lower() if "." in name else ""


def seitenwort(art: str) -> str | None:
    """Wie eine „Seite“ bei dieser Dateiart heißt. None: keine Seitenzählung."""
    return _SEITENWORT.get(art)


def original_art(art: str) -> str | None:
    """`pdf` oder `bild`, wenn der Browser das Original anzeigen kann, sonst None."""
    return _ORIGINAL.get(art)


def _grundform(wort: str) -> str:
    """Klein und ohne Akzente, so wie der Volltextindex vergleicht."""
    zerlegt = unicodedata.normalize("NFKD", wort.casefold())
    return "".join(z for z in zerlegt if not unicodedata.combining(z))


def suchwoerter(frage: str) -> list[tuple[str, bool]]:
    """Die Wörter der Frage wie in `suche.fts_anfrage`: ohne Stoppwörter, ab vier
    Buchstaben als Wortanfang. Liefert (Grundform, als_wortanfang)."""
    woerter = [w.lower() for w in _WORT.findall(frage)]
    inhalt = [w for w in woerter if w not in STOPPWOERTER and len(w) >= 2] or woerter
    ergebnis: dict[str, bool] = {}
    for wort in inhalt:
        ergebnis.setdefault(_grundform(wort), len(wort) >= 4 and not wort.isdigit())
    return list(ergebnis.items())


def finde_marken(text: str, frage: str) -> list[list[int]]:
    """Bereiche im Text, an denen Suchwörter stehen."""
    gesucht = suchwoerter(frage)
    if not gesucht:
        return []
    genau = {w for w, anfang in gesucht if not anfang}
    anfaenge = tuple(w for w, anfang in gesucht if anfang)
    marken = []
    for fund in _WORT.finditer(text):
        wort = _grundform(fund.group())
        if wort in genau or (anfaenge and wort.startswith(anfaenge)):
            marken.append([fund.start(), fund.end()])
    return marken


def setze_zusammen(abschnitte: list[IndexAbschnitt]) -> tuple[str, dict[int, tuple[int, int]]]:
    """Fügt die Abschnitte einer Seite wieder zum Seitentext zusammen.

    Aufeinanderfolgende Abschnitte überlappen sich um ganze Zeilen. Die längste
    Überlappung (Ende des bisherigen Textes gleich Anfang des nächsten Abschnitts,
    an Zeilengrenzen) wird nur einmal übernommen. Gibt den Text und je Abschnitt
    seinen Bereich darin zurück.
    """
    text = ""
    bereiche: dict[int, tuple[int, int]] = {}
    vorher = ""
    for abschnitt in abschnitte:
        stueck = abschnitt.text
        if not text:
            bereiche[abschnitt.id] = (0, len(stueck))
            text = stueck
        else:
            k = _ueberlappung(vorher, stueck)
            if k:
                beginn = len(text) - k
                text += stueck[k:]
            else:
                beginn = len(text) + 1
                text += "\n" + stueck
            bereiche[abschnitt.id] = (beginn, beginn + len(stueck))
        vorher = stueck
    return text, bereiche


def _ueberlappung(vorher: str, naechster: str) -> int:
    """Länge des längsten Stücks, das am Ende von `vorher` und am Anfang von
    `naechster` steht und auf beiden Seiten an einer Zeilengrenze endet."""
    grenze = min(len(vorher), len(naechster))
    stelle = naechster.rfind("\n", 0, grenze + 1)
    kandidaten = [grenze] if grenze == len(naechster) else []
    while stelle > 0:
        kandidaten.append(stelle)
        stelle = naechster.rfind("\n", 0, stelle)
    for k in sorted(set(kandidaten), reverse=True):
        if k <= 0 or not vorher.endswith(naechster[:k]):
            continue
        if k == len(vorher) or vorher[-k - 1] == "\n":
            return k
    return 0


def ausschnitt_mit_marken(text: str, frage: str,
                          laenge: int = AUSSCHNITT_ZEICHEN) -> tuple[str, list[list[int]]]:
    """Kurzer Ausschnitt um das erste Suchwort, mit den Marken darin.
    Ohne Suchwort im Text (reiner Bedeutungstreffer) beginnt er am Anfang."""
    flach = " ".join(text.split())
    marken = finde_marken(flach, frage)
    start = 0
    if marken:
        start = max(0, marken[0][0] - laenge // 4)
        if start:  # nicht mitten im Wort beginnen
            leer = flach.find(" ", start, marken[0][0])
            start = leer + 1 if leer >= 0 else marken[0][0]
    ende = min(len(flach), start + laenge)
    if ende < len(flach):
        leer = flach.rfind(" ", start + laenge // 2, ende)
        if leer > 0:
            ende = leer
    vorn = "… " if start else ""
    hinten = " …" if ende < len(flach) else ""
    stueck = vorn + flach[start:ende] + hinten
    versatz = len(vorn) - start
    neue = [[von + versatz, bis + versatz] for von, bis in marken if von >= start and bis <= ende]
    return stueck, neue


def baue_seite(abschnitte: list[IndexAbschnitt], abschnitt_id: int | None,
               frage: str | None) -> dict:
    """Text, Fundstelle und Marken einer Seite für GET /api/vorschau."""
    text, bereiche = setze_zusammen(abschnitte)
    fundstelle = bereiche.get(abschnitt_id) if abschnitt_id is not None else None
    return {
        "text": text,
        "fundstelle": list(fundstelle) if fundstelle else None,
        "marken": finde_marken(text, frage) if frage else [],
    }
