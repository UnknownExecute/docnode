"""Klassifizierungsstufen, Regeln und der Vorschlag je Dokument.

Die Stufen sind frei benennbar und stehen samt Regeln als JSON in den Metadaten
des Index. Dieses Modul schlägt nur vor: Regeln (Pfad, Text, personenbezogene
Daten, Kennzeichnung im Dokument) und ein Vergleich mit schon bestätigten
Dokumenten stimmen für eine Stufe, die höchste gewinnt. Gültig wird eine Stufe
erst, wenn ein Mensch sie bestätigt (`Einstufung`).
"""

from __future__ import annotations

import hashlib
import json
import re

import numpy as np

from . import personendaten
from .typen import Klassifizierungsschema, Personenfund, Regel, Seite, Stufe

META_SCHLUESSEL = "klassifizierung"
ANALYSE_VERSION = 3  # erhöhen, wenn sich die Erkennung ändert: dann wird neu analysiert
REGELARTEN = ("pfad", "text", "personendaten")

# Vergleich mit bestätigten Dokumenten
NACHBARN = 3
MIN_AEHNLICHKEIT = 0.80

_PFADWORT = re.compile(r"[^\W_\d]+")
_ZEILE_MAX = 80  # so kurz muss eine Zeile sein, damit ein Stufenname als Kennzeichnung zählt


class SchemaFehler(ValueError):
    """Das Schema ist nicht brauchbar. Der Text ist für Menschen."""


STANDARD = Klassifizierungsschema(
    stufen=(
        Stufe("oeffentlich", "öffentlich"),
        Stufe("intern", "intern"),
        Stufe("vertraulich", "vertraulich"),
        Stufe("streng_vertraulich", "streng vertraulich"),
    ),
    standard="intern",
    regeln=(
        Regel("pfad", ("personal*", "lohn*", "löhne", "gehalt*", "gehälter", "bewerbung*",
                       "mitarbeiter*", "krank*"), "streng_vertraulich"),
        Regel("text", ("arbeitsvertrag*", "dienstvertrag*", "lehrvertrag*", "gehaltsabrechnung*",
                       "lohnabrechnung*", "lohnzettel*", "gehaltsliste*", "lohnliste*", "lohnkonto*",
                       "krankmeldung*", "arbeitsunfähigkeitsbescheinigung*", "bewerbungsschreiben",
                       "lebenslauf", "abmahnung*", "verwarnung*", "dienstzeugnis*", "arbeitszeugnis*"),
              "streng_vertraulich"),
        Regel("personendaten", ("besonders", "sozialversicherung", "entgelt", "zugangsdaten"),
              "streng_vertraulich"),
        Regel("personendaten", ("hoch", "wohnanschrift"), "vertraulich"),
        Regel("pfad", ("*vertrag", "*verträge", "*vertraege", "buchhaltung", "*rechnung*", "bank",
                       "steuer", "steuern", "finanz*", "kunde", "kunden", "kalkulation*", "angebot*",
                       "versicherung*", "lieferant*", "geschäftsführung", "geschaeftsfuehrung",
                       "behörde*", "behoerde*", "mahn*"), "vertraulich"),
        Regel("text", ("rechnungsnummer", "rechnungsdatum", "rechnungsbetrag", "gesamtbetrag",
                       "auftragsbestätigung", "auftragsnummer", "auftragssumme", "angebotsnummer",
                       "kostenvoranschlag", "zahlungserinnerung", "mahnung", "zahlungsziel",
                       "polizze*", "versicherungsschein*", "bescheid", "vertragspartner*",
                       "kündigungsfrist*"), "vertraulich"),
        Regel("pfad", ("marketing", "presse*", "website", "webseite", "öffentlich", "oeffentlich",
                       "prospekt*", "flyer", "werbung"), "oeffentlich"),
    ),
)


# --- Schema lesen, prüfen, schreiben -------------------------------------------
def als_dict(schema: Klassifizierungsschema) -> dict:
    return {
        "stufen": [{"kennung": s.kennung, "name": s.name} for s in schema.stufen],
        "standard": schema.standard,
        "regeln": [{"art": r.art, "woerter": list(r.woerter), "stufe": r.stufe, "ab": r.ab}
                   for r in schema.regeln],
    }


