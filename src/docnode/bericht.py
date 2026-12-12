"""Der Klassifizierungsbericht: Inventar der Dokumente mit Vorschlag, bestätigter
Stufe, personenbezogenen Daten und Duplikaten, und der Export davon.

Der Bericht hält fest, was zu einem Zeitpunkt im Index stand und wer welche Stufe
bestätigt hat. Er ist als Inventar und Nachweis gedacht (ISO/IEC 27001:2022
A.5.9, A.5.12, A.5.13) und ersetzt weder Richtlinie noch Managementsystem.
"""

from __future__ import annotations

import csv
import html
import io
import time
from datetime import date, datetime

import numpy as np

from . import __version__, duplikate, klassifizierung, personendaten, quellen
from .speicher import Speicher
from .typen import Bericht, Dokumentzeile, Einstufung, Ordnerzeile

LISTEN_MAX = 500  # längere Listen stehen vollständig nur in CSV und XLSX
VERLAUF_MAX = 200
FORMATE = {
    "html": ("text/html; charset=utf-8", "html"),
    "md": ("text/markdown; charset=utf-8", "md"),
    "csv": ("text/csv; charset=utf-8", "csv"),
    "xlsx": ("application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", "xlsx"),
}

EINORDNUNG = (
    "Dieser Bericht ist ein Inventar der indexierten Dokumente mit einem Vorschlag für die "
    "Klassifizierung, dazu je Dokument Vertraulichkeit (bestätigte Stufe), Freigabe und Prüfdatum. "
    "Die Vorschläge stammen aus Regeln (Pfad, Text, erkannte personenbezogene "
    "Daten, Kennzeichnung im Dokument) und aus dem Vergleich mit bereits bestätigten Dokumenten. "
    "Als klassifiziert gilt ein Dokument erst, wenn ein Mensch die Stufe bestätigt hat, direkt "
    "oder über seinen Ordner. Der Bericht unterstützt damit die Maßnahmen A.5.9 (Inventar), "
    "A.5.12 (Klassifizierung) und A.5.13 (Kennzeichnung) der ISO/IEC 27001:2022 als Nachweis. "
    "Er ersetzt keine Richtlinie und kein Managementsystem.",
    "Grenzen: Personenbezogene Daten werden über Muster und Stichwörter erkannt. Namen erkennt "
    "die Software nicht, und ein Fund ist ein Hinweis, kein Beweis. Dokumente ohne lesbaren Text "
    "lassen sich nicht beurteilen. Beispiele sind unkenntlich gemacht.",
)


def _ordner_von(pfad: str) -> list[str]:
    """Alle Ordner über einer Datei, der nächste zuerst."""
    teile = pfad.split("/")[:-1]
    return ["/".join(teile[:n]) for n in range(len(teile), 0, -1)]


def _modell_stimmen(speicher: Speicher, schema, praefix: str,
                    bestaetigt: dict[str, Einstufung]) -> dict[str, tuple[str, str]]:
    """Je Pfad die Stimme aus dem Vergleich mit bestätigten Dokumenten."""
    pfade, stufen, vektoren = [], [], []
    for pfad, vektor in speicher.befund_vektoren(nur=sorted(bestaetigt)):
        if schema.rang(bestaetigt[pfad].stufe) >= 0:
            pfade.append(pfad)
            stufen.append(bestaetigt[pfad].stufe)
            vektoren.append(vektor)
    if not vektoren:
        return {}
    matrix = np.vstack(vektoren)
    stelle = {p: i for i, p in enumerate(pfade)}
    ergebnis = {}
    for pfad, vektor in speicher.befund_vektoren(praefix):
        if pfad in stelle:  # das Dokument selbst zählt nicht als sein Nachbar
            maske = np.ones(len(pfade), dtype=bool)
            maske[stelle[pfad]] = False
            stimme = klassifizierung.stimme_der_nachbarn(
                schema, vektor, matrix[maske],
                [s for i, s in enumerate(stufen) if maske[i]],
                [p for i, p in enumerate(pfade) if maske[i]])
        else:
            stimme = klassifizierung.stimme_der_nachbarn(schema, vektor, matrix, stufen, pfade)
        if stimme:
            ergebnis[pfad] = stimme
    return ergebnis


