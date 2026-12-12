"""Misst Vorschlag, Erkennung personenbezogener Daten und Duplikatsuche gegen
eine Erwartungsdatei (`datei,stufe,personendaten,duplikat_gruppe,duplikat_art`).

Die Pfade der Erwartung sind Indexpfade. Zahlen aus dem synthetischen Korpus
sagen, ob die Mechanik funktioniert, nicht, wie gut sie auf echten Beständen ist.
"""

from __future__ import annotations

import csv
from dataclasses import dataclass
from itertools import combinations
from pathlib import Path

import numpy as np

from . import bericht, klassifizierung, personendaten
from .speicher import Speicher


@dataclass(frozen=True)
class Erwartung:
    datei: str
    stufe: str
    personendaten: frozenset[str]
    duplikat_gruppe: str
    duplikat_art: str


def lies_erwartung(pfad: Path) -> list[Erwartung]:
    with open(pfad, encoding="utf-8", newline="") as f:
        return [Erwartung(
            datei=z["datei"].strip(), stufe=z["stufe"].strip(),
            personendaten=frozenset(a.strip() for a in (z.get("personendaten") or "").split(";") if a.strip()),
            duplikat_gruppe=(z.get("duplikat_gruppe") or "").strip(),
            duplikat_art=(z.get("duplikat_art") or "").strip(),
        ) for z in csv.DictReader(f) if z.get("datei")]


def _anteil(teil: int, ganzes: int) -> str:
    return f"{teil / ganzes * 100:.0f} %" if ganzes else "–"


def _paare(gruppen: dict[str, list[str]]) -> set[tuple[str, str]]:
    return {tuple(sorted(p)) for pfade in gruppen.values() for p in combinations(pfade, 2)}