def _kennung_aus(name: str, vergeben: set[str]) -> str:
    ersatz = {"ä": "ae", "ö": "oe", "ü": "ue", "ß": "ss"}
    roh = "".join(ersatz.get(z, z) for z in name.casefold())
    kennung = re.sub(r"[^a-z0-9]+", "_", roh).strip("_") or "stufe"
    basis, nummer = kennung, 1
    while kennung in vergeben:
        nummer += 1
        kennung = f"{basis}_{nummer}"
    return kennung


def aus_dict(daten: dict) -> Klassifizierungsschema:
    """Baut ein Schema aus der JSON-Form und prüft es. Stufen ohne Kennung (neu
    angelegt) bekommen eine aus dem Namen. Wirft SchemaFehler."""
    if not isinstance(daten, dict) or not isinstance(daten.get("stufen"), list):
        raise SchemaFehler("Es fehlt die Liste der Stufen.")
    stufen: list[Stufe] = []
    vergeben: set[str] = {str(s.get("kennung")) for s in daten["stufen"]
                          if isinstance(s, dict) and s.get("kennung")}
    gesehen: set[str] = set()
    namen: set[str] = set()
    for eintrag in daten["stufen"]:
        if not isinstance(eintrag, dict):
            raise SchemaFehler("Jede Stufe braucht einen Namen.")
        name = " ".join(str(eintrag.get("name") or "").split())
        if not name:
            raise SchemaFehler("Jede Stufe braucht einen Namen.")
        if len(name) > 60:
            raise SchemaFehler(f"Der Name „{name[:20]}…“ ist zu lang (höchstens 60 Zeichen).")
        if name.casefold() in namen:
            raise SchemaFehler(f"Den Namen „{name}“ gibt es zweimal.")
        namen.add(name.casefold())
        kennung = str(eintrag.get("kennung") or "")
        if not kennung:
            kennung = _kennung_aus(name, vergeben)
            vergeben.add(kennung)
        if not re.fullmatch(r"[a-z0-9_]{1,40}", kennung) or kennung in gesehen:
            raise SchemaFehler(f"Ungültige oder doppelte Kennung: {kennung!r}")
        gesehen.add(kennung)
        stufen.append(Stufe(kennung, name))
    if len(stufen) < 2:
        raise SchemaFehler("Es braucht mindestens zwei Stufen.")
    if len(stufen) > 8:
        raise SchemaFehler("Mehr als acht Stufen sind nicht vorgesehen.")
    standard = str(daten.get("standard") or "")
    if standard not in gesehen:
        raise SchemaFehler("Die Standardstufe muss eine der Stufen sein.")
    regeln: list[Regel] = []
    for eintrag in daten.get("regeln") or []:
        if not isinstance(eintrag, dict) or eintrag.get("art") not in REGELARTEN:
            raise SchemaFehler(f"Unbekannte Regelart. Erlaubt sind: {', '.join(REGELARTEN)}.")
        if eintrag.get("stufe") not in gesehen:
            raise SchemaFehler(f"Eine Regel verweist auf die unbekannte Stufe {eintrag.get('stufe')!r}.")
        woerter = eintrag.get("woerter")
        if not isinstance(woerter, list):
            raise SchemaFehler("Jede Regel braucht eine Liste von Wörtern.")
        woerter = tuple(dict.fromkeys(" ".join(str(w).casefold().split()) for w in woerter if str(w).strip()))
        if not woerter:
            raise SchemaFehler("Jede Regel braucht mindestens ein Wort.")
        if eintrag["art"] == "personendaten":
            erlaubt = set(personendaten.ARTEN) | set(personendaten.SCHWEREN)
            fremd = [w for w in woerter if w not in erlaubt]
            if fremd:
                raise SchemaFehler(f"Unbekannte Art personenbezogener Daten: {', '.join(fremd)}.")
        try:
            ab = int(eintrag.get("ab", 1))
        except (TypeError, ValueError):
            raise SchemaFehler("„ab“ muss eine Zahl sein.") from None
        regeln.append(Regel(eintrag["art"], woerter, eintrag["stufe"], max(1, ab)))
    return Klassifizierungsschema(tuple(stufen), standard, tuple(regeln))


