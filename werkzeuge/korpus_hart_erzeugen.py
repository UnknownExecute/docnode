#!/usr/bin/env python
"""Erzeugt den härteren Testbestand der Suche (``testdaten_hart/``).

Aufruf:
    python werkzeuge/korpus_hart_erzeugen.py [--ziel testdaten_hart/korpus]
                                             [--fragen testdaten_hart/fragen.csv]
                                             [--nur MODUL] [--nur-pruefen]

Der Bestand liegt absichtlich neben ``testdaten/`` und nicht darin: ``testdaten/korpus``
bleibt die unveränderte Messlatte der Suche, und die Messung des Klassifizierungsberichts
liest ``testdaten/`` als einen Ordner. Die Dateien schreibt ``korpus_erzeugen.py``
(gleiche Arten, gleiche Auszeichnung, deterministisch), die Inhalte stehen im Paket
``inhalte_hart/``, ein Modul je Bereich. ``--nur MODUL`` erzeugt nur die Dokumente
eines Moduls (zum Ausprobieren in einen anderen Ordner).
"""
from __future__ import annotations

import argparse
import csv
import importlib
import pkgutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import korpus_erzeugen as erz  # noqa: E402
import inhalte_hart  # noqa: E402
from inhalte_hart import basis  # noqa: E402

WURZEL = Path(__file__).resolve().parent.parent


def lade(nur: str | None) -> tuple[list[dict], list[tuple[str, str, str, str]]]:
    """Lädt die Bereichsmodule. Liefert Dokumente und Fragen (mit Modulname)."""
    namen = sorted(m.name for m in pkgutil.iter_modules(inhalte_hart.__path__) if m.name != "basis")
    if nur:
        assert nur in namen, f"unbekanntes Modul {nur}, vorhanden: {namen}"
        namen = [nur]
    fragen = []
    for name in namen:
        modul = importlib.import_module(f"inhalte_hart.{name}")
        fragen += [(f, p, a, name) for f, p, a in getattr(modul, "FRAGEN", [])]
    return basis.DOKUMENTE, fragen


def pruefe(doks: list[dict], fragen: list[tuple[str, str, str, str]]) -> list[str]:
    """Formale Prüfung der Inhalte. Liefert Fehlermeldungen."""
    fehler = []
    pfade = [d["pfad"] for d in doks]
    doppelt = sorted({p for p in pfade if pfade.count(p) > 1})
    if doppelt:
        fehler.append(f"doppelte Pfade: {doppelt}")
    klein = [p.lower() for p in pfade]
    if len(set(klein)) != len(klein):
        fehler.append("Pfade unterscheiden sich nur in Groß- und Kleinschreibung")
    for d in doks:
        endung = Path(d["pfad"]).suffix.lower()
        if d["art"] not in erz.SCHREIBER:
            fehler.append(f"{d['pfad']}: unbekannte Art {d['art']}")
        elif endung not in {"pdf": {".pdf"}, "scan": {".pdf"}, "foto": {".jpg", ".jpeg", ".png"},
                            "docx": {".docx"}, "xlsx": {".xlsx"}, "pptx": {".pptx"}, "txt": {".txt"}}[d["art"]]:
            fehler.append(f"{d['pfad']}: Endung passt nicht zur Art {d['art']}")
    gesehen = set()
    vorhanden = set(pfade)
    for frage, pfad, art, modul in fragen:
        if art not in basis.FRAGEARTEN:
            fehler.append(f"{modul}: unbekannte Art {art!r}: {frage}")
        if pfad not in vorhanden:
            fehler.append(f"{modul}: erwartete Datei fehlt: {pfad}")
        if frage.strip().lower() in gesehen:
            fehler.append(f"{modul}: doppelte Frage: {frage}")
        gesehen.add(frage.strip().lower())
        stamm = Path(pfad).stem.lower()
        if len(stamm) > 6 and stamm in frage.lower():
            fehler.append(f"{modul}: Frage verrät den Dateinamen: {frage}")
    return fehler


def zaehlung(doks: list[dict], fragen: list[tuple[str, str, str, str]]) -> str:
    arten: dict[str, int] = {}
    for d in doks:
        arten[d["art"]] = arten.get(d["art"], 0) + 1
    fa: dict[str, int] = {}
    for _, _, art, _ in fragen:
        fa[art] = fa.get(art, 0) + 1
    nn = sum(1 for d in doks if d.get("nn"))
    return (f"{len(doks)} Dokumente ({', '.join(f'{k}={v}' for k, v in sorted(arten.items()))}; "
            f"{nn} mit nichtssagendem Namen), {len(fragen)} Fragen "
            f"({', '.join(f'{k}={v}' for k, v in sorted(fa.items()))})")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--ziel", default=str(WURZEL / "testdaten_hart" / "korpus"))
    ap.add_argument("--fragen", default=str(WURZEL / "testdaten_hart" / "fragen.csv"))
    ap.add_argument("--nur", help="nur dieses Modul aus inhalte_hart/")
    ap.add_argument("--nur-pruefen", action="store_true", help="nichts schreiben, nur die Inhalte prüfen")
    ap.add_argument("--prozesse", type=int, default=4)
    a = ap.parse_args()
    doks, fragen = lade(a.nur)
    fehler = pruefe(doks, fragen)
    print(zaehlung(doks, fragen))
    if fehler:
        sys.exit("Fehler in den Inhalten:\n  " + "\n  ".join(fehler))
    if a.nur_pruefen:
        return
    erz.bestand_erzeugen(doks, Path(a.ziel).resolve(), a.prozesse)
    pfad = Path(a.fragen)
    pfad.parent.mkdir(parents=True, exist_ok=True)
    with open(pfad, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["frage", "erwartete_datei", "art"])
        w.writerows((frage, datei, art) for frage, datei, art, _ in fragen)
    print(f"geschrieben nach {a.ziel} und {a.fragen}")


if __name__ == "__main__":
    main()