def erstelle(speicher: Speicher, bereich: str | None = None, *, jetzt: float | None = None,
             kennzeichnung_daten: str = "") -> Bericht:
    """Baut den Bericht aus dem Index. Die Analyse muss vorher gelaufen sein
    (`analyse.analysiere`). `bereich` ist die Kennung eines Quellordners."""
    schema = klassifizierung.lies(speicher)
    praefix = f"{bereich}/" if bereich else ""
    inventar = speicher.inventar(praefix)
    alle = speicher.einstufungen()
    datei_stufen = {e.pfad: e for e in alle if e.ziel == "datei" and schema.rang(e.stufe) >= 0}
    ordner_stufen = {e.pfad: e for e in alle if e.ziel == "ordner" and schema.rang(e.stufe) >= 0}
    lenkungen = speicher.lenkungen()
    datei_lenkung = {l.pfad: l for l in lenkungen if l.ziel == "datei"}
    ordner_lenkung = {l.pfad: l for l in lenkungen if l.ziel == "ordner"}
    heute = date.fromtimestamp(jetzt or time.time()).isoformat()
    stimmen = _modell_stimmen(speicher, schema, praefix, datei_stufen)
    gruppen = duplikate.finde_gruppen(speicher.duplikat_merkmale(praefix))
    gruppe_von = {pfad: nummer for nummer, g in enumerate(gruppen, start=1) for pfad in g.pfade}

    dokumente: list[Dokumentzeile] = []
    for eintrag in inventar:
        befund = eintrag.befund
        vorschlag, gruende = None, ()
        if befund is not None and schema.rang(befund.vorschlag) >= 0:
            vorschlag, liste = klassifizierung.verbinde(
                schema, befund.vorschlag, list(befund.gruende), stimmen.get(eintrag.rel_pfad))
            gruende = tuple(liste)
        eigene = datei_stufen.get(eintrag.rel_pfad)
        geerbt = next((o for o in _ordner_von(eintrag.rel_pfad) if o in ordner_stufen), None)
        hinweise = []
        if eigene is not None:
            stufe, status, wer, wann, von_ordner = eigene.stufe, "bestaetigt", eigene.von, eigene.am, None
            if eigene.sha256 and eintrag.sha256 and eigene.sha256 != eintrag.sha256:
                hinweise.append("Datei seit der Bestätigung geändert")
        elif geerbt is not None:
            e = ordner_stufen[geerbt]
            stufe, status, wer, wann, von_ordner = e.stufe, "geerbt", e.von, e.am, geerbt
        else:
            stufe, status, wer, wann, von_ordner = None, "offen", None, None, None
        if stufe is not None and vorschlag is not None and schema.rang(vorschlag) > schema.rang(stufe):
            hinweise.append(f"Vorschlag „{schema.name(vorschlag)}“ liegt über der bestätigten Stufe")
        kennzeichnung = befund.kennzeichnung if befund and schema.rang(befund.kennzeichnung) >= 0 else None
        if stufe is not None and kennzeichnung is not None and kennzeichnung != stufe:
            hinweise.append(f"Kennzeichnung im Dokument („{schema.name(kennzeichnung)}“) weicht ab")
        # Lenkung: eigene Angabe, sonst die des nächsten Ordners
        lenk_ordner = None
        lenk = datei_lenkung.get(eintrag.rel_pfad)
        if lenk is None:
            lenk_ordner = next((o for o in _ordner_von(eintrag.rel_pfad) if o in ordner_lenkung), None)
            lenk = ordner_lenkung[lenk_ordner] if lenk_ordner else None
        if lenk is not None:
            if lenk.freigegeben_von and lenk.sha256 and eintrag.sha256 and lenk.sha256 != eintrag.sha256:
                hinweise.append("Datei seit der Freigabe geändert")
            if lenk.pruefdatum and lenk.pruefdatum < heute:
                hinweise.append(f"Prüfung fällig seit {datum_text(lenk.pruefdatum)}")
        stufe_aus = eigene or (ordner_stufen[geerbt] if geerbt else None)
        fremd = sorted({angabe.herkunft for angabe in (stufe_aus, lenk)
                        if angabe is not None and angabe.herkunft != "docnode"})
        dokumente.append(Dokumentzeile(
            pfad=eintrag.rel_pfad, groesse=eintrag.groesse, geaendert=eintrag.geaendert,
            seiten=eintrag.seiten, fehler=eintrag.fehler, vorschlag=vorschlag, gruende=gruende,
            stufe=stufe, status=status, bestaetigt_von=wer, bestaetigt_am=wann, geerbt_von=von_ordner,
            abweichung="; ".join(hinweise) or None, kennzeichnung=kennzeichnung,
            personendaten=befund.personendaten if befund else (),
            duplikat=gruppe_von.get(eintrag.rel_pfad),
            freigegeben_von=lenk.freigegeben_von if lenk else None,
            freigegeben_am=lenk.freigegeben_am if lenk else None,
            pruefdatum=lenk.pruefdatum if lenk else None,
            lenkung_von=lenk_ordner, herkunft=", ".join(fremd) or None,
        ))

    sammlung: dict[str, dict] = {}
    for d in dokumente:
        for ordner in _ordner_von(d.pfad):
            s = sammlung.setdefault(ordner, {"n": 0, "je": {}, "pd": 0, "offen": 0, "abw": 0})
            s["n"] += 1
            if d.vorschlag:
                s["je"][d.vorschlag] = s["je"].get(d.vorschlag, 0) + 1
            s["pd"] += bool(d.personendaten)
            s["offen"] += d.status == "offen"
            s["abw"] += d.abweichung is not None
    ordner_zeilen = []
    for ordner in sorted(sammlung):
        s = sammlung[ordner]
        eigene = ordner_stufen.get(ordner)
        geerbt = next((o for o in _ordner_von(ordner + "/x")[1:] if o in ordner_stufen), None)
        quelle = eigene or (ordner_stufen[geerbt] if geerbt else None)
        lenk_ordner = next((o for o in _ordner_von(ordner + "/x") if o in ordner_lenkung), None)
        lenk = ordner_lenkung[lenk_ordner] if lenk_ordner else None
        ordner_zeilen.append(Ordnerzeile(
            pfad=ordner, dokumente=s["n"], je_stufe=s["je"],
            vorschlag=max(s["je"], key=schema.rang) if s["je"] else None,
            stufe=quelle.stufe if quelle else None,
            status="bestaetigt" if eigene else ("geerbt" if geerbt else "offen"),
            bestaetigt_von=quelle.von if quelle else None,
            bestaetigt_am=quelle.am if quelle else None,
            mit_personendaten=s["pd"], offen=s["offen"], abweichungen=s["abw"],
            freigegeben_von=lenk.freigegeben_von if lenk else None,
            freigegeben_am=lenk.freigegeben_am if lenk else None,
            pruefdatum=lenk.pruefdatum if lenk else None,
            lenkung_von=lenk_ordner if lenk_ordner != ordner else None,
        ))

    verlauf = [e for e in speicher.einstufungsverlauf(hoechstens=5000)
               if not praefix or (e.pfad + "/").startswith(praefix)]
    return Bericht(
        erstellt=jetzt or time.time(), version=__version__, index=speicher.pfad, bereich=bereich,
        quellordner=[q for q in quellen.lies(speicher) if not bereich or q.kennung == bereich],
        schema=schema, regelstand=klassifizierung.regelstand(schema),
        einbetter=speicher.einbetter_name, dokumente=dokumente, ordner=ordner_zeilen,
        duplikate=gruppen, verlauf=verlauf, kennzeichnung_daten=kennzeichnung_daten,
        lenkungsverlauf=[l for l in speicher.lenkungsverlauf(hoechstens=5000)
                         if not praefix or (l.pfad + "/").startswith(praefix)],
    )


