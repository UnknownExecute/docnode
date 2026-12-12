"""Erkennung personenbezogener Daten im Text, nur mit Regeln und ohne Netz.

Gesucht wird nach Mustern (IBAN, Sozialversicherungsnummer, Geburtsdatum …) und
nach Stichwörtern für besondere Kategorien nach Art. 9 DSGVO. Das Ergebnis ist ein
Hinweis für den Bericht, kein Beweis: Namen (`namen.py`) und Wohnanschriften
(`anschriften.py`) werden an ihrer Schreibweise erkannt, nicht verstanden, und ein
Stichwort wie „Krankenstand“ sagt nicht, dass wirklich Gesundheitsdaten im
Dokument stehen. Beispiele werden unkenntlich gemacht, damit der Bericht selbst
keine personenbezogenen Daten weiterträgt.
"""

from __future__ import annotations

import re
from datetime import date

from . import anschriften, namen
from .typen import Personenfund, Seite

# Schwere je Art. 'besonders' sind besondere Kategorien (Art. 9 DSGVO).
ARTEN: dict[str, tuple[str, str]] = {
    "gesundheit": ("Hinweis auf Gesundheitsdaten", "besonders"),
    "weltanschauung": ("Hinweis auf Religion oder Gewerkschaft", "besonders"),
    "sozialversicherung": ("Sozialversicherungsnummer", "hoch"),
    "entgelt": ("Lohn oder Gehalt", "hoch"),
    "geburtsdatum": ("Geburtsdatum", "hoch"),
    "ausweis": ("Ausweisnummer", "hoch"),
    "steuer_id": ("Steuer-Identifikationsnummer", "hoch"),
    "zugangsdaten": ("Zugangsdaten (kein Personenbezug, aber schutzbedürftig)", "hoch"),
    "wohnanschrift": ("Wohnanschrift", "normal"),
    "iban": ("Bankverbindung (IBAN)", "normal"),
    "email": ("E-Mail-Adresse", "normal"),
    "telefon": ("Telefonnummer", "normal"),
    "name": ("Name einer Person", "normal"),
}
SCHWEREN = ("besonders", "hoch", "normal")


def bezeichnung(art: str) -> str:
    return ARTEN.get(art, (art, "normal"))[0]


def schwere(art: str) -> str:
    return ARTEN.get(art, (art, "normal"))[1]


_DATUM = (r"(?:\d{1,2}\.\s?\d{1,2}\.\s?(?:19|20)\d{2}"
          r"|\d{1,2}\.\s?(?:Jänner|Januar|Februar|März|April|Mai|Juni|Juli|August|September|"
          r"Oktober|November|Dezember)\s(?:19|20)\d{2})")
_BETRAG = r"\d{1,3}(?:[.\s]\d{3})*(?:,\d{2}|,-)?|\d+(?:,\d{2})?"
_WAEHRUNG = r"(?:EUR|€|Euro|CHF)"