def werte_aus(speicher: Speicher, erwartung: list[Erwartung]) -> dict:
    """Vergleicht den Bericht mit der Erwartung. Die Analyse muss gelaufen sein."""
    schema = klassifizierung.lies(speicher)
    stand = bericht.erstelle(speicher)
    dokumente = {d.pfad: d for d in stand.dokumente}
    gemeinsam = [e for e in erwartung if e.datei in dokumente]
    lesbar = [e for e in gemeinsam if dokumente[e.datei].fehler is None]

    # --- Stufe aus den Regeln ---
    verwechslung: dict[tuple[str, str], int] = {}
    daneben = []
    for e in lesbar:
        vorschlag = dokumente[e.datei].vorschlag
        verwechslung[(e.stufe, vorschlag)] = verwechslung.get((e.stufe, vorschlag), 0) + 1
        if vorschlag != e.stufe:
            daneben.append((e.datei, e.stufe, vorschlag, "; ".join(dokumente[e.datei].gruende)))
    richtig = sum(n for (soll, ist), n in verwechslung.items() if soll == ist)
    zu_niedrig = sum(n for (soll, ist), n in verwechslung.items() if schema.rang(ist) < schema.rang(soll))
    zu_hoch = len(lesbar) - richtig - zu_niedrig

    # --- Modell: jedes Dokument gegen alle anderen, deren Stufe als bestätigt gilt ---
    soll = {e.datei: e.stufe for e in lesbar}
    vektoren = {p: v for p, v in speicher.befund_vektoren() if p in soll}
    modell = {"mit_vektor": len(vektoren), "stimme": 0, "richtig": 0, "zu_niedrig": 0,
              "verbunden_richtig": 0, "verbunden_zu_niedrig": 0}
    if len(vektoren) > 1:
        pfade = sorted(vektoren)
        matrix = np.vstack([vektoren[p] for p in pfade])
        stufen = [soll[p] for p in pfade]
        befunde = {e.rel_pfad: e.befund for e in speicher.inventar()}
        for i, pfad in enumerate(pfade):
            maske = np.ones(len(pfade), dtype=bool)
            maske[i] = False
            stimme = klassifizierung.stimme_der_nachbarn(
                schema, matrix[i], matrix[maske],
                [s for j, s in enumerate(stufen) if j != i], [p for j, p in enumerate(pfade) if j != i])
            if stimme:
                modell["stimme"] += 1
                modell["richtig"] += stimme[0] == soll[pfad]
                modell["zu_niedrig"] += schema.rang(stimme[0]) < schema.rang(soll[pfad])
            b = befunde[pfad]
            zusammen, _ = klassifizierung.verbinde(schema, b.vorschlag, list(b.gruende), stimme)
            modell["verbunden_richtig"] += zusammen == soll[pfad]
            modell["verbunden_zu_niedrig"] += schema.rang(zusammen) < schema.rang(soll[pfad])

    # --- personenbezogene Daten je Art (auf Dokumentebene) ---
    # Eine Art, die in der ganzen Erwartung nicht vorkommt, wurde dort nicht geführt
    # (ältere Erwartungen kennen „name“ nicht). Sie wird nicht gewertet, sonst gälte
    # jeder richtige Fund als falsch.
    gefuehrt = {a for e in lesbar for a in e.personendaten}
    arten = {}
    for art in personendaten.ARTEN:
        if art not in gefuehrt:
            continue
        erwartet = {e.datei for e in lesbar if art in e.personendaten}
        gefunden = {e.datei for e in lesbar if any(f.art == art for f in dokumente[e.datei].personendaten)}
        if erwartet or gefunden:
            arten[art] = {"erwartet": len(erwartet), "gefunden": len(gefunden),
                          "richtig": len(erwartet & gefunden),
                          "verfehlt": sorted(erwartet - gefunden), "zuviel": sorted(gefunden - erwartet)}
    mit_soll = {e.datei for e in lesbar if e.personendaten}
    mit_ist = {e.datei for e in lesbar
               if any(f.art in gefuehrt for f in dokumente[e.datei].personendaten)}
    nicht_gefuehrt = sorted({f.art for e in lesbar for f in dokumente[e.datei].personendaten} - gefuehrt)

    # --- Duplikate (Paare) ---
    soll_gruppen: dict[str, list[str]] = {}
    art_der_gruppe: dict[str, str] = {}
    for e in lesbar:
        if e.duplikat_gruppe:
            soll_gruppen.setdefault(e.duplikat_gruppe, []).append(e.datei)
            art_der_gruppe[e.duplikat_gruppe] = e.duplikat_art
    ist_gruppen = {str(n): [p for p in g.pfade if p in soll] for n, g in enumerate(stand.duplikate)}
    soll_paare, ist_paare = _paare(soll_gruppen), _paare(ist_gruppen)
    je_art = {}
    for art in ("gleich", "inhaltsgleich", "aehnlich"):
        paare = _paare({k: v for k, v in soll_gruppen.items() if art_der_gruppe[k] == art})
        je_art[art] = {"erwartet": len(paare), "gefunden": len(paare & ist_paare)}

    return {
        "erwartet": len(erwartung), "im_index": len(gemeinsam), "lesbar": len(lesbar),
        "fehlt_im_index": sorted(e.datei for e in erwartung if e.datei not in dokumente),
        "stufe": {"richtig": richtig, "zu_niedrig": zu_niedrig, "zu_hoch": zu_hoch,
                  "verwechslung": verwechslung, "daneben": daneben},
        "modell": modell,
        "arten": arten, "nicht_gefuehrt": nicht_gefuehrt,
        "dokumente_mit_daten": {"erwartet": len(mit_soll), "gefunden": len(mit_ist),
                                "richtig": len(mit_soll & mit_ist)},
        "duplikate": {"erwartet": len(soll_paare), "gefunden": len(ist_paare),
                      "richtig": len(soll_paare & ist_paare), "je_art": je_art,
                      "verfehlt": sorted(soll_paare - ist_paare), "zuviel": sorted(ist_paare - soll_paare)},
        "schema": schema, "einbetter": speicher.einbetter_name,
    }