# --- Kennzahlen ----------------------------------------------------------------
def kennzahlen(bericht: Bericht) -> dict:
    """Die Zahlen des Überblicks, für alle Ausgabeformen gleich."""
    dok = bericht.dokumente
    schema = bericht.schema
    je_stufe = []
    for stufe in schema.stufen:
        je_stufe.append({
            "kennung": stufe.kennung, "name": stufe.name,
            "vorgeschlagen": sum(d.vorschlag == stufe.kennung for d in dok),
            "bestaetigt": sum(d.stufe == stufe.kennung for d in dok),
        })
    je_art = []
    for art, (name, schwere) in personendaten.ARTEN.items():
        n = sum(any(f.art == art for f in d.personendaten) for d in dok)
        if n:
            je_art.append({"art": art, "name": name, "schwere": schwere, "dokumente": n})
    besonders = sum(any(personendaten.schwere(f.art) == "besonders" for f in d.personendaten) for d in dok)
    heute = date.fromtimestamp(bericht.erstellt).isoformat()
    ab_vertraulich = [d for d in dok if d.stufe and schema.rang(d.stufe) > schema.rang(schema.standard)]
    return {
        "dokumente": len(dok),
        "bestaetigt": sum(d.status == "bestaetigt" for d in dok),
        "geerbt": sum(d.status == "geerbt" for d in dok),
        "offen": sum(d.status == "offen" for d in dok),
        "abweichungen": sum(d.abweichung is not None for d in dok),
        "mit_personendaten": sum(bool(d.personendaten) for d in dok),
        "besondere_kategorien": besonders,
        "nicht_lesbar": sum(d.fehler is not None for d in dok),
        "mit_kennzeichnung": sum(d.kennzeichnung is not None for d in dok),
        "schutzbeduerftig_ohne_kennzeichnung": sum(d.kennzeichnung is None for d in ab_vertraulich),
        "freigegeben": sum(d.freigegeben_von is not None for d in dok),
        "bestaetigt_ohne_freigabe": sum(d.stufe is not None and d.freigegeben_von is None for d in dok),
        "mit_pruefdatum": sum(d.pruefdatum is not None for d in dok),
        "pruefung_faellig": sum(d.pruefdatum is not None and d.pruefdatum < heute for d in dok),
        "duplikatgruppen": len(bericht.duplikate),
        "dateien_in_duplikaten": sum(len(g.pfade) for g in bericht.duplikate),
        "ueberzaehlige_bytes": sum(g.ueberzaehlig for g in bericht.duplikate),
        "je_stufe": je_stufe,
        "je_art": je_art,
    }