_MUSTER: dict[str, list[re.Pattern]] = {
    "email": [re.compile(r"(?<![\w.+-])([\w.+-]+@[\w-]+(?:\.[\w-]+)+)")],
    "telefon": [
        re.compile(r"(?:Tel(?:efon)?|Mobil(?:telefon)?|Handy|Fax|Durchwahl)\.?(?:nummer|nr\.?)?\s*:?\s*"
                   r"(\+?\(?\d[\d ()/\-]{5,18}\d)", re.IGNORECASE),
        re.compile(r"(?<![\w+])((?:\+|00)4[139][\d ()/\-]{6,16}\d)"),
        # Vorwahl mit 0, dann Zifferngruppen: 0664 555 62 40, 07243 555 01-15
        re.compile(r"(?<![\w/.,:-])(0\d{2,4}[ /-]\d{2,4}(?:[ -]?\d{2,4}){1,3})(?![\w/.,-]\d|\w)"),
    ],
    "iban": [re.compile(r"(?<![A-Za-z0-9])([A-Z]{2}\d{2}(?: ?[A-Z0-9]{4}){2,7}(?: ?[A-Z0-9]{1,3})?)(?![A-Za-z0-9])")],
    "geburtsdatum": [
        re.compile(r"(?:geboren(?:\sam)?|geb\.(?:\sam)?|Geburtsdatum|Geburtstag|Geb\.-?\s?Dat(?:um|\.)?)"
                   r"\s*:?\s*(" + _DATUM + ")", re.IGNORECASE),
        re.compile(r"(?<!\w)\*\s?(\d{1,2}\.\s?\d{1,2}\.\s?(?:19|20)\d{2})"),  # Lebenslauf: *17.06.1998
    ],
    "sozialversicherung": [
        # Deutsche Rentenversicherungsnummer: Bereich, Geburtsdatum, Buchstabe, Seriennummer
        re.compile(r"(?<![\w])(\d{2} ?[0-3]\d[01]\d\d{2} ?[A-Z] ?\d{3})(?![\w])"),
    ],
    "steuer_id": [
        re.compile(r"(?:Steuer-?ID|Steuer-?Identifikationsnummer|Steueridentifikationsnummer|IdNr\.?|"
                   r"Identifikationsnummer|TIN)\s*:?\s*(\d{2} ?\d{3} ?\d{3} ?\d{3})(?!\d)", re.IGNORECASE),
    ],
    "ausweis": [
        re.compile(r"(?:Reisepass|Personalausweis|Führerschein|Ausweis|Pass)[\w-]*(?:nummer|\s?-?Nr\.?)?"
                   r"\s*:?\s*((?=[A-Z0-9]*\d)[A-Z0-9]{7,10})(?![\w])"),
    ],
    "entgelt": [
        re.compile(r"\b((?:Brutto|Netto)(?:arbeits)?(?:lohn|gehalt|bezug|entgelt)|"
                   r"(?:Monats|Jahres|Grund|Stunden)(?:lohn|gehalt|bezug|entgelt)|Gehalt|"
                   r"Monatsbezug|Jahresbezug)\b[^\n.;]{0,60}?(?:" + _WAEHRUNG + r"\s?(?:" + _BETRAG + r")|(?:"
                   + _BETRAG + r")\s?" + _WAEHRUNG + ")", re.IGNORECASE),
        re.compile(r"((?:" + _BETRAG + r")\s?" + _WAEHRUNG + r"\s(?:brutto|netto)\s(?:im Monat|monatlich|"
                   r"pro Monat|im Jahr|jährlich|pro Stunde))", re.IGNORECASE),
    ],
    "zugangsdaten": [
        re.compile(r"(?:Passwort|Kennwort|Password|Passphrase|PIN|PUK|WLAN-Schlüssel)\s*[:=]\s*(\S{4,})",
                   re.IGNORECASE),
        # ohne Doppelpunkt nur, wenn der Wert eine Ziffer enthält: „SIM-PIN 7731“
        re.compile(r"(?<![\w])(?:Passwort|Kennwort|PIN|PUK|Zugangscode)\s+((?=\S*\d)[^\s|]{4,})"),
    ],
}

_STICHWORT: dict[str, re.Pattern] = {
    "gesundheit": re.compile(
        r"(?<!\w)(krank(?!\w)|Krankmeldung\w*|Krankenstand\w*|Krankschreibung\w*|krankgeschrieben|"
        r"Arbeitsunfähigkeit\w*|arbeitsunfähig|Diagnose\w*|Attest\w*|Krankengeschichte|"
        r"Grad der Behinderung|Schwerbehinder\w*|Schwangerschaft|Mutterschutz|Reha(?:bilitation)?\w*|"
        r"Therapie\w*|Krankheitsbedingt\w*|Arztbrief\w*|Befundbericht\w*)", re.IGNORECASE),
    "weltanschauung": re.compile(
        r"(?<!\w)(Religionsbekenntnis|Konfession|Kirchenbeitrag\w*|Kirchensteuer\w*|"
        r"Gewerkschaftsmitglied\w*|Gewerkschaftsbeitrag\w*|Parteimitglied\w*)", re.IGNORECASE),
}

# Sozialversicherungsnummer Österreich: 3 Stellen laufende Nummer, Prüfziffer, Geburtsdatum TTMMJJ
_SVNR_AT = re.compile(r"(?<![\w.,/-])(\d{4})[ ]?(\d{6})(?![\w]|[.,/-]\d)")
_SVNR_WORT = re.compile(r"(SV-?\s?Nr\.?|SVNR|SV-?Nummer|Sozialversicherungsnummer|Versicherungsnummer|"
                        r"Vers\.-?Nr\.?)\s*:?\s*$", re.IGNORECASE)
_SVNR_GEWICHTE = (3, 7, 9, 0, 5, 8, 4, 2, 1, 6)