def lies(speicher) -> Klassifizierungsschema:
    """Das Schema des Index, oder das mitgelieferte, solange keines gespeichert ist."""
    roh = speicher.meta(META_SCHLUESSEL)
    if not roh:
        return STANDARD
    try:
        return aus_dict(json.loads(roh))
    except (ValueError, SchemaFehler):
        return STANDARD


def schreibe(speicher, schema: Klassifizierungsschema) -> None:
    """Speichert das Schema. Eine Stufe, auf die noch eine gültige Einstufung
    verweist, darf nicht verschwinden."""
    vorhanden = {s.kennung for s in schema.stufen}
    benutzt: dict[str, int] = {}
    for einstufung in speicher.einstufungen():
        if einstufung.stufe not in vorhanden:
            benutzt[einstufung.stufe] = benutzt.get(einstufung.stufe, 0) + 1
    if benutzt:
        alt = lies(speicher)
        teile = [f"„{alt.name(k)}“ ({n} Einstufungen)" for k, n in sorted(benutzt.items())]
        raise SchemaFehler("Diese Stufen sind noch vergeben und können nicht entfernt werden: "
                           + ", ".join(teile) + ". Bitte zuerst die Einstufungen ändern.")
    speicher.setze_meta(META_SCHLUESSEL, json.dumps(als_dict(schema), ensure_ascii=False))


def regelstand(schema: Klassifizierungsschema) -> str:
    """Fingerabdruck von Schema, Regeln und Erkennung. Ändert er sich, wird neu analysiert."""
    roh = json.dumps([ANALYSE_VERSION, als_dict(schema)], ensure_ascii=False, sort_keys=True)
    return hashlib.sha256(roh.encode("utf-8")).hexdigest()[:16]


# --- Vorschlag aus den Regeln ------------------------------------------------------
def _pfadwoerter(rel_pfad: str) -> list[str]:
    return [w.casefold() for w in _PFADWORT.findall(rel_pfad)]


def _wortmuster(woerter: tuple[str, ...]) -> re.Pattern:
    """Ganze Wörter. Ein Stern am Anfang oder Ende lässt dort Buchstaben zu
    („*vertrag“ trifft „Mietvertrag“, „lohn*“ trifft „Lohnzettel“)."""
    teile = sorted((re.escape(w).replace(r"\*", r"\w*") for w in woerter), key=len, reverse=True)
    return re.compile(r"(?<!\w)(?:" + "|".join(teile) + r")(?!\w)", re.IGNORECASE)


def finde_kennzeichnung(schema: Klassifizierungsschema, seiten: list[Seite]) -> tuple[str, int] | None:
    """Steht der Name einer Stufe als eigenes Wort in einer kurzen Zeile (Kopfzeile,
    Stempel, Vermerk), gilt das als Kennzeichnung des Dokuments. Liefert die
    höchste gefundene Stufe und die Seite."""
    nach_laenge = sorted(schema.stufen, key=lambda s: len(s.name), reverse=True)
    muster = re.compile(
        r"(?<![\w-])(" + "|".join(re.escape(s.name) for s in nach_laenge) + r")(?![\w-])", re.IGNORECASE)
    kennung_zu = {s.name.casefold(): s.kennung for s in schema.stufen}
    bester: tuple[str, int] | None = None
    for seite in seiten:
        for zeile in seite.text.split("\n"):
            if len(zeile) > _ZEILE_MAX:
                continue
            for fund in muster.finditer(zeile):
                kennung = kennung_zu.get(fund.group(1).casefold())
                if kennung and (bester is None or schema.rang(kennung) > schema.rang(bester[0])):
                    bester = (kennung, seite.nummer)
    return bester