# --- Bausteine für die Ausgabe -----------------------------------------------------
STATUS = {"bestaetigt": "bestätigt", "geerbt": "über Ordner bestätigt", "offen": "offen"}
DUPLIKATART = {"gleich": "gleiche Datei", "inhaltsgleich": "gleicher Text", "aehnlich": "ähnlicher Text"}


def zeit_text(zeit: float | None) -> str:
    if not zeit:
        return ""
    return datetime.fromtimestamp(zeit).astimezone().strftime("%d.%m.%Y %H:%M")


def datum_text(tag: str | None) -> str:
    """JJJJ-MM-TT als TT.MM.JJJJ."""
    if not tag:
        return ""
    jahr, monat, tag_ = tag.split("-")
    return f"{tag_}.{monat}.{jahr}"


def groesse_text(n: int) -> str:
    if n >= 1 << 20:
        return f"{n / (1 << 20):.1f} MB".replace(".", ",")
    return f"{max(1, round(n / 1024))} KB" if n else "0 KB"


def personendaten_text(d: Dokumentzeile) -> str:
    return ", ".join(f"{personendaten.bezeichnung(f.art)} ({f.anzahl})" for f in d.personendaten)


def _dokument_zellen(bericht: Bericht, d: Dokumentzeile) -> list[str]:
    s = bericht.schema
    return [d.pfad, s.name(d.vorschlag), "; ".join(d.gruende), s.name(d.stufe), STATUS[d.status],
            d.bestaetigt_von or "", zeit_text(d.bestaetigt_am),
            d.freigegeben_von or "", zeit_text(d.freigegeben_am), datum_text(d.pruefdatum),
            d.herkunft or "", d.abweichung or "",
            s.name(d.kennzeichnung), personendaten_text(d),
            str(d.duplikat) if d.duplikat else "", str(d.seiten), groesse_text(d.groesse),
            zeit_text(d.geaendert), d.fehler or ""]


