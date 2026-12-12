"""Gemeinsame Bausteine für die Korpusinhalte.

Der fiktive Betrieb: Lindmoser Haustechnik GmbH in Oberweidach (erfundener Ort
im erfundenen Bezirk Traunfeld, Oberösterreich), rund 16 Mitarbeitende.
Alle Firmen, Personen, Nummern und Adressen sind frei erfunden.
"""
from __future__ import annotations

DOKUMENTE: list[dict] = []


def dok(pfad: str, art: str, text: str = "", **opt) -> None:
    """Meldet ein Dokument an. ``nn=True`` markiert einen nichtssagenden Dateinamen."""
    DOKUMENTE.append(dict(pfad=pfad, art=art, text=text, **opt))


def eur(x: float) -> str:
    """Betrag in deutscher Schreibweise: 1.234,50"""
    s = f"{x:,.2f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def menge(x: float) -> str:
    return str(int(x)) if float(x).is_integer() else f"{x:.2f}".rstrip("0").replace(".", ",")


# --- der eigene Betrieb -----------------------------------------------------
FIRMA = "Lindmoser Haustechnik GmbH"
EMPF = [FIRMA, "Gewerbepark 14", "4633 Oberweidach"]
KOPF_LH = [
    ">> Lindmoser Haustechnik GmbH",
    ">> Heizung · Sanitär · Lüftung · Elektro",
    ">> Gewerbepark 14, 4633 Oberweidach",
    ">> Tel. 07243 555 01-0 · office@lindmoser-haustechnik.example",
]
FUSS_LH = ("Lindmoser Haustechnik GmbH · FN 998877 x · LG Traunfeld · UID ATU99887766 · "
           "Sparbank Traunfeld · IBAN AT61 9999 0000 0481 2200")
LH = dict(name=FIRMA, kopf=KOPF_LH, fuss=FUSS_LH)

# --- Lieferanten und andere Absender ----------------------------------------
BRANDNER = dict(
    name="Elektro Brandner KG",
    kopf=[">> Elektro Brandner KG", ">> Elektrogroßhandel und Industriebedarf", ">> Industriezeile 22, 4020 Linz",
          ">> Tel. 0732 555 414 · verkauf@elektro-brandner.example"],
    fuss="Elektro Brandner KG · FN 887766 b · UID ATU88776655 · IBAN AT45 9999 1000 0077 3120 · Eigentumsvorbehalt bis zur vollständigen Bezahlung",
)
ORTNER = dict(
    name="Ortner & Pichl Sanitärgroßhandel GmbH",
    kopf=[">> Ortner & Pichl Sanitärgroßhandel GmbH", ">> Bad · Heizung · Installation", ">> Traunuferstraße 71, 4600 Wels",
          ">> Tel. 07242 555 880 · auftrag@ortner-pichl.example"],
    fuss="Ortner & Pichl Sanitärgroßhandel GmbH · FN 776655 m · UID ATU77665544 · IBAN AT12 9999 2000 0310 4455",
)
THERMOVENT = dict(
    name="Thermovent Heiztechnik GmbH",
    kopf=[">> Thermovent Heiztechnik GmbH", ">> Wärmepumpen und Regelungstechnik", ">> Glanfeldweg 5, 5020 Salzburg",
          ">> Tel. 0662 555 2040 · innendienst@thermovent.example"],
    fuss="Thermovent Heiztechnik GmbH · FN 665544 t · UID ATU66554433 · IBAN AT77 9999 3000 0900 1188",
)
ROHRWERK = dict(
    name="Rohrwerk Steyrtal GmbH",
    kopf=[">> Rohrwerk Steyrtal GmbH", ">> Rohre · Fittings · Armaturen", ">> Werkstraße 3, 4594 Grünburg",
          ">> Tel. 07257 555 60 · office@rohrwerk-steyrtal.example"],
    fuss="Rohrwerk Steyrtal GmbH · FN 554433 r · UID ATU55443322 · IBAN AT30 9999 4000 0120 7766",
)
KRANEWITTER = dict(
    name="Kranewitter Bürobedarf e.U.",
    kopf=[">> Kranewitter Bürobedarf e.U.", ">> Papier · Büro · Schule", ">> Marktplatz 6, 4633 Oberweidach",
          ">> Tel. 07243 555 22"],
    fuss="Kranewitter Bürobedarf e.U. · Inh. Rosa Kranewitter · UID ATU44332211 · IBAN AT08 9999 5000 0045 6100",
)
FEICHTINGER = dict(
    name="Autohaus Feichtinger GmbH",
    kopf=[">> Autohaus Feichtinger GmbH", ">> Verkauf · Service · Karosserie", ">> Bundesstraße 118, 4633 Oberweidach",
          ">> Tel. 07243 555 90"],
    fuss="Autohaus Feichtinger GmbH · FN 443322 f · UID ATU33221100 · IBAN AT91 9999 6000 0200 3344",
)