_GEBURT_SPALTE = re.compile(r"Geburtsdatum|Geburtstag|Geb\.-?\s?Dat|geboren|(?<!\w)geb\.", re.IGNORECASE)
# Tabellen: Die Überschrift einer Spalte sagt, was darunter steht.
_SPALTE = {
    "entgelt": re.compile(r"(?:^|\|)\s*(Brutto\w*|Netto\w*|Gehalt|Monatsgehalt)\s*(?:\||$)",
                          re.IGNORECASE | re.MULTILINE),
    "zugangsdaten": re.compile(r"(?:^|\|)\s*(PIN|PUK|Passwort|Kennwort|Password|Zugangscode)\s*(?:\||$)",
                               re.IGNORECASE | re.MULTILINE),
}
# Deutsche Versicherungsnummer nach dem Stichwort, auch wenn die OCR aus dem Buchstaben eine Ziffer macht
_RVNR_NACH_WORT = re.compile(r"(?:Versicherungsnummer|Rentenversicherungsnummer|RVNR|SV-?Nummer)\s*:?\s*"
                             r"(\d{2} ?\d{6} ?[A-Z0-9] ?\d{3})(?!\w)", re.IGNORECASE)
_ENTGELT_BELEG = re.compile(r"(?<!\w)(Lohnabrechnung|Gehaltsabrechnung|Entgeltabrechnung|Lohnzettel|Lohn-\s?(?:und|/)\s?"
                            r"Gehaltsabrechnung|Bezügemitteilung|Lohnsteuerbescheinigung|Gehaltsliste|Lohnliste|"
                            r"Lohnkonto|Entgelt\sbrutto|Bruttoarbeitslohn|Bruttobezug|Gesamtbrutto|Auszahlungsbetrag)",
                            re.IGNORECASE)
_BETRAG_MIT_CENT = re.compile(r"(?<![\d.,])\d{1,3}(?:\.\d{3})*,\d{2}(?!\d)")
_STEUER_SPALTE = re.compile(r"Steuer-?ID|Steuer-?Identifikationsnummer|Steueridentifikationsnummer|(?<!\w)IdNr",
                            re.IGNORECASE)
_STEUER_ID_FREI = re.compile(r"(?<![\w.,/-])([1-9]\d ?\d{3} ?\d{3} ?\d{3})(?![\w]|[.,/-]\d)")
_DATUM_FREI = re.compile(r"(?<!\d)(\d{1,2})\.\s?(\d{1,2})\.\s?((?:19|20)\d{2})(?!\d)")

_IBAN_LAENGE = {"AT": 20, "DE": 22, "CH": 21, "LI": 21, "IT": 27, "FR": 27, "NL": 18, "BE": 16,
                "LU": 20, "ES": 24, "CZ": 24, "SK": 24, "HU": 28, "SI": 19, "PL": 28, "GB": 22}


def svnr_gueltig(nummer: str) -> bool:
    """Prüfziffer der österreichischen Sozialversicherungsnummer (10 Ziffern)."""
    ziffern = [int(z) for z in nummer if z.isdigit()]
    if len(ziffern) != 10 or ziffern[0] == 0:
        return False
    rest = sum(z * g for z, g in zip(ziffern, _SVNR_GEWICHTE)) % 11
    return rest == ziffern[3]


def _datum_denkbar(sechs: str) -> bool:
    tag, monat = int(sechs[:2]), int(sechs[2:4])
    return 1 <= tag <= 31 and 1 <= monat <= 13  # Monat 13: vergebene Ersatzdaten


def iban_plausibel(roh: str) -> bool:
    """Länge nach Land. Für unbekannte Länder muss die Prüfsumme stimmen."""
    iban = roh.replace(" ", "").upper()
    land = iban[:2]
    if land in _IBAN_LAENGE:
        return len(iban) == _IBAN_LAENGE[land] and iban[4:].isalnum()
    if not 15 <= len(iban) <= 34:
        return False
    umgestellt = iban[4:] + iban[:4]
    zahl = "".join(str(int(z, 36)) for z in umgestellt)
    return int(zahl) % 97 == 1


def unkenntlich(wert: str) -> str:
    """Lässt Anfang und Ende stehen und ersetzt den Rest, damit das Beispiel im
    Bericht erkennbar, aber nicht verwendbar ist."""
    wert = " ".join(wert.split())
    if "@" in wert:
        name, _, domaene = wert.partition("@")
        return name[:1] + "•••@" + domaene
    sichtbar = [i for i, z in enumerate(wert) if z.isalnum()]
    if len(sichtbar) <= 4:
        return "".join("•" if z.isalnum() else z for z in wert)
    offen = set(sichtbar[:2] + sichtbar[-2:])
    return "".join(z if (i in offen or not z.isalnum()) else "•" for i, z in enumerate(wert))