DOKUMENT_KOPF = ["Pfad", "Vorschlag", "Begründung", "Vertraulichkeit (geltende Stufe)", "Status",
                 "Bestätigt von", "Bestätigt am", "Freigegeben von", "Freigegeben am", "Prüfdatum",
                 "Eingelesen aus", "Hinweis", "Kennzeichnung im Dokument", "Personenbezogene Daten",
                 "Duplikatgruppe", "Seiten", "Größe", "Geändert", "Fehler beim Einlesen"]


def _abschnitte(bericht: Bericht) -> list[dict]:
    """Der Bericht als Folge von Abschnitten: Titel, Absätze, Tabelle, Hinweis."""
    k = kennzahlen(bericht)
    s = bericht.schema
    teile: list[dict] = []
    grundlage = [
        ["Erstellt am", zeit_text(bericht.erstellt)],
        ["Software", f"docnode {bericht.version}"],
        ["Index", bericht.index],
        ["Umfang", f"Quellordner „{bericht.bereich}“" if bericht.bereich else "alle Quellordner im Index"],
    ]
    grundlage += [[f"Quellordner {q.kennung}", q.pfad] for q in bericht.quellordner]
    grundlage += [
        ["Stufen (aufsteigend)", ", ".join(st.name for st in s.stufen)],
        ["Standardstufe", s.name(s.standard)],
        ["Stand der Regeln", f"{bericht.regelstand} ({len(s.regeln)} Regeln)"],
    ]
    if bericht.kennzeichnung_daten:
        grundlage.insert(0, ["Datengrundlage", bericht.kennzeichnung_daten])
    teile.append({"titel": "Grundlage", "absaetze": list(EINORDNUNG), "kopf": ["Angabe", "Wert"],
                  "zeilen": grundlage})
    teile.append({"titel": "Überblick", "kopf": ["Kennzahl", "Anzahl"], "zeilen": [
        ["Dokumente im Index", k["dokumente"]],
        ["Stufe von einem Menschen bestätigt", k["bestaetigt"]],
        ["Stufe über den Ordner bestätigt", k["geerbt"]],
        ["Noch offen (nur Vorschlag)", k["offen"]],
        ["Freigegeben", k["freigegeben"]],
        ["Stufe bestätigt, aber nicht freigegeben", k["bestaetigt_ohne_freigabe"]],
        ["Mit Prüfdatum", k["mit_pruefdatum"]],
        ["Prüfung fällig", k["pruefung_faellig"]],
        ["Hinweise zu prüfen (Abweichungen)", k["abweichungen"]],
        ["Dokumente mit erkannten personenbezogenen Daten", k["mit_personendaten"]],
        ["davon mit Hinweis auf besondere Kategorien (Art. 9 DSGVO)", k["besondere_kategorien"]],
        ["Dokumente mit erkannter Kennzeichnung", k["mit_kennzeichnung"]],
        ["Bestätigte Dokumente über der Standardstufe ohne erkannte Kennzeichnung",
         k["schutzbeduerftig_ohne_kennzeichnung"]],
        ["Duplikatgruppen", k["duplikatgruppen"]],
        ["Durch gleiche Dateien mehrfach belegt", groesse_text(k["ueberzaehlige_bytes"])],
        ["Dateien, die sich nicht lesen ließen", k["nicht_lesbar"]],
    ]})
    teile.append({"titel": "Stufen", "kopf": ["Stufe", "Vorgeschlagen", "Bestätigt"],
                  "zeilen": [[z["name"], z["vorgeschlagen"], z["bestaetigt"]] for z in k["je_stufe"]]})
    teile.append({
        "titel": "Ordner",
        "absaetze": ["Der Vorschlag für einen Ordner ist die höchste Stufe, die für ein Dokument "
                     "darin vorgeschlagen wird. Die Verteilung zeigt, wie viele Dokumente das betrifft."],
        "kopf": ["Ordner", "Dokumente", "Vorschlag", "Verteilung der Vorschläge", "Bestätigte Stufe",
                 "Status", "Bestätigt von", "Bestätigt am", "Freigegeben von", "Freigegeben am", "Prüfdatum",
                 "Mit personenbezogenen Daten", "Offen", "Hinweise"],
        "zeilen": [[o.pfad, o.dokumente, s.name(o.vorschlag),
                    ", ".join(f"{s.name(st.kennung)}: {o.je_stufe[st.kennung]}"
                              for st in s.stufen if st.kennung in o.je_stufe),
                    s.name(o.stufe), STATUS[o.status], o.bestaetigt_von or "", zeit_text(o.bestaetigt_am),
                    o.freigegeben_von or "", zeit_text(o.freigegeben_am), datum_text(o.pruefdatum),
                    o.mit_personendaten, o.offen, o.abweichungen] for o in bericht.ordner],
    })
    abweichend = [d for d in bericht.dokumente if d.abweichung]
    teile.append({"titel": "Hinweise zu prüfen", "leer": "Keine Abweichungen.",
                  "kopf": ["Pfad", "Geltende Stufe", "Vorschlag", "Hinweis"],
                  "zeilen": [[d.pfad, s.name(d.stufe), s.name(d.vorschlag), d.abweichung] for d in abweichend]})
    mit_pd = [d for d in bericht.dokumente if d.personendaten]
    teile.append({"titel": "Personenbezogene Daten nach Art", "leer": "Nichts erkannt.",
                  "kopf": ["Art", "Schwere", "Dokumente"],
                  "zeilen": [[z["name"], z["schwere"], z["dokumente"]] for z in k["je_art"]]})
    teile.append({
        "titel": "Dokumente mit personenbezogenen Daten", "leer": "Nichts erkannt.",
        "kopf": ["Pfad", "Art", "Verschiedene Werte", "Seiten", "Beispiel (unkenntlich)"],
        "zeilen": [[d.pfad, personendaten.bezeichnung(f.art), f.anzahl,
                    ", ".join(map(str, f.seiten[:10])) + (" …" if len(f.seiten) > 10 else ""), f.beispiel]
                   for d in mit_pd for f in d.personendaten],
    })
    teile.append({
        "titel": "Duplikate", "leer": "Keine Duplikate gefunden.",
        "absaetze": ["„Gleiche Datei“ heißt Byte für Byte gleich. „Gleicher Text“ heißt gleicher Inhalt "
                     "in einer anderen Datei. „Ähnlicher Text“ ist eine Schätzung, etwa Fassungen "
                     "eines Dokuments oder Scan und Original."],
        "kopf": ["Gruppe", "Art", "Übereinstimmung", "Datei"],
        "zeilen": [[nummer, DUPLIKATART[g.art], f"{g.aehnlichkeit * 100:.0f} %", pfad]
                   for nummer, g in enumerate(bericht.duplikate, start=1) for pfad in g.pfade],
    })
    teile.append({"titel": "Inventar der Dokumente", "kopf": DOKUMENT_KOPF, "leer": "Der Index ist leer.",
                  "zeilen": [_dokument_zellen(bericht, d) for d in bericht.dokumente]})
    teile.append({
        "titel": "Verlauf der Einstufungen", "leer": "Noch keine Einstufung durch einen Menschen.",
        "kopf": ["Zeit", "Wer", "Ziel", "Pfad", "Stufe", "Vorschlag damals", "Eingelesen aus", "Anmerkung"],
        "zeilen": [[zeit_text(e.am), e.von, "Ordner" if e.ziel == "ordner" else "Datei", e.pfad,
                    s.name(e.stufe) if e.stufe else "(zurückgenommen)", s.name(e.vorschlag),
                    "" if e.herkunft == "docnode" else e.herkunft, e.anmerkung]
                   for e in bericht.verlauf],
        "hoechstens": VERLAUF_MAX,
    })
    teile.append({
        "titel": "Verlauf von Freigabe und Prüfdatum", "leer": "Noch keine Freigabe und kein Prüfdatum.",
        "kopf": ["Zeit", "Eingetragen von", "Ziel", "Pfad", "Freigegeben von", "Freigegeben am",
                 "Prüfdatum", "Eingelesen aus", "Anmerkung"],
        "zeilen": [[zeit_text(l.am), l.von, "Ordner" if l.ziel == "ordner" else "Datei", l.pfad,
                    l.freigegeben_von or "(keine Freigabe)", zeit_text(l.freigegeben_am),
                    datum_text(l.pruefdatum), "" if l.herkunft == "docnode" else l.herkunft, l.anmerkung]
                   for l in bericht.lenkungsverlauf],
        "hoechstens": VERLAUF_MAX,
    })
    return teile