def schlage_vor(
    schema: Klassifizierungsschema,
    rel_pfad: str,
    seiten: list[Seite],
    funde: list[Personenfund],
    kennzeichnung: tuple[str, int] | None = None,
) -> tuple[str, list[str]]:
    """Vorschlag aus den Regeln: (Kennung der Stufe, Gründe). Jede zutreffende
    Regel stimmt für ihre Stufe, die höchste gewinnt. Greift nichts, gilt die
    Standardstufe."""
    stimmen: list[tuple[str, str]] = []  # (Stufe, Grund)
    pfadwoerter = _pfadwoerter(rel_pfad)
    text = "\n".join(s.text for s in seiten)
    for regel in schema.regeln:
        if regel.art == "pfad":
            muster = _wortmuster(regel.woerter)
            treffer = next((p for p in pfadwoerter if muster.fullmatch(p)), None)
            if treffer:
                stimmen.append((regel.stufe, f"Pfad enthält „{treffer}“"))
        elif regel.art == "text":
            gefunden = _wortmuster(regel.woerter).findall(text)
            if len(gefunden) >= regel.ab:
                stimmen.append((regel.stufe, f"Text enthält „{gefunden[0]}“"))
        elif regel.art == "personendaten":
            passend = [f for f in funde
                       if f.art in regel.woerter or personendaten.schwere(f.art) in regel.woerter]
            if sum(f.anzahl for f in passend) >= regel.ab:
                namen = ", ".join(personendaten.bezeichnung(f.art) for f in passend)
                stimmen.append((regel.stufe, f"Enthält: {namen}"))
    if kennzeichnung is not None:
        stimmen.append((kennzeichnung[0],
                        f"Kennzeichnung im Dokument: „{schema.name(kennzeichnung[0])}“ (Seite {kennzeichnung[1]})"))
    if not stimmen:
        return schema.standard, ["Keine Regel trifft zu (Standardstufe)"]
    hoechste = max(stimmen, key=lambda s: schema.rang(s[0]))[0]
    gruende = [grund for stufe, grund in stimmen if stufe == hoechste]
    return hoechste, list(dict.fromkeys(gruende))


# --- Vorschlag aus bestätigten Dokumenten (Modell) ---------------------------------
def stimme_der_nachbarn(
    schema: Klassifizierungsschema,
    vektor: np.ndarray,
    bestaetigt: np.ndarray,
    stufen: list[str],
    pfade: list[str],
    *,
    nachbarn: int = NACHBARN,
    min_aehnlichkeit: float = MIN_AEHNLICHKEIT,
) -> tuple[str, str] | None:
    """Vergleicht ein Dokument mit den von Menschen bestätigten Dokumenten.

    `bestaetigt` sind deren Vektoren (eine Zeile je Dokument, auf Länge 1 gebracht),
    `stufen` und `pfade` gehören zeilenweise dazu. Liefert (Stufe, Grund), wenn
    unter den ähnlichsten Dokumenten welche über der Schwelle liegen: die Stufe
    der Mehrheit, bei Gleichstand die höhere."""
    if not len(bestaetigt):
        return None
    naehe = bestaetigt @ vektor
    reihenfolge = np.argsort(-naehe)[:nachbarn]
    nah = [(int(i), float(naehe[i])) for i in reihenfolge if naehe[i] >= min_aehnlichkeit]
    if not nah:
        return None
    zaehler: dict[str, int] = {}
    for i, _ in nah:
        zaehler[stufen[i]] = zaehler.get(stufen[i], 0) + 1
    stufe = max(zaehler, key=lambda k: (zaehler[k], schema.rang(k)))
    beispiel = next((i, w) for i, w in nah if stufen[i] == stufe)
    name = pfade[beispiel[0]].rsplit("/", 1)[-1]
    grund = f"Ähnlich wie bestätigtes Dokument „{name}“ ({beispiel[1] * 100:.0f} %)"
    return stufe, grund


def verbinde(schema: Klassifizierungsschema, regel_stufe: str, regel_gruende: list[str],
             nachbar: tuple[str, str] | None) -> tuple[str, list[str]]:
    """Regeln und Modell zusammen: Das Modell ersetzt die Standardstufe, wenn keine
    Regel gegriffen hat, und kann sonst nur anheben, nie absenken. Unter die
    Standardstufe führt nur eine Regel, nie die bloße Ähnlichkeit."""
    if nachbar is None or schema.rang(nachbar[0]) < schema.rang(schema.standard):
        return regel_stufe, regel_gruende
    ohne_regel = regel_gruende == ["Keine Regel trifft zu (Standardstufe)"]
    if ohne_regel or schema.rang(nachbar[0]) > schema.rang(regel_stufe):
        return nachbar[0], [nachbar[1]]
    if nachbar[0] == regel_stufe:
        return regel_stufe, regel_gruende + [nachbar[1]]
    return regel_stufe, regel_gruende