def _schluessel(art: str, wert: str) -> str:
    if art == "name":
        return namen.schluessel(wert)
    if art in ("iban", "sozialversicherung", "telefon", "steuer_id", "ausweis"):
        return re.sub(r"[^0-9A-Za-z+]", "", wert).upper()
    return " ".join(wert.casefold().split())


def _funde_auf_seite(text: str, heute: date) -> list[tuple[str, str]]:
    """(Art, Wert) für alles, was auf dieser Seite gefunden wurde."""
    funde: list[tuple[str, str]] = []
    text = namen.verbinde_zeilen(text)
    for art, muster_liste in _MUSTER.items():
        for muster in muster_liste:
            for fund in muster.finditer(text):
                wert = fund.group(1) if art != "entgelt" else fund.group(0)
                if art == "iban" and not iban_plausibel(wert):
                    continue
                if art == "telefon" and sum(z.isdigit() for z in wert) < 7:
                    continue
                funde.append((art, wert.strip()))
    for fund in _SVNR_AT.finditer(text):
        nummer = fund.group(1) + fund.group(2)
        davor = text[max(0, fund.start() - 40):fund.start()]
        if (svnr_gueltig(nummer) and _datum_denkbar(fund.group(2))) or _SVNR_WORT.search(davor):
            funde.append(("sozialversicherung", fund.group(0)))
    # Listen mit einer Spalte „Geburtsdatum“: Die Daten stehen dort ohne Stichwort davor.
    if _GEBURT_SPALTE.search(text):
        schon = {_schluessel("geburtsdatum", w) for a, w in funde if a == "geburtsdatum"}
        for fund in _DATUM_FREI.finditer(text):
            jahr = int(fund.group(3))
            if 1920 <= jahr <= heute.year - 14 and _schluessel("geburtsdatum", fund.group(0)) not in schon:
                funde.append(("geburtsdatum", fund.group(0)))
    # Lohn- und Gehaltsabrechnungen nennen die Beträge ohne Währung in Spalten.
    if not any(a == "entgelt" for a, _ in funde):
        beleg = _ENTGELT_BELEG.search(text)
        if beleg and _BETRAG_MIT_CENT.search(text):
            funde.append(("entgelt", f"Spalte „{beleg.group(1)}“"))
    # Listen mit einer Spalte „Steuer-ID“: elf Ziffern, die erste keine Null
    if _STEUER_SPALTE.search(text) and not any(a == "steuer_id" for a, _ in funde):
        for fund in _STEUER_ID_FREI.finditer(text):
            funde.append(("steuer_id", fund.group(1)))
    for fund in _RVNR_NACH_WORT.finditer(text):
        funde.append(("sozialversicherung", fund.group(1)))
    for art, muster in _SPALTE.items():
        fund = muster.search(text)
        if fund and "|" in text:
            funde.append((art, f"Spalte „{fund.group(1)}“"))
    for art, muster in _STICHWORT.items():
        for fund in muster.finditer(text):
            funde.append((art, fund.group(1)))
    funde.extend(("wohnanschrift", wert) for wert in anschriften.finde(text))
    funde.extend(("name", wert) for wert in namen.finde(text))
    return funde


def finde(seiten: list[Seite], heute: date | None = None) -> list[Personenfund]:
    """Durchsucht die Seiten eines Dokuments. Je Art ein Fund mit der Zahl der
    verschiedenen Werte, den Seiten und einem unkenntlich gemachten Beispiel."""
    heute = heute or date.today()
    werte: dict[str, dict[str, str]] = {}
    orte: dict[str, set[int]] = {}
    for seite in seiten:
        for art, wert in _funde_auf_seite(seite.text, heute):
            werte.setdefault(art, {}).setdefault(_schluessel(art, wert), wert)
            orte.setdefault(art, set()).add(seite.nummer)
    ergebnis = []
    for art in ARTEN:
        if art not in werte:
            continue
        erster = next(iter(werte[art].values()))
        stichwort = art in _STICHWORT or erster.startswith("Spalte „")
        ergebnis.append(Personenfund(
            art=art,
            anzahl=len(werte[art]),
            seiten=tuple(sorted(orte[art])),
            beispiel=" ".join(erster.split()) if stichwort else unkenntlich(erster),
        ))
    return ergebnis