def titel(bericht: Bericht) -> str:
    zusatz = f" ({bericht.kennzeichnung_daten})" if bericht.kennzeichnung_daten else ""
    return f"Klassifizierungsbericht{zusatz}"


# --- Ausgabeformen -----------------------------------------------------------------
def als_markdown(bericht: Bericht) -> str:
    def zelle(wert) -> str:
        return str(wert).replace("|", "\\|").replace("\n", " ")

    zeilen = [f"# {titel(bericht)}", ""]
    for teil in _abschnitte(bericht):
        zeilen += [f"## {teil['titel']}", ""]
        for absatz in teil.get("absaetze", []):
            zeilen += [absatz, ""]
        daten = teil["zeilen"]
        if not daten:
            zeilen += [teil.get("leer", "Keine Einträge."), ""]
            continue
        grenze = teil.get("hoechstens", LISTEN_MAX)
        zeilen.append("| " + " | ".join(teil["kopf"]) + " |")
        zeilen.append("|" + " --- |" * len(teil["kopf"]))
        zeilen += ["| " + " | ".join(zelle(w) for w in z) + " |" for z in daten[:grenze]]
        zeilen.append("")
        if len(daten) > grenze:
            zeilen += [f"Gezeigt sind {grenze} von {len(daten)} Zeilen. Vollständig im Export als "
                       "CSV oder XLSX.", ""]
    return "\n".join(zeilen)


