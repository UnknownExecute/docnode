"""Wohnanschriften im Text, nur mit Regeln und ohne Netz.

Eine Anschrift ist hier Straße mit Hausnummer, gefolgt von Postleitzahl und Ort
(Österreich vier, Deutschland fünf Stellen), in einer Zeile, in zwei Zeilen
untereinander oder in benachbarten Tabellenspalten. Ob sie privat ist, entscheidet,
wem sie gehört: Steht unmittelbar davor eine Person, zählt sie als Wohnanschrift.
Steht dort eine Firma, eine Behörde oder eine Baustelle, zählt sie nicht. Lässt
sich das nicht sagen, zählt sie nicht, außer das Blatt ist erkennbar ein
Personenblatt (Geburtsdatum, Familienstand …). Ein Hinweis, kein Beweis.
"""

from __future__ import annotations

import re

from . import namen

_GROSS = "A-ZÄÖÜ"
_ZUSATZ = r"(?:Stiege|Stg\.?|Top|Tür|Türe|T\.|Haus|Block|Whg\.?|Wohnung|OG|EG|DG|Stock)"
_HAUSNUMMER = (r"\d{1,4}\s?[a-zA-Z]?(?:\s?[-/]\s?\d{1,4}[a-zA-Z]?){0,3}"
               rf"(?:[\s,/]+{_ZUSATZ}\s?\d{{1,3}}[a-z]?){{0,3}}")
# Straße: beginnt groß, bis zu fünf Wörter, endet mit der Hausnummer
_STRASSE = re.compile(
    rf"(?<![\w-])((?:[{_GROSS}][\wäöüß.'’-]*|St\.)(?:\s[\wäöüß.'’-]+){{0,4}}?\s{_HAUSNUMMER})\s*$")
_NUR_ZUSATZ = re.compile(rf"\s*{_ZUSATZ}\s?\d{{1,3}}[a-z]?(?:\s?/\s?{_ZUSATZ}\s?\d{{1,3}})?\s*$")
_ORTSWORT = rf"(?:[{_GROSS}][\wäöüß.]+|am|an|der|im|in|bei|ob|a\.|i\.|d\.)"
_PLZ_ORT = re.compile(
    rf"(?<![\w.,/-])(?:[AD]\s?-\s?)?(\d{{4,5}})(?:\.0)?(?:\s+|\s*\|\s*)"
    rf"([{_GROSS}][\wäöüß.]+(?:[\s/-]{_ORTSWORT}){{0,4}})")
# Diese Wörter sehen wie eine Straße mit Nummer aus, sind aber keine
_KEINE_STRASSE = re.compile(
    r"^(?:Seite|Tel|Telefon|Fax|Mobil|Nr|Rechnung|Angebot|Auftrag|Position|Pos|Kunde|Kunden|Kd|Art|Artikel|"
    r"Lieferschein|Bestellung|Projekt|KW|Woche|Stand|Version|Blatt|Zeile|Punkt|Ziffer|Abs|Absatz|Datum|"
    r"Januar|Jänner|Februar|März|April|Mai|Juni|Juli|August|September|Oktober|November|Dezember|Postfach|PLZ)\b",
    re.IGNORECASE)
_KENNWORT = re.compile(r"(?:wohnhaft|Wohnadresse|Wohnanschrift|Privatadresse|Privatanschrift|Wohnsitz|"
                       r"Hauptwohnsitz|Meldeadresse)(?:\sin)?\s*:?\s*([^\n]{8,70})", re.IGNORECASE)
_PERSONENBLATT = re.compile(r"Geburtsdatum|Geburtstag|geboren|(?<!\w)geb\.|Familienstand|Staatsbürgerschaft|"
                            r"Staatsangehörigkeit|Vorname|Sozialversicherungsnummer|SV-?Nr|Lebenslauf|"
                            r"Notfallkontakt|Angehörige", re.IGNORECASE)