def bericht_text(speicher: Speicher, erwartung: list[Erwartung], kennzeichnung: str = "") -> str:
    e = werte_aus(speicher, erwartung)
    schema = e["schema"]
    n = e["lesbar"]
    z = [f"# Messung Klassifizierungsbericht{f' ({kennzeichnung})' if kennzeichnung else ''}", ""]
    if kennzeichnung:
        z += [f"Datengrundlage: {kennzeichnung}. Die Zahlen zeigen, dass die Mechanik funktioniert. "
              "Über echte Bestände sagen sie wenig.", ""]
    z += [f"{e['erwartet']} Dokumente in der Erwartung, {e['im_index']} davon im Index, {n} mit lesbarem Text. "
          f"Einbetter: {e['einbetter']}.", ""]
    if e["fehlt_im_index"]:
        z += [f"Nicht im Index: {len(e['fehlt_im_index'])} (z. B. {e['fehlt_im_index'][0]})", ""]

    s = e["stufe"]
    z += ["## Vorschlag der Stufe (nur Regeln, nichts bestätigt)", "",
          "| | Dokumente | Anteil |", "| --- | --- | --- |",
          f"| richtig | {s['richtig']} | {_anteil(s['richtig'], n)} |",
          f"| zu niedrig | {s['zu_niedrig']} | {_anteil(s['zu_niedrig'], n)} |",
          f"| zu hoch | {s['zu_hoch']} | {_anteil(s['zu_hoch'], n)} |", "",
          "Zeilen: erwartete Stufe. Spalten: Vorschlag.", "",
          "| erwartet | " + " | ".join(st.name for st in schema.stufen) + " |",
          "| --- |" + " --- |" * len(schema.stufen)]
    for soll in schema.stufen:
        z.append(f"| {soll.name} | " + " | ".join(
            str(s["verwechslung"].get((soll.kennung, ist.kennung), 0)) for ist in schema.stufen) + " |")
    z.append("")

    m = e["modell"]
    if m["mit_vektor"] > 1:
        v = m["mit_vektor"]
        z += ["## Vergleich mit bestätigten Dokumenten (Modell)", "",
              "Gedankenversuch: Für jedes Dokument gelten alle anderen als von einem Menschen mit der "
              "erwarteten Stufe bestätigt. So gut kann das Modell höchstens werden. In der Praxis ist "
              "anfangs wenig bestätigt.", "",
              "| | Dokumente | Anteil |", "| --- | --- | --- |",
              f"| mit Bedeutungsvektor | {v} | |",
              f"| Modell gibt eine Stimme ab | {m['stimme']} | {_anteil(m['stimme'], v)} |",
              f"| davon richtig | {m['richtig']} | {_anteil(m['richtig'], m['stimme'])} |",
              f"| davon zu niedrig | {m['zu_niedrig']} | {_anteil(m['zu_niedrig'], m['stimme'])} |",
              f"| Regeln und Modell zusammen richtig | {m['verbunden_richtig']} | {_anteil(m['verbunden_richtig'], v)} |",
              f"| Regeln und Modell zusammen zu niedrig | {m['verbunden_zu_niedrig']} | {_anteil(m['verbunden_zu_niedrig'], v)} |",
              ""]

    d = e["dokumente_mit_daten"]
    z += ["## Personenbezogene Daten", "",
          f"Dokumente mit irgendeiner Art: erwartet {d['erwartet']}, gefunden {d['gefunden']}, "
          f"davon richtig {d['richtig']} (gefunden von den erwarteten: {_anteil(d['richtig'], d['erwartet'])}, "
          f"richtig von den gefundenen: {_anteil(d['richtig'], d['gefunden'])}).", "",
          "| Art | erwartet | gefunden | richtig | gefunden von erwarteten | richtig von gefundenen |",
          "| --- | --- | --- | --- | --- | --- |"]
    for art, w in e["arten"].items():
        z.append(f"| {personendaten.bezeichnung(art)} | {w['erwartet']} | {w['gefunden']} | {w['richtig']} | "
                 f"{_anteil(w['richtig'], w['erwartet'])} | {_anteil(w['richtig'], w['gefunden'])} |")
    z.append("")
    if e["nicht_gefuehrt"]:
        z += ["Nicht gewertet, weil die Erwartung diese Arten nicht führt: "
              + ", ".join(personendaten.bezeichnung(a) for a in e["nicht_gefuehrt"]) + ".", ""]

    du = e["duplikate"]
    z += ["## Duplikate (Paare von Dateien)", "",
          f"Erwartet {du['erwartet']} Paare, gefunden {du['gefunden']}, davon richtig {du['richtig']}.", "",
          "| Art | erwartet | gefunden |", "| --- | --- | --- |"]
    namen = {"gleich": "gleiche Datei", "inhaltsgleich": "gleicher Text", "aehnlich": "ähnlicher Text"}
    z += [f"| {namen[a]} | {w['erwartet']} | {w['gefunden']} |" for a, w in du["je_art"].items()]
    z.append("")
    if du["verfehlt"]:
        z += ["Verfehlt:", ""] + [f"- {a} und {b}" for a, b in du["verfehlt"]] + [""]
    if du["zuviel"]:
        z += ["Gefunden, aber nicht erwartet:", ""] + [f"- {a} und {b}" for a, b in du["zuviel"]] + [""]

    if s["daneben"]:
        z += ["## Abweichende Vorschläge", "", "| Datei | erwartet | Vorschlag | Begründung |",
              "| --- | --- | --- | --- |"]
        z += [f"| {datei} | {schema.name(soll)} | {schema.name(ist)} | {grund} |"
              for datei, soll, ist, grund in s["daneben"]]
        z.append("")
    fehlstellen = [(personendaten.bezeichnung(a), w) for a, w in e["arten"].items() if w["verfehlt"] or w["zuviel"]]
    if fehlstellen:
        z += ["## Personenbezogene Daten: verfehlt und zu viel", ""]
        for name, w in fehlstellen:
            if w["verfehlt"]:
                z.append(f"- {name}, verfehlt: " + ", ".join(w["verfehlt"]))
            if w["zuviel"]:
                z.append(f"- {name}, nicht erwartet: " + ", ".join(w["zuviel"]))
        z.append("")
    return "\n".join(z)