_STIL = """
body{font-family:system-ui,-apple-system,"Segoe UI",sans-serif;font-size:13px;line-height:1.45;
color:#1c1c1c;margin:2rem auto;max-width:1200px;padding:0 1rem}
h1{font-size:1.6rem;margin-bottom:.2rem}h2{font-size:1.15rem;margin-top:2rem;border-bottom:1px solid #ccc;
padding-bottom:.2rem}p{max-width:60rem}table{border-collapse:collapse;width:100%;margin:.6rem 0}
th,td{border:1px solid #ccc;padding:.25rem .45rem;text-align:left;vertical-align:top;
overflow-wrap:anywhere}th{background:#f0f0f0}td.zahl{text-align:right;white-space:nowrap}
.hinweis{color:#555;font-style:italic}@media print{body{margin:0;max-width:none;font-size:10px}
h2{break-after:avoid}tr{break-inside:avoid}}
"""


def als_html(bericht: Bericht) -> str:
    e = html.escape
    aus = ["<!doctype html>", '<html lang="de"><head><meta charset="utf-8">',
           f"<title>{e(titel(bericht))}</title>", f"<style>{_STIL}</style></head><body>",
           f"<h1>{e(titel(bericht))}</h1>"]
    for teil in _abschnitte(bericht):
        aus.append(f"<h2>{e(teil['titel'])}</h2>")
        aus += [f"<p>{e(absatz)}</p>" for absatz in teil.get("absaetze", [])]
        daten = teil["zeilen"]
        if not daten:
            aus.append(f'<p class="hinweis">{e(teil.get("leer", "Keine Einträge."))}</p>')
            continue
        grenze = teil.get("hoechstens", LISTEN_MAX)
        aus.append("<table><thead><tr>" + "".join(f"<th>{e(k)}</th>" for k in teil["kopf"])
                   + "</tr></thead><tbody>")
        for zeile in daten[:grenze]:
            aus.append("<tr>" + "".join(
                f'<td class="zahl">{w}</td>' if isinstance(w, int) else f"<td>{e(str(w))}</td>"
                for w in zeile) + "</tr>")
        aus.append("</tbody></table>")
        if len(daten) > grenze:
            aus.append(f'<p class="hinweis">Gezeigt sind {grenze} von {len(daten)} Zeilen. '
                       "Vollständig im Export als CSV oder XLSX.</p>")
    aus.append("</body></html>")
    return "\n".join(aus)