_ANSCHRIFT_WORT = re.compile(r"(?:Anschrift|Adresse|Wohnort|Straße|Strasse|wohnt)\W*$", re.IGNORECASE)
_KOPF_FIRMA = re.compile(r"Firma|Lieferant|Unternehmen|Hersteller|Baustelle|Bauvorhaben|"
                         r"Einsatzort|Lieferadresse|Händler|Lieferadresse", re.IGNORECASE)
_KOPF_PERSON = re.compile(r"Vorname|Nachname|Familienname|Geb\.|Geburt|Mitarbeiter|privat", re.IGNORECASE)
_OCR_REST = re.compile(r"\s[=|_~—].*$")  # Linien eines Formulars, die die OCR als Zeichen liest
_KOPF_ANSCHRIFT = re.compile(r"Straße|Strasse|Anschrift|Adresse|PLZ|Ort(?!\w)", re.IGNORECASE)
_FELDNAME = re.compile(r"^\s*(?:Stra(?:ß|ss)e(?:\s?(?:und|/|,)\s?(?:Haus)?(?:nummer|Nr\.?))?|PLZ(?:\s?(?:und|/|,)\s?Ort)?|"
                       r"Postleitzahl(?:\s?(?:und|/|,)\s?Ort)?|Anschrift|Adresse|Wohnort)\s*:?\s+(?=[^\s|])", re.IGNORECASE)
_TEILER = re.compile(r"\s*[,|;·\t]\s*|\s[–-]\s")


def _strasse_am_ende(stueck: str) -> str | None:
    fund = _STRASSE.search(stueck)
    if not fund or _KEINE_STRASSE.match(fund.group(1)) or not re.search(r"[a-zäöüß]{3}", fund.group(1)):
        return None
    return fund.group(1)


def _urteil(zeile: str) -> str | None:
    """'firma', 'person' oder None für eine Zeile oder ein Stück davon."""
    if namen.nennt_firma(zeile):
        return "firma"
    if namen.ist_anrede(zeile) or namen.nennt_person(zeile):
        return "person"
    return None


def _tabellenkopf(zeilen: list[str], i: int) -> str | None:
    """Die nächste Zeile darüber, die wie die Kopfzeile der Tabelle aussieht."""
    for j in range(i - 1, max(-1, i - 60), -1):
        if "|" not in zeilen[j]:
            return None
        if _KOPF_ANSCHRIFT.search(zeilen[j]) and not re.search(r"\d{3}", zeilen[j]):
            return zeilen[j]
    return None


def _anschriften(text: str) -> list[tuple[str, str | None, str]]:
    """(Anschrift, Urteil, Schlüssel) für jede Anschrift im Text."""
    # Formulare: „Straße Fliederweg 12“ / „PLZ und Ort 4633 Oberweidach“
    roh = [z for z in namen.verbinde_zeilen(text).split("\n") if z.strip()]
    zeilen = [_FELDNAME.sub("", z) for z in roh]
    feld = [a != b for a, b in zip(roh, zeilen)]
    ergebnis = []
    for i, zeile in enumerate(zeilen):
        for fund in _PLZ_ORT.finditer(zeile):
            davor = zeile[:fund.start()]
            stuecke = [s for s in _TEILER.split(davor) if s.strip()]
            urteil: str | None = None
            strasse = None
            if stuecke and re.search(r"[,|;·\t–-]\s*$", davor):
                # Straße in derselben Zeile, davor Zusätze wie „Stiege 2/Tür 5“ überspringen
                while stuecke and _NUR_ZUSATZ.fullmatch(stuecke[-1]) and len(stuecke) > 1:
                    stuecke.pop()
                strasse = _strasse_am_ende(stuecke[-1]) if stuecke else None
                if strasse:
                    # Wem gehört sie? Erst der Rest des Stücks mit der Straße, dann die Stücke davor.
                    rest = stuecke[-1][:len(stuecke[-1]) - len(strasse)]
                    vorher = [s for s in stuecke[:-1] + [rest] if re.search(r"\w", s)]
                    kopf = _tabellenkopf(zeilen, i) if "|" in zeile else None
                    if any(namen.nennt_firma(s) for s in vorher) or (kopf and _KOPF_FIRMA.search(kopf)):
                        urteil = "firma"  # auch wenn daneben ein Ansprechpartner steht
                    elif any(_urteil(s) == "person" for s in vorher):
                        urteil = "person"
                    elif kopf and _KOPF_PERSON.search(kopf):
                        urteil = "person"
                    elif "|" in zeile and namen.nennt_firma(zeile):
                        urteil = "firma"
                    if urteil is None and not vorher and feld[i]:
                        urteil = _feld_darueber(zeilen, i)
                    elif urteil is None and not vorher and "|" not in zeile:
                        urteil = _block_darueber(zeilen, i)
                    if urteil is None and (feld[i] or any(_ANSCHRIFT_WORT.search(s) for s in vorher)):
                        urteil = "blatt"
            elif not davor.strip() and i > 0:
                # Straße in der Zeile darüber (Adressblock)
                oben = _OCR_REST.sub("", zeilen[i - 1]).strip()
                strasse = _strasse_am_ende(oben)
                if strasse and strasse.strip() == oben:
                    urteil = _feld_darueber(zeilen, i - 1) if feld[i - 1] else _block_darueber(zeilen, i - 1)
                else:
                    strasse = None
            if strasse:
                schluessel = re.sub(r"\W+", "", (strasse + fund.group(1)).casefold())
                ergebnis.append((f"{strasse}, {fund.group(1)} {fund.group(2)}", urteil, schluessel))
    return ergebnis