SCHLUSS_VERTRAG = [
    "Änderungen und Ergänzungen dieses Vertrages bedürfen zu ihrer Gültigkeit der Schriftform. Das gilt auch für ein Abgehen von diesem Formerfordernis. Mündliche Nebenabreden bestehen nicht.",
    "Sollte eine Bestimmung dieses Vertrages ganz oder teilweise unwirksam sein oder werden, so bleibt die Gültigkeit der übrigen Bestimmungen unberührt. An die Stelle der unwirksamen Bestimmung tritt jene wirksame Regelung, die dem wirtschaftlichen Zweck am nächsten kommt.",
    "Es gilt österreichisches Recht. Für alle Streitigkeiten aus diesem Vertrag wird die Zuständigkeit des sachlich zuständigen Gerichtes in Traunfeld vereinbart.",
]


def rechnung(lief: dict, nr: str, datum: str, pos: list[tuple], *, art: str = "Rechnung", empf=None,
             kundennr: str = "", zeilen_kopf: list[str] | None = None, betreff: str = "", vortext: str = "",
             schluss: list[str] | None = None, ust: int = 20, abzug: tuple[str, float] | None = None,
             nummer_wort: str = "Rechnungsnummer") -> str:
    """Baut den Text einer Rechnung (oder Gutschrift, Angebot) aus Positionen.

    ``pos``: Liste aus (Bezeichnung, Menge, Einheit, Einzelpreis netto).
    Die Summen werden berechnet, damit Beträge im Korpus stimmig sind.
    """
    z = list(lief["kopf"]) + [""] + list(empf or EMPF) + [""]
    z.append(f">> {nummer_wort}: {nr}")
    z.append(f">> Datum: {datum}")
    if kundennr:
        z.append(f">> Kundennummer: {kundennr}")
    for extra in zeilen_kopf or []:
        z.append(f">> {extra}")
    z += ["", f"# {art} {nr}" if not betreff else f"# {betreff}", ""]
    if vortext:
        z += [vortext, ""]
    z.append("| Pos. | Bezeichnung | Menge | Einh. | Einzelpreis | Gesamt |")
    netto = 0.0
    for i, (bez, m, einh, preis) in enumerate(pos, 1):
        ges = round(m * preis, 2)
        netto += ges
        z.append(f"| {i} | {bez} | {menge(m)} | {einh} | {eur(preis)} | {eur(ges)} |")
    steuer = round(netto * ust / 100, 2)
    brutto = round(netto + steuer, 2)
    z += ["", f">> Summe netto: {eur(netto)} EUR", f">> zuzüglich {ust} % USt: {eur(steuer)} EUR",
          f">> Gesamtbetrag brutto: {eur(brutto)} EUR"]
    if abzug:
        z += [f">> {abzug[0]}: - {eur(abzug[1])} EUR", f">> Offener Restbetrag: {eur(brutto - abzug[1])} EUR"]
    z.append("")
    z += schluss or []
    return "\n".join(z)


def brief(absender: dict, empf: list[str], ort_datum: str, betreff: str, absaetze: list[str], gruss: str,
          zeichen: list[str] | None = None) -> str:
    """Geschäftsbrief: Kopf rechts, Anschrift, Betreff fett, Absätze, Grußformel."""
    z = list(absender["kopf"]) + [""] + list(empf) + [""]
    for extra in zeichen or []:
        z.append(f">> {extra}")
    z += [f">> {ort_datum}", "", f"!! {betreff}", ""]
    for a in absaetze:
        z += [a, ""]
    z += gruss.split("\n")
    return "\n".join(z)


def absender(name: str, *zeilen: str, fuss: str = "") -> dict:
    return dict(name=name, kopf=[f">> {name}"] + [f">> {x}" for x in zeilen], fuss=fuss)