def _sicher(wert):
    """Tabellenprogramme führen Zellen aus, die wie eine Formel beginnen. Ein
    Dateiname darf das nicht auslösen."""
    if isinstance(wert, str) and wert[:1] in ("=", "+", "-", "@", "\t", "\r"):
        return "'" + wert
    return wert


def als_csv(bericht: Bericht) -> str:
    """Das Inventar der Dokumente, mit Strichpunkt getrennt (so öffnet es Excel
    auf einem deutschen Rechner richtig)."""
    puffer = io.StringIO()
    schreiber = csv.writer(puffer, delimiter=";", lineterminator="\r\n")
    schreiber.writerow(DOKUMENT_KOPF)
    for d in bericht.dokumente:
        schreiber.writerow([_sicher(w) for w in _dokument_zellen(bericht, d)])
    return "\ufeff" + puffer.getvalue()


def als_xlsx(bericht: Bericht) -> bytes:
    """Alle Abschnitte als Blätter einer Arbeitsmappe, ohne Kürzung."""
    import openpyxl
    from openpyxl.styles import Font
    from openpyxl.utils import get_column_letter

    mappe = openpyxl.Workbook()
    mappe.remove(mappe.active)
    namen = {"Grundlage": "Grundlage", "Überblick": "Überblick", "Stufen": "Stufen", "Ordner": "Ordner",
             "Hinweise zu prüfen": "Hinweise", "Personenbezogene Daten nach Art": "Daten nach Art",
             "Dokumente mit personenbezogenen Daten": "Personenbezogene Daten",
             "Duplikate": "Duplikate", "Inventar der Dokumente": "Dokumente",
             "Verlauf der Einstufungen": "Verlauf",
             "Verlauf von Freigabe und Prüfdatum": "Verlauf Freigabe"}
    for teil in _abschnitte(bericht):
        blatt = mappe.create_sheet(namen[teil["titel"]])
        blatt.append(teil["kopf"])
        for zelle in blatt[1]:
            zelle.font = Font(bold=True)
        for zeile in teil["zeilen"]:
            blatt.append([_sicher(w) for w in zeile])
        blatt.freeze_panes = "A2"
        for nummer, kopf in enumerate(teil["kopf"], start=1):
            laengen = [len(str(kopf))] + [len(str(z[nummer - 1])) for z in teil["zeilen"][:200]]
            blatt.column_dimensions[get_column_letter(nummer)].width = min(70, max(laengen) + 2)
    puffer = io.BytesIO()
    mappe.save(puffer)
    return puffer.getvalue()


def exportiere(bericht: Bericht, format: str) -> tuple[bytes, str, str]:
    """(Inhalt, Inhaltstyp, Dateiname) für das gewünschte Format."""
    if format not in FORMATE:
        raise ValueError(f"Unbekanntes Format: {format}. Möglich sind: {', '.join(FORMATE)}.")
    if format == "xlsx":
        inhalt = als_xlsx(bericht)
    else:
        inhalt = {"html": als_html, "md": als_markdown, "csv": als_csv}[format](bericht).encode("utf-8")
    stempel = datetime.fromtimestamp(bericht.erstellt).strftime("%Y-%m-%d")
    typ, endung = FORMATE[format]
    return inhalt, typ, f"klassifizierungsbericht_{stempel}.{endung}"