def _feld_darueber(zeilen: list[str], i: int) -> str | None:
    """Formular mit Feldnamen: Die nächste Zeile darüber, die eine Person oder eine
    Firma nennt, sagt, wessen Anschrift das ist."""
    for j in range(i - 1, max(-1, i - 4), -1):
        urteil = _urteil(zeilen[j])
        if urteil:
            return urteil
    return "blatt"


def _block_darueber(zeilen: list[str], i: int) -> str | None:
    """Geht vom Beginn einer Anschrift nach oben bis zu den Zeilen, die sagen, wem
    sie gehört (höchstens drei Zeilen Abstand). Stehen dort Person und Firma
    unmittelbar übereinander („Zahnarztpraxis / Dr. Aigner“, „Firma / z. Hd. Herrn …“),
    gehört die Anschrift der Firma. Eine Zeile mit eigener Anschrift (Absenderzeile)
    gehört nicht mehr dazu."""
    gesehen: list[str] = []
    for j in range(i - 1, max(-1, i - 6), -1):
        if _PLZ_ORT.search(zeilen[j]) or len(zeilen[j]) > 90 or len(zeilen[j].split()) > 7 \
                or (zeilen[j].lstrip()[:1].islower() and len(zeilen[j].split()) > 3) \
                or re.search(r"[a-zäöüß]{5}\.$", zeilen[j].rstrip()):
            break  # eigene Anschrift (Absenderzeile) oder Fließtext
        urteil = _urteil(zeilen[j])
        if urteil is None and (gesehen or j < i - 3):
            break
        if urteil:
            gesehen.append(urteil)
    if "firma" in gesehen:
        return "firma"
    return "person" if gesehen else None


def finde(text: str) -> list[str]:
    """Die Wohnanschriften auf einer Seite (Klartext, jede einmal)."""
    funde: dict[str, str] = {}
    for fund in _KENNWORT.finditer(text):
        if not re.search(r"\d", fund.group(1)):
            continue  # Aufzählung in einem Merkblatt („Wohnanschrift, Telefonnummer, …“)
        funde.setdefault(re.sub(r"\W+", "", fund.group(1).casefold())[:24], fund.group(1).strip())
    alle = _anschriften(text)
    geschaeftlich = {s for _, urteil, s in alle if urteil == "firma"}
    personenblatt = bool(_PERSONENBLATT.search(text))
    for anschrift, urteil, schluessel in alle:
        if schluessel in geschaeftlich:
            continue
        if urteil == "person" or (urteil == "blatt" and personenblatt):
            funde.setdefault(schluessel, anschrift)
    return list(funde.values())
