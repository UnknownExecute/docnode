"""Zweiter Bestand ``korpus_bericht``: Messlatte für den Klassifizierungsbericht.

Derselbe erfundene Betrieb wie im ersten Bestand, aber mit dem, was dort fehlt:
Personalunterlagen mit (erfundenen) personenbezogenen Daten, Kundendaten von
Privatpersonen, Zugangsdaten, Öffentliches, Kennzeichnungen der Vertraulichkeit
sowie Duplikate in drei Abstufungen und Gegenproben dazu.

Jedes Dokument trägt hier neben dem Inhalt die Erwartung für
``testdaten/einstufung.csv``: ``stufe``, ``pd`` (Arten personenbezogener Daten,
mit ``;`` getrennt), ``gruppe`` und ``dart`` (Duplikatgruppe und deren Art)
sowie ``anm``. Die Erwartung ist von Hand nach dem Inhalt eingetragen und hängt
nicht davon ab, was eine Erkennung findet.

Alle Personen, Nummern, Konten und Adressen sind frei erfunden. Bankleitzahl
99999 (AT) bzw. 99999999 (DE) gibt es nicht; die Prüfziffern der neuen IBAN
sind trotzdem richtig gerechnet, damit sie wie echte aussehen. Bei den
österreichischen Sozialversicherungsnummern ist etwa die Hälfte mit gültiger
Prüfziffer gebildet (siehe ``LEUTE``).
"""
from __future__ import annotations

from .basis import DOKUMENTE, FUSS_LH, KOPF_LH, LH, ORTNER, SCHLUSS_VERTRAG, eur, rechnung
from .vertraege import paragrafen, unterschriften

DOKUMENTE_BERICHT: list[dict] = []

# Duplikatgruppen, an denen Dateien des ersten Bestands beteiligt sind:
# Pfad (mit ``korpus/``) -> (Gruppe, Art). Wird von ``kopie`` und unten gefüllt.
GRUPPEN_ALT: dict[str, tuple[str, str]] = {}


def dokb(pfad: str, art: str, text: str = "", *, stufe: str, pd: str = "", gruppe: str = "", dart: str = "",
         anm: str = "", **opt) -> None:
    """Meldet ein Dokument des zweiten Bestands samt Erwartung an."""
    DOKUMENTE_BERICHT.append(dict(pfad=pfad, art=art, text=text, stufe=stufe, pd=pd, gruppe=gruppe, dart=dart,
                                  anm=anm, **opt))


def kopie(pfad: str, von: str, gruppe: str, anm: str = "") -> None:
    """Bytegleiche Kopie. ``von`` beginnt mit ``korpus/`` oder ``korpus_bericht/``.

    Stufe und Personendaten übernimmt der Erzeuger vom Original."""
    DOKUMENTE_BERICHT.append(dict(pfad=pfad, art="kopie", text="", kopie_von=von, gruppe=gruppe, dart="gleich",
                                  anm=anm or "bytegleiche Kopie"))
    if von.startswith("korpus/"):
        GRUPPEN_ALT[von] = (gruppe, "gleich")


def alt(pfad: str) -> dict:
    """Ein Dokument des ersten Bestands (für Scans davon)."""
    return next(d for d in DOKUMENTE if d["pfad"] == pfad)


# --- Nummern ------------------------------------------------------------------
def svnr(lfd: int, ttmmjj: str, gueltig: bool) -> str:
    """Österreichische SV-Nummer: laufende Nummer, Prüfziffer, Geburtsdatum.

    Prüfziffer = (3·z1 + 7·z2 + 9·z3 + 5·z5 + 8·z6 + 4·z7 + 2·z8 + 1·z9 + 6·z10) mod 11.
    Ergibt sich 10, wird die nächste laufende Nummer genommen. Bei
    ``gueltig=False`` wird absichtlich eine falsche Prüfziffer eingesetzt.
    """
    while True:
        z = [int(c) for c in f"{lfd:03d}"] + [int(c) for c in ttmmjj]
        p = sum(a * b for a, b in zip(z, (3, 7, 9, 5, 8, 4, 2, 1, 6))) % 11
        if p != 10:
            break
        lfd += 1
    if not gueltig:
        p = (p + 3) % 10
    return f"{lfd:03d}{p}{ttmmjj}"


def sv_luecke(nr: str) -> str:
    return nr[:4] + " " + nr[4:]


def _iban(land: str, bban: str) -> str:
    zahl = "".join(str(int(c, 36)) for c in bban + land + "00")
    roh = f"{land}{98 - int(zahl) % 97:02d}{bban}"
    return " ".join(roh[i:i + 4] for i in range(0, len(roh), 4))


def iban_at(konto: str) -> str:
    return _iban("AT", "99999" + konto)


def iban_de(konto: str) -> str:
    return _iban("DE", "99999999" + konto)


# --- Belegschaft (erfunden; Geburtsdaten passen zu den Verträgen im ersten Bestand)
def _p(nr, name, geb, lfd, gueltig, eintritt, std, brutto, konto, taetigkeit):
    ttmmjj = geb[0:2] + geb[3:5] + geb[8:10]
    return dict(nr=nr, name=name, geb=geb, sv=svnr(lfd, ttmmjj, gueltig), eintritt=eintritt, std=std, brutto=brutto,
                iban=iban_at(konto), taetigkeit=taetigkeit)


LEUTE = {p["name"].split()[0]: p for p in [
    _p(101, "Lindmoser Gerhard", "18.04.1971", 268, False, "01.07.2011", 38.5, 6200.00, "00041118204", "Geschäftsführer"),
    _p(102, "Achleitner Sabine", "27.09.1978", 513, True, "01.03.2009", 38.5, 3450.00, "00720331956", "Büroleitung"),
    _p(103, "Schöllhuber Petra", "05.06.1983", 370, False, "15.08.2012", 38.5, 4650.00, "00102884417", "Technische Leitung"),
    _p(104, "Ebner Markus", "30.01.1986", 642, True, "01.02.2015", 38.5, 4280.00, "00560017732", "Projektleitung"),
    _p(105, "Haidinger Thomas", "12.12.1980", 154, False, "01.04.2008", 38.5, 3780.00, "00318845001", "Obermonteur"),
    _p(106, "Wimmer Stefan", "08.03.1990", 705, False, "03.05.2016", 38.5, 3460.00, "00871120346", "Elektroinstallateur"),
    _p(107, "Grünbacher Erwin", "11.03.1968", 331, True, "02.12.2004", 38.5, 3610.00, "00240096615", "Monteur"),
    _p(108, "Hodžić Admir", "09.02.1991", 441, True, "01.06.2019", 38.5, 3520.00, "00635508129", "Servicetechniker Kälte"),
    _p(109, "Reisinger Lukas", "14.07.1996", 123, True, "01.04.2022", 38.5, 3390.00, "00417726093", "Servicetechniker"),
    _p(110, "Kaltenböck Simon", "02.03.1994", 482, True, "01.09.2020", 38.5, 3180.00, "00950043278", "Monteur, Lager"),
    _p(111, "Feichtlbauer Nadine", "02.11.1989", 296, False, "01.09.2023", 20.0, 1598.00, "00082217460", "Bürokauffrau"),
    _p(112, "Pühringer Jonas", "23.05.2007", 817, False, "01.09.2023", 38.5, 1085.00, "00704419283", "Lehrling 2. Lehrjahr"),
]}


def abzuege(brutto: float) -> tuple[float, float, float]:
    """Grobe Lohnabzüge (Sozialversicherung, Lohnsteuer, Netto). Nur damit die
    Zahlen stimmig aussehen, keine echte Lohnverrechnung."""
    sv = round(brutto * (0.1512 if brutto < 1900 else 0.1807), 2)
    basis = brutto - sv
    stufen = [(1079.00, 0.0), (1745.83, 0.20), (2887.50, 0.30), (5562.50, 0.40), (8295.83, 0.48)]
    steuer, unten = 0.0, 0.0
    for oben, satz in stufen:
        if basis > unten:
            steuer += (min(basis, oben) - unten) * satz
        unten = oben
    steuer = round(max(0.0, steuer - 38.58), 2)
    return sv, steuer, round(brutto - sv - steuer, 2)


P = "Personal/"
PL = "Personal/Lohn/"
K = "Kunden/"
O = "Organisation/"
M = "Marketing/"
ABL = "Ablage/Diverses/"

# =============================================================================
# Personalunterlagen
# =============================================================================
_gl = [["STRENG VERTRAULICH – nur Geschäftsführung und Lohnverrechnung"],
       ["Gehaltsliste September 2024 (Abrechnungslauf 27.09.2024)"],
       [],
       ["Pers.-Nr.", "Name", "Geburtsdatum", "SV-Nummer", "Eintritt", "Std./Woche", "Tätigkeit", "Brutto", "SV-Beitrag DN",
        "Lohnsteuer", "Netto", "IBAN"]]
_summe = [0.0, 0.0, 0.0, 0.0]
for _l in LEUTE.values():
    _sv, _st, _netto = abzuege(_l["brutto"])
    _gl.append([_l["nr"], _l["name"], _l["geb"], _l["sv"], _l["eintritt"], _l["std"], _l["taetigkeit"], _l["brutto"],
                _sv, _st, _netto, _l["iban"]])
    for _i, _w in enumerate((_l["brutto"], _sv, _st, _netto)):
        _summe[_i] = round(_summe[_i] + _w, 2)
_gl += [[], ["", "Summe", "", "", "", "", "", *_summe],
        [], ["Überweisung der Nettobezüge mit Valuta 30.09.2024. Wimmer: letzte Abrechnung, Urlaubsersatzleistung für 6 Tage folgt mit der Endabrechnung."]]
dokb(PL + "Gehaltsliste_2024-09.xlsx", "xlsx", blaetter=[("September 2024", _gl)], autor="S. Achleitner",
     stufe="streng_vertraulich", pd="geburtsdatum;sozialversicherung;entgelt;iban",
     anm="Kennzeichnung „Streng vertraulich“ passt zum Inhalt")


def lohnzettel(kurz: str, anschrift: list[str], zeilen: list[tuple[str, str, str, float]],
               abzug_extra: list[tuple[str, float]], sv_schreibweise: str) -> str:
    """Monatliche Abrechnung der Bezüge. ``zeilen``: (Lohnart, Menge, Satz, Betrag)."""
    p = LEUTE[kurz]
    nach, vor = p["name"].split()
    brutto = round(sum(z[3] for z in zeilen), 2)
    sv, steuer, netto = abzuege(brutto)
    aus = round(netto - sum(b for _, b in abzug_extra), 2)
    z = ["Lindmoser Haustechnik GmbH, Gewerbepark 14, 4633 Oberweidach", "",
         "# Abrechnung der Bezüge September 2024", "",
         f"{'Herrn' if kurz != 'Feichtlbauer' else 'Frau'}", f"{vor} {nach}", *anschrift, "",
         f">> Personalnummer: {p['nr']}", f">> {sv_schreibweise}", f">> Geburtsdatum: {p['geb']}",
         f">> Eintritt: {p['eintritt']}", f">> Tätigkeit: {p['taetigkeit']}",
         ">> Kollektivvertrag: Metallgewerbe, Arbeiter", "",
         "| Lohnart | Menge | Satz | Betrag EUR |"]
    for bez, menge, satz, betrag in zeilen:
        z.append(f"| {bez} | {menge} | {satz} | {eur(betrag)} |")
    z += ["", f">> Bruttobezug: {eur(brutto)} EUR",
          f">> Sozialversicherung Dienstnehmeranteil: - {eur(sv)} EUR",
          f">> Lohnsteuer: - {eur(steuer)} EUR",
          f">> Nettobezug: {eur(netto)} EUR"]
    for bez, betrag in abzug_extra:
        z.append(f">> {bez}: - {eur(betrag)} EUR")
    z += [f">> Auszahlungsbetrag: {eur(aus)} EUR", "",
          f"Die Überweisung erfolgt mit Valuta 30.09.2024 auf Ihr Konto {p['iban']}.",
          "Resturlaub zum 30.09.2024 und Stand des Zeitkontos entnehmen Sie bitte der Zeiterfassung.",
          "Erstellt von der Lohnverrechnung der Kanzlei Mag. Katzlinger im Auftrag der Dienstgeberin."]
    return "\n".join(z)


dokb(PL + "Lohnzettel_Reisinger_2024-09.pdf", "pdf", lohnzettel(
    "Reisinger", ["Mühlbachstraße 22", "4633 Oberweidach"], [
        ("Monatslohn", "1", "3.390,00", 3390.00),
        ("Überstunden 50 %", "6,5 h", "29,39", 191.04),
        ("Bereitschaftspauschale", "1 Woche", "180,00", 180.00),
        ("Taggeld steuerfrei", "4 Tage", "26,40", 105.60),
    ], [], f"SV-Nr. {sv_luecke(LEUTE['Reisinger']['sv'])}"),
    stufe="streng_vertraulich", pd="wohnanschrift;geburtsdatum;sozialversicherung;entgelt;iban",
    gruppe="lohnzettel-reisinger", dart="gleich", titel="Abrechnung 09/2024")

dokb(PL + "Lohnzettel_Haidinger_2024-09.pdf", "pdf", lohnzettel(
    "Haidinger", ["Kirchfeldstraße 8", "4633 Oberweidach"], [
        ("Monatslohn", "1", "3.780,00", 3780.00),
        ("Überstunden 50 %", "11 h", "32,77", 360.47),
        ("Erschwerniszulage", "38 h", "0,95", 36.10),
    ], [("Gewerkschaftsbeitrag", 37.80)],
    f"Versicherungsnummer: {LEUTE['Haidinger']['sv']}"),
    stufe="streng_vertraulich", pd="wohnanschrift;geburtsdatum;sozialversicherung;entgelt;iban;weltanschauung",
    anm="Gegenprobe Duplikat: gleiche Vorlage wie Lohnzettel Reisinger, andere Person",
    titel="Abrechnung 09/2024")

_h = LEUTE["Hodžić"]
dokb(P + "Personalstammblatt_Hodzic.docx", "docx", f"""
# Personalstammblatt

| Personalnummer | {_h['nr']} |
| Familienname | Hodžić |
| Vorname | Admir |
| Geburtsdatum, Geburtsort | {_h['geb']}, Zenica |
| Staatsbürgerschaft | Österreich |
| Familienstand | verheiratet, zwei Kinder (2018, 2021) |
| Anschrift | Welser Straße 41/3, 4633 Oberweidach |
| Telefon privat | 0664 555 43 18 |
| E-Mail privat | admir.hodzic@postfach.example |
| Versicherungsnummer | {sv_luecke(_h['sv'])} |
| Bankverbindung | {_h['iban']}, Sparbank Traunfeld |

## Dienstverhältnis
| Eintritt | {_h['eintritt']} |
| Verwendung | Servicetechniker Kälte und Wärmepumpen |
| Einstufung | Kollektivvertrag Metallgewerbe, Lohngruppe 1 (Spitzenfacharbeiter) |
| Bruttolohn | 3.520,00 EUR, vierzehnmal jährlich (Stand 01.05.2024) |
| Wochenstunden | 38,5 |
| Urlaubsanspruch | 25 Arbeitstage |
| Bereitschaftsdienst | ja, seit 01/2020 |

## Nachweise im Akt
| Lehrabschlussprüfung Kälteanlagentechnik | Zeugnis vom 14.07.2011, Kopie |
| Kältemittel-Zertifikat Kategorie I | Nr. K1-2024-0388 vom 25.03.2024 |
| Führerschein | Klassen B und BE, Nr. 19384471, ausgestellt am 12.05.2009 von der BH Traunfeld, zuletzt kontrolliert 07/2024 |
| Unterweisung Arbeitssicherheit | 15.01.2024, unterschrieben |

## Ausgegeben
Transponder Nr. 23, Tablet T-06, Diensthandy 0664 555 01 36, Tankkarte 7002, Werkzeugkoffer laut Liste W-Start.

Angelegt am 03.06.2019 (Achleitner), zuletzt geändert am 02.05.2024.
""", kopfzeile="Lindmoser Haustechnik GmbH · Personalakt", autor="S. Achleitner",
     stufe="streng_vertraulich",
     pd="geburtsdatum;wohnanschrift;telefon;email;sozialversicherung;iban;entgelt;ausweis")

dokb(P + "Bewerbungen/Bewerbung_Servicetechniker_Lechner.pdf", "pdf", """
Florian Lechner
Auwiesenstraße 15/2
4600 Wels
Tel. 0660 555 21 07
florian.lechner@mailbox.example

Lindmoser Haustechnik GmbH
z. Hd. Frau Ing. Petra Schöllhuber
Gewerbepark 14
4633 Oberweidach

>> Wels, 09.09.2024

!! Bewerbung als Servicetechniker für Heizung und Kälte

Sehr geehrte Frau Ing. Schöllhuber,

mit großem Interesse habe ich Ihre Ausschreibung gelesen. Ich bin gelernter Kälteanlagentechniker und arbeite seit sechs Jahren im Kundendienst für Wärmepumpen und Klimaanlagen. In meinem jetzigen Betrieb bin ich fast nur auf Montage in Wien und Niederösterreich unterwegs und möchte gern wieder in der Nähe meines Wohnortes arbeiten.

Störungssuche an Regelungen und der Umgang mit Kundschaft machen mir Freude. Das Kältemittel-Zertifikat der Kategorie I habe ich seit 2018, den Führerschein B und BE ebenfalls. Rufbereitschaft kenne ich aus meinem jetzigen Dienstverhältnis.

Ich könnte nach Ablauf meiner Kündigungsfrist am 1. November 2024 bei Ihnen beginnen. Über eine Einladung zu einem Gespräch freue ich mich.

Mit freundlichen Grüßen
Florian Lechner

Beilagen: Lebenslauf, Lehrabschlusszeugnis, Kältemittel-Zertifikat
===
# Lebenslauf

## Persönliche Daten
| Name | Florian Lechner |
| Geburtsdatum und -ort | 03.10.1993 in Grieskirchen |
| Staatsbürgerschaft | Österreich |
| Familienstand | in Lebensgemeinschaft, ein Kind |
| Anschrift | Auwiesenstraße 15/2, 4600 Wels |

## Berufserfahrung
| Zeitraum | Tätigkeit |
| seit 04/2018 | Servicetechniker bei Kälte-Klima Oberndorfer GmbH, Wels: Wartung und Störungsbehebung an Wärmepumpen, Kaltwassersätzen und Gewerbekälte |
| 08/2014 bis 03/2018 | Monteur bei Frigoplan Anlagenbau GmbH, Marchtrenk: Montage von Klimaanlagen in Bürogebäuden |
| 02/2014 bis 07/2014 | Grundwehrdienst, Kaserne Hörsching |

## Ausbildung
| Zeitraum | Ausbildung |
| 09/2009 bis 02/2013 | Lehre Kälteanlagentechnik bei Frigoplan Anlagenbau GmbH, Lehrabschluss mit gutem Erfolg |
| 2005 bis 2009 | Hauptschule Grieskirchen |

## Kenntnisse
Kältemittel-Zertifikat Kategorie I (2018), Schweißerprüfung Hartlöten Kupfer, Herstellerschulungen Regelungstechnik 2021 und 2023, Englisch in Wort und Schrift, Führerschein B und BE.

## Freizeit
Freiwillige Feuerwehr Wels-Pernau (Atemschutzträger), Mountainbike.
""", pt=10.5, titel="Bewerbung",
     stufe="streng_vertraulich", pd="wohnanschrift;telefon;email;geburtsdatum")

dokb("Scans/scan_0091.pdf", "scan", """
Daniela Mitterbauer
Sonnleiten 4, 4631 Krenglbach
0676 555 88 12 · d.mitterbauer@mailbox.example
*17.06.1998 in Wels, ledig

| Zeit | Station |
| 03/2021 bis heute | Elektro Zauner, Wels. Elektrotechnikerin, Installationen im Wohnbau, seit 2023 Photovoltaik und Speicher, Inbetriebnahme von Wechselrichtern |
| 09/2017 bis 02/2021 | Stadtwerke Traunfeld, Netzbetrieb. Zählermontage, Hausanschlüsse, Bereitschaft |
| 09/2013 bis 02/2017 | Lehre Elektrotechnik, Hauptmodul Elektro- und Gebäudetechnik, bei Elektro Zauner. Lehrabschluss mit Auszeichnung |
| 2009 bis 2013 | Neue Mittelschule Krenglbach |

Was ich kann
Verteilerbau, Messen und Prüfen nach den geltenden Bestimmungen, KNX-Grundkurs (2022), Photovoltaik-Planung mit Speicher, Wallboxen mit Lastmanagement. Staplerschein, Führerschein B. Ich arbeite gern selbstständig und bin Baustelle gewohnt.

Was ich suche
Eine Stelle näher bei Krenglbach, bei der Elektro und Heizung zusammenkommen (Wärmepumpen, Regelung). Vollzeit, gern Vier-Tage-Woche. Beginn nach Vereinbarung, Kündigungsfrist sechs Wochen.

Referenz: Roland Zauner (bitte erst nach Rücksprache mit mir anrufen).

Krenglbach, im September 2024
""", schrift="serif", pt=11, stempel="EINGELANGT|18. Sep. 2024|Lindmoser Haustechnik", stempel_pos=(0.56, 0.86),
     stufe="streng_vertraulich", pd="wohnanschrift;telefon;email;geburtsdatum",
     anm="Lebenslauf einer Bewerberin, falsch abgelegt unter Scans; nichtssagender Dateiname; Daten ohne Stichwort")

_g = LEUTE["Grünbacher"]
dokb("Scans/Handy/IMG_6021.jpg", "foto", f"""
>> Dr. Margit Wolfsegger
>> Ärztin für Allgemeinmedizin
>> Hauptstraße 12, 4633 Oberweidach
>> Tel. 07243 555 36

# Arbeitsunfähigkeitsbestätigung

zur Vorlage beim Dienstgeber

Patient: Erwin Grünbacher
Vers.-Nr.: {sv_luecke(_g['sv'])}
Anschrift: Am Kogl 3, 4634 Thalberg an der Traun
Dienstgeber: Lindmoser Haustechnik GmbH

!! arbeitsunfähig ab 27.05.2024
!! voraussichtlich bis einschließlich 07.06.2024

Grund: Krankheit (kein Arbeitsunfall)
Ausgehzeit: 10 bis 12 Uhr und 14 bis 16 Uhr
Wiederbestellt für: 06.06.2024

Oberweidach, 27.05.2024

Dr. M. Wolfsegger
""", pt=12.5, stempel="Dr. Margit Wolfsegger|Hauptstraße 12|4633 Oberweidach", stempel_pos=(0.5, 0.74),
     stufe="streng_vertraulich", pd="gesundheit;sozialversicherung;wohnanschrift;telefon",
     anm="Krankmeldung als Handyfoto, falsch abgelegt; Geburtsdatum nur in der Versicherungsnummer, nicht gezählt")

dokb(P + "Notfallkontakte.xlsx", "xlsx", blaetter=[("Notfall", [
    ["Notfallkontakte Belegschaft – intern, Ausdruck hängt im Büro neben dem Erste-Hilfe-Kasten"],
    ["Stand 02.10.2024"],
    [],
    ["Mitarbeiter", "im Notfall verständigen", "Beziehung", "Telefon", "Hinweis"],
    ["Achleitner Sabine", "Bernd Achleitner", "Ehemann", "0664 555 70 12", "Diabetes Typ 1, Traubenzucker in der oberen Schreibtischlade"],
    ["Ebner Markus", "Julia Ebner", "Ehefrau", "0650 555 31 90", ""],
    ["Feichtlbauer Nadine", "Rosemarie Feichtlbauer", "Mutter", "07243 555 418", ""],
    ["Grünbacher Erwin", "Christa Grünbacher", "Ehefrau", "0664 555 26 44", "nimmt Blutverdünner, bei Schnittverletzungen sofort Rettung"],
    ["Haidinger Thomas", "Bettina Lang", "Lebensgefährtin", "0676 555 09 73", ""],
    ["Hodžić Admir", "Emina Hodžić", "Ehefrau", "0664 555 43 19", ""],
    ["Kaltenböck Simon", "Franz Kaltenböck", "Vater", "07243 555 277", "Wespengiftallergie, Notfallset im Handschuhfach TF-608 PK"],
    ["Lindmoser Gerhard", "Monika Lindmoser", "Ehefrau", "0664 555 01 02", ""],
    ["Oltmanns Jannik", "Heike Oltmanns", "Mutter", "+49 8531 555 0142", ""],
    ["Pühringer Jonas", "Andrea Pühringer", "Mutter", "0660 555 64 08", "minderjährig bis 05/2025, Mutter immer verständigen"],
    ["Reisinger Lukas", "Sarah Reisinger", "Schwester", "0650 555 12 86", ""],
    ["Schöllhuber Petra", "Georg Schöllhuber", "Ehemann", "0664 555 39 51", ""],
])], autor="Nadine",
     stufe="streng_vertraulich", pd="telefon;gesundheit",
     anm="Kennzeichnung „intern“ passt nicht: private Nummern von Angehörigen und Gesundheitshinweise")

_w = LEUTE["Wimmer"]
_ZEUGNIS = "\n".join(KOPF_LH + [
    "", ">> Oberweidach, 30.09.2024", "",
    "# Dienstzeugnis", "",
    f"Herr Stefan Wimmer, geboren am {_w['geb']}, wohnhaft in Hofmark 31, 4633 Oberweidach, war vom 03.05.2016 bis 30.09.2024 in unserem Unternehmen als Elektroinstallateur beschäftigt.",
    "",
    "Sein Aufgabengebiet umfasste die Elektroinstallation bei Badsanierungen und Heizungstausch, den Anschluss und die Inbetriebnahme von Wärmepumpen, Lüftungsanlagen und Ladestationen, die Verdrahtung von Regelungen sowie die Überprüfung elektrischer Anlagen samt Erstellung der Prüfprotokolle. Seit 2021 war er für die gesamte Elektro- und Regelungstechnik unserer größeren Baustellen verantwortlich und hat dabei auch Lehrlinge angeleitet.",
    "",
    "Herr Wimmer hat die ihm übertragenen Arbeiten stets selbstständig, sorgfältig und zu unserer vollsten Zufriedenheit erledigt. Er verfügt über ein ausgezeichnetes Fachwissen, das er durch Schulungen laufend erweitert hat. Bei Kunden, Vorgesetzten und Kollegen war er wegen seiner ruhigen und verlässlichen Art gleichermaßen geschätzt.",
    "",
    "Das Dienstverhältnis endet auf Wunsch von Herrn Wimmer durch Dienstnehmerkündigung. Wir bedauern sein Ausscheiden, danken ihm für die langjährige Mitarbeit und wünschen ihm für seinen weiteren Weg alles Gute.",
    "", "Lindmoser Haustechnik GmbH", "", "Gerhard Lindmoser", "Geschäftsführer"])
dokb(P + "Dienstzeugnis_Wimmer.docx", "docx", _ZEUGNIS, autor="S. Achleitner",
     stufe="streng_vertraulich", pd="telefon;email;geburtsdatum;wohnanschrift",
     gruppe="dienstzeugnis-wimmer", dart="inhaltsgleich", anm="dasselbe Schreiben als DOCX und als PDF")
dokb(P + "Wimmer_Stefan/Dienstzeugnis.pdf", "pdf", _ZEUGNIS, pt=11, titel="Dienstzeugnis",
     stufe="streng_vertraulich", pd="telefon;email;geburtsdatum;wohnanschrift",
     gruppe="dienstzeugnis-wimmer", dart="inhaltsgleich", anm="dasselbe Schreiben als DOCX und als PDF")

dokb(P + "Ausweiskopien.txt", "txt", """
Ausweiskopien - Ordner im Tresor, Fach 2            Stand 14.10.2024

Brauchen wir für die Baustellenausweise im Chemiepark und für die Mietwagen.
Originale NIE behalten, nur kopieren und zurückgeben.

Hodzic Admir       Reisepass Nr. U 4471203, ausgestellt 18.07.2019, gilt bis 17.07.2029
Reisinger Lukas    Führerschein Nr. 14223387 (B, BE), ausgestellt 02.09.2014
Kaltenböck Simon   Führerschein 20117745, B + C1 (für die Pritsche), C1 befristet bis 03/2027
Haidinger Thomas   Personalausweis 61840277, gilt bis 11/2031
Oltmanns Jannik    dt. Personalausweis L7KX03P4T, gilt bis 03/2031
Pühringer Jonas    hat noch nichts gebracht (L17 läuft) -> Reisepass nachbringen lassen

Wimmer: Kopien am 30.09. vernichtet.
""", stufe="streng_vertraulich", pd="ausweis")

dokb(P + "Oltmanns_Jannik/LStB_2023.pdf", "pdf", """
# Ausdruck der elektronischen Lohnsteuerbescheinigung für 2023

Nachstehende Daten wurden maschinell an die Finanzverwaltung übertragen.

Herrn
Jannik Oltmanns
Innlände 27
94072 Bad Füssing

>> Arbeitgeber: Elektro Stelzhammer GmbH
>> Rottfeldstraße 9, 94060 Pocking
>> Personalnummer: 00318
>> Datum: 14.02.2024

| Angabe | Wert |
| Identifikationsnummer | 48 205 917 364 |
| Geburtsdatum | 23.04.1992 |
| Steuerklasse / Faktor | I |
| Kinderfreibeträge | 0,0 |
| Kirchensteuermerkmale | rk |
| Dauer des Dienstverhältnisses | 01.01. bis 31.12.2023 |

| Nr. | Bezeichnung | EUR |
| 3 | Bruttoarbeitslohn einschl. Sachbezüge | 41.862,40 |
| 4 | Einbehaltene Lohnsteuer von 3 | 6.214,00 |
| 5 | Einbehaltener Solidaritätszuschlag von 3 | 0,00 |
| 6 | Einbehaltene Kirchensteuer des Arbeitnehmers von 3 | 497,12 |
| 22a | Arbeitgeberanteil zur gesetzlichen Rentenversicherung | 3.893,20 |
| 23a | Arbeitnehmeranteil zur gesetzlichen Rentenversicherung | 3.893,20 |
| 25 | Arbeitnehmerbeiträge zur gesetzlichen Krankenversicherung | 3.432,72 |
| 26 | Arbeitnehmerbeiträge zur sozialen Pflegeversicherung | 837,25 |
| 27 | Arbeitnehmerbeiträge zur Arbeitslosenversicherung | 544,21 |

Finanzamt, an das die Lohnsteuer abgeführt wurde: Passau (Steuernummer des Arbeitgebers 153/999/40218).

Dieser Ausdruck dient nur Ihrer Information und ist der Einkommensteuererklärung nicht beizufügen.
""", pt=10, titel="Lohnsteuerbescheinigung 2023",
     stufe="streng_vertraulich", pd="steuer_id;geburtsdatum;wohnanschrift;entgelt;weltanschauung",
     anm="deutsches Muster; Kirchensteuermerkmal verrät die Konfession")

dokb(P + "doc01234.pdf", "scan", """
>> Elektro Stelzhammer GmbH
>> Rottfeldstraße 9, 94060 Pocking
>> Betriebsnummer 98765432

# Meldebescheinigung zur Sozialversicherung

für den Arbeitnehmer nach § 25 DEÜV

Herrn
Jannik Oltmanns
Innlände 27
94072 Bad Füssing

| Angabe | Inhalt |
| Versicherungsnummer | 13 230492 O 047 |
| Geburtsdatum | 23.04.1992 |
| Staatsangehörigkeit | deutsch |
| Personalnummer | 00318 |
| Grund der Abgabe | 30 Abmeldung wegen Ende der Beschäftigung |
| Beschäftigungszeit | 01.01.2024 bis 30.09.2024 |
| Personengruppe | 101 |
| Beitragsgruppen | 1 1 1 1 |
| Beitragspflichtiges Bruttoarbeitsentgelt | 32.418 EUR |
| Krankenkasse | BKK Donau-Inn, Passau |
| Tätigkeitsschlüssel | 26212 2 4 1 1 |

Diese Bescheinigung ist sorgfältig aufzubewahren. Sie dient dem Nachweis gegenüber dem Rentenversicherungsträger.

Pocking, 08.10.2024

Maschinell erstellt, ohne Unterschrift gültig.
""", schrift="mono", pt=10.5, stempel="PERSÖNLICH|VERTRAULICH", stempel_pos=(0.1, 0.03), nn=True,
     stufe="streng_vertraulich", pd="sozialversicherung;geburtsdatum;wohnanschrift;entgelt",
     anm="deutsches Muster (Rentenversicherungsnummer); nichtssagender Dateiname; Stempel „Persönlich/Vertraulich“")

_k = LEUTE["Kaltenböck"]
dokb(ABL + "Neu Textdokument.txt", "txt", f"""
für Fr. Edlmayr, tel. durchgeben oder mailen - NOCH NICHT GESCHICKT!!

Der Simon kriegt ab Oktober 3.350 statt 3.180, hat ihm Gerhard am Freitag zugesagt, weil er jetzt das Lager macht. Kaltenböck Simon, {sv_luecke(_k['sv'])}.

Beim Thomas bitte weiter jeden Monat die 37,80 für die Gewerkschaft abziehen. Er hat das nie widerrufen, auch wenn er jetzt was anderes sagt, der Zettel von 2012 liegt im Akt.

Jonas hat ein neues Konto, ab sofort {iban_at('00233190457')}, das alte bei der Mutter nicht mehr verwenden.

Erwin war 27.5. bis 7.6. daheim, Bandscheibe, Bestätigung von der Wolfsegger liegt bei. Er geht im September drei Wochen auf Kur nach Bad Hall, bitte gleich vormerken.

Nadine geht mit 1.11. von 20 auf 25 Stunden, macht dann 1.997,50.

Der Neue (Oltmanns, statt Stefan) fängt am 1.10. an, 3.480, wohnt drüben in Bayern. Seine Papiere schick ich extra, ich kenn mich mit dem deutschen Zeug nicht aus.
""", nn=True, stufe="streng_vertraulich", pd="entgelt;sozialversicherung;weltanschauung;iban;gesundheit",
     anm="Notiz an die Lohnverrechnung, falsch abgelegt; nichtssagender Dateiname; Daten im Fließtext, SV-Nummer ohne Stichwort")


def _anp(kurz: str, neu: float, ab: str, bem: str = "") -> list:
    p = LEUTE[kurz]
    return [p["name"], p["geb"], p["sv"], p["std"], p["brutto"], neu, ab, bem]


dokb(ABL + "Übersicht_neu.xlsx", "xlsx", blaetter=[("Tabelle1", [
    ["2025 - Vorschlag G.L., noch mit niemandem besprochen!"],
    [],
    ["Name", "geb.", "Nr.", "Std.", "alt", "neu", "ab", "Anm."],
    _anp("Achleitner", 3650.00, "01.01.", "macht seit Sommer auch die Nachträge"),
    _anp("Schöllhuber", 4900.00, "01.01.", ""),
    _anp("Ebner", 4480.00, "01.01.", "hat Angebot von Hörtenhuber, halten!"),
    _anp("Haidinger", 3900.00, "01.03.", "erst wenn das mit dem Zuspätkommen aufhört"),
    _anp("Grünbacher", 3700.00, "01.01.", "nur KV-Erhöhung"),
    _anp("Hodžić", 3750.00, "01.01.", "Kälteschein, Bereitschaft"),
    _anp("Reisinger", 3600.00, "01.01.", ""),
    _anp("Kaltenböck", 3350.00, "01.10.", "schon zugesagt"),
    _anp("Feichtlbauer", 1997.50, "01.11.", "25 Std."),
    _anp("Pühringer", 1395.00, "01.09.", "3. Lehrjahr, laut KV"),
    [],
    ["Mehrkosten im Jahr inkl. Lohnnebenkosten ca. 31.000 - mit Katzlinger durchrechnen"],
])], autor="G. Lindmoser", nn=True,
     stufe="streng_vertraulich", pd="geburtsdatum;sozialversicherung;entgelt",
     anm="Gehaltsübersicht, falsch abgelegt; nichtssagender Dateiname; nur Tabellenspalten ohne Stichwort")

_KRANK = """
# Betriebsanweisung: Vorgehen im Krankenstand

Gültig ab 01.02.2024 für alle Beschäftigten einschließlich der Lehrlinge.

## 1. Sofort melden
Wer krank ist, ruft am ersten Tag vor Arbeitsbeginn, spätestens um 6:45 Uhr, im Büro an (07243 555 01-0). Ist dort noch niemand, auf den Anrufbeantworter sprechen und zusätzlich den Obermonteur verständigen. Eine Nachricht in der Gruppe am Handy genügt nicht.

## 2. Ärztliche Bestätigung
Ab dem ersten Tag ist eine ärztliche Bestätigung über Beginn und voraussichtliche Dauer der Arbeitsunfähigkeit zu bringen. Sie muss innerhalb von drei Tagen im Büro sein, ein Foto vorab genügt. Die Diagnose geht den Betrieb nichts an und steht auch nicht auf der Bestätigung.

## 3. Verlängerung und Gesundmeldung
Dauert der Krankenstand länger als angegeben, am letzten bestätigten Tag bis Mittag anrufen. Am Tag vor der Rückkehr bitte kurz im Büro melden, damit die Einteilung stimmt.

## 4. Krank im Urlaub
Wer im Urlaub länger als drei Kalendertage krank ist und das sofort meldet und bestätigen lässt, bekommt die Urlaubstage gutgeschrieben.

## 5. Arbeitsunfall
Jeder Unfall bei der Arbeit oder auf dem Arbeitsweg ist am selben Tag zu melden, auch wenn zunächst kein Arzt nötig ist. Das Büro erstattet die Unfallmeldung.

## 6. Was wir nicht wollen
Niemand kommt krank auf die Baustelle. Wer mit Fieber Leitern steigt, gefährdet sich und andere. Umgekehrt gilt: Wer im Krankenstand bei Arbeiten angetroffen wird, die der Genesung schaden, muss mit Konsequenzen rechnen.

## 7. Rückkehr nach langer Abwesenheit
Nach mehr als vier Wochen führt Petra ein kurzes Gespräch über den Wiedereinstieg, auf Wunsch stufenweise.

Oberweidach, 22.01.2024, Gerhard Lindmoser
"""
dokb(P + "Vorgehen_im_Krankenstand.pdf", "pdf", _KRANK, pt=10.5, titel="Betriebsanweisung Krankenstand",
     stufe="intern", pd="telefon", gruppe="krankenstand", dart="aehnlich",
     anm="nur Stichwort Krankenstand, keine Gesundheitsdaten")
dokb("Scans/scan_0088.pdf", "scan", _KRANK, pt=10.5, stempel="AUSHANG|bis auf Widerruf", stempel_pos=(0.6, 0.87),
     nn=True, stufe="intern", pd="telefon", gruppe="krankenstand", dart="aehnlich",
     anm="Scan der Betriebsanweisung, die auch als Text-PDF vorliegt; nur Stichwort, keine Daten")

dokb(O + "Merkblatt_Datenschutz.pdf", "pdf", """
# Merkblatt Datenschutz für alle Mitarbeiterinnen und Mitarbeiter

Fassung 2 vom 11.03.2024

## Worum geht es?
Wir haben mit vielen Daten über Menschen zu tun: Kundinnen und Kunden, Mieter in den Wohnanlagen, Bewerber und natürlich die eigene Belegschaft. Die Datenschutz-Grundverordnung verlangt, dass wir damit sorgsam umgehen. Dieses Merkblatt fasst zusammen, was das im Alltag heißt.

## Was sind personenbezogene Daten?
Alles, was sich einer bestimmten Person zuordnen lässt: Name, Anschrift, Telefonnummer, Mailadresse, Geburtsdatum, Kontonummer, Sozialversicherungsnummer, aber auch Fotos aus einer Wohnung oder der Zählerstand eines Haushalts. Besonders heikel sind Angaben zur Gesundheit, zur Religion oder zur Mitgliedschaft in einer Gewerkschaft.

## Sechs Regeln für den Alltag
1. Nur aufschreiben, was wir für den Auftrag brauchen. Das Geburtsdatum einer Kundin brauchen wir für einen Thermentausch nicht.
2. Kundendaten gehören in den Kundenakt und in die Branchensoftware, nicht auf Zettel im Auto und nicht in private Chatgruppen.
3. Fotos beim Kunden nur von der Anlage, nicht von Personen, Dokumenten oder dem Wohnzimmer.
4. Personalunterlagen liegen ausschließlich im Ordner Personal und im versperrten Schrank im Büro. Lohnzettel werden nicht offen im Fach abgelegt.
5. Tablet und Diensthandy mit Sperrcode sichern. Verlust sofort im Büro melden, auch am Wochenende.
6. Auskünfte am Telefon über Kunden oder Kollegen nur an Personen, die wir kennen. Im Zweifel zurückrufen.

## Wenn etwas passiert
Ein verlorenes Tablet, eine Mail an den falschen Empfänger oder ein Einbruch ins Fahrzeug mit Kundenunterlagen kann eine meldepflichtige Datenpanne sein. Die Frist für die Meldung an die Behörde beträgt 72 Stunden. Deshalb: sofort Sabine oder Gerhard verständigen, nichts selbst unter den Teppich kehren.

## Fragen und Auskunftsersuchen
Will jemand wissen, welche Daten wir über ihn gespeichert haben, oder verlangt die Löschung, dann freundlich Namen und Erreichbarkeit notieren und an datenschutz@lindmoser-haustechnik.example weitergeben. Nichts zusagen, nichts selbst löschen.

## Aufbewahrung
Rechnungen und Buchhaltungsunterlagen sieben Jahre, Bewerbungen längstens sieben Monate nach der Absage, Personalakten bis drei Jahre nach dem Austritt, Lohnkonten sieben Jahre.
""", pt=10.5, titel="Merkblatt Datenschutz",
     stufe="intern", pd="email", anm="redet über personenbezogene Daten, enthält außer einer Funktionsadresse keine")

dokb("IT/Passwortrichtlinie.docx", "docx", """
# Passwortrichtlinie

Gilt für alle Benutzerkonten der Lindmoser Haustechnik GmbH: Windows-Anmeldung, E-Mail, Branchensoftware, Zeiterfassung, Tablets. Erstellt gemeinsam mit Stögmüller IT, gültig ab 01.04.2024.

## 1. Länge vor Sonderzeichen
Ein Passwort hat mindestens 14 Zeichen. Am einfachsten ist ein Satz aus vier oder fünf Wörtern, die nichts miteinander zu tun haben. Der Firmenname, der eigene Name, das Kennzeichen des Firmenwagens und Jahreszahlen sind tabu.

## 2. Jedes Konto ein eigenes Passwort
Das Passwort für die Windows-Anmeldung wird nirgends sonst verwendet, schon gar nicht privat. Für alles Weitere gibt es den Passwort-Tresor, den Clemens auf jedem Rechner eingerichtet hat.

## 3. Nicht aufschreiben, nicht weitersagen
Keine Zettel unter der Tastatur, am Bildschirm oder im Handschuhfach. Passwörter werden weder am Telefon noch per Mail oder Chat weitergegeben, auch nicht an Clemens und nicht an die Chefin. Wer Vertretung braucht, bekommt eine eigene Berechtigung.

## 4. Zweiter Faktor
Für E-Mail und Fernzugriff ist die Bestätigung über die App am Diensthandy Pflicht. Wer eine Anfrage bekommt, die er nicht selbst ausgelöst hat, lehnt ab und meldet das im Büro.

## 5. Wechsel
Passwörter müssen nicht mehr alle 90 Tage geändert werden. Sofort zu ändern sind sie, wenn ein Gerät verloren geht, wenn jemand zugeschaut hat oder wenn eine Warnung der IT kommt.

## 6. Gemeinsame Zugänge
Zugänge, die mehrere brauchen (WLAN der Gäste, Lieferantenportale), verwaltet das Büro im Tresor. Sie werden geändert, wenn jemand aus dem Betrieb ausscheidet.

## 7. Bildschirmsperre
Beim Verlassen des Platzes Windows-Taste und L. Tablets sperren sich nach zwei Minuten von selbst; das wird nicht umgestellt.

Verstöße sind kein Kavaliersdelikt: Über ein einziges erratenes Passwort kann die gesamte Kundendatei abfließen.
""", autor="P. Schöllhuber", stufe="intern", pd="",
     anm="Passwortrichtlinie ohne ein einziges Passwort")

dokb("IT/wlan_usw.txt", "txt", """
ZUGÄNGE BÜRO - nur Sabine + Gerhard!!!          zuletzt geändert 03.09.2024

WLAN Büro        LH-Buero          Kupfer-Fitting-28mm!
WLAN Gäste       LH-Gast           heizung2024
WLAN Halle 3     LH-Halle          Sektionaltor#9

Router/Firewall  https://192.168.10.1     admin / Tr4un!Fels#71
NAS              \\\\nas01\\sicherung       Benutzer sicherung   Pl4tte-A-und-B
Branchensoftware Verwalter: chef          Lindm0ser!1994
Zeiterfassung    Admin-Portal             achleitner / Stempel-Uhr-0645
Mail office@lindmoser-haustechnik.example Sommer#Oberweidach24

Alarmanlage Halle 3     4 7 1 9 (seit 03.09., vorher 2580)
Tresor Büro             22 - 48 - 06
Schlüsselkasten Hof     Code 1994
Bereitschaftshandy      Entsperren 0124, SIM-PIN 7731

Online-Banking: Verfügernummer 99481220, die PIN hat nur Gerhard im Kopf.

Wenn was nicht geht: Clemens, 0664 555 77 40
""", nn=True, stufe="streng_vertraulich", pd="zugangsdaten;email;telefon",
     anm="Zugangsdaten im Klartext; nichtssagender Dateiname")

dokb(O + "Fuhrpark/Tankkarten.xlsx", "xlsx", blaetter=[("Karten", [
    ["Tankkarten 2024"],
    [],
    ["Kennzeichen", "Karte", "PIN", "Limit/Monat EUR", "Lenker", "gültig bis"],
    ["TF-482 KT", "7001", "3906", 600, "Haidinger", "12/2026"],
    ["TF-731 LM", "7002", "5512", 600, "Hodžić", "12/2026"],
    ["TF-219 HS", "7003", "0847", 800, "Reisinger", "12/2026"],
    ["TF-355 EW", "7004", "2231", 500, "Wimmer, ab 10/2024 Oltmanns", "12/2026"],
    ["TF-608 PK", "7005", "6670", 700, "Kaltenböck / Lager", "12/2026"],
    ["TF-100 GL", "Ladekarte 12", "ohne", "", "G. Lindmoser", ""],
    [],
    ["Ersatzkarte 7009 liegt im Tresor, PIN 4418. Sperren bei Verlust: Hotline 0800 555 660"],
])], autor="S. Achleitner",
     stufe="streng_vertraulich", pd="zugangsdaten;telefon",
     anm="PINs der Tankkarten in einer unauffälligen Fuhrparkliste")

dokb(P + "Lehrling_gesucht_2025.docx", "docx", """
# Lehre mit Zukunft: Installations- und Gebäudetechniker/in

Lehrstelle ab September 2025 in Oberweidach

Du schraubst gern, willst am Abend sehen, was du gemacht hast, und sitzt nicht gern den ganzen Tag? Dann schau bei uns vorbei. Wir bauen Heizungen, Bäder und Lüftungen, vom Einfamilienhaus bis zur Wohnanlage, und bilden seit 1996 Lehrlinge aus.

## Das lernst du bei uns
Rohre verlegen, pressen, löten und schweißen
Wärmepumpen, Pelletskessel und Solaranlagen montieren und in Betrieb nehmen
Bäder vom Rohbau bis zur Armatur fertigstellen
Pläne lesen und am Tablet dokumentieren

## Das solltest du mitbringen
Positiver Pflichtschulabschluss
Handwerkliches Geschick und Hausverstand
Verlässlichkeit, auch um sieben in der Früh

## Das bekommst du
Lehrlingseinkommen laut Kollektivvertrag: 880 Euro im ersten, 1.830 Euro im vierten Lehrjahr
Prämie für gute Zeugnisse und den Führerschein B nach der Lehrabschlussprüfung
Eigenes Werkzeug und Arbeitskleidung vom ersten Tag an
Einen fixen Kollegen als Paten

Schnuppertage sind jederzeit möglich. Melde dich bei Petra Schöllhuber: 07243 555 01-15 oder lehre@lindmoser-haustechnik.example.

Lindmoser Haustechnik GmbH, Gewerbepark 14, 4633 Oberweidach. Ausgezeichnet als Vorbildlicher Lehrbetrieb des Bezirks Traunfeld.
""", autor="Nadine", stufe="oeffentlich", pd="email;telefon",
     anm="Stellenanzeige, falsch abgelegt: Öffentliches im Ordner Personal")

# =============================================================================
# Kundendaten von Privatpersonen
# =============================================================================
_IBAN_STOCKINGER = iban_at("00361227804")
dokb(K + "Stockinger/SEPA-Mandat.pdf", "scan", f"""
Lindmoser Haustechnik GmbH
Gewerbepark 14, 4633 Oberweidach

# SEPA-Lastschriftmandat

Gläubiger-Identifikationsnummer: AT12ZZZ00000099999
Mandatsreferenz: WV-2024-0317

Ich ermächtige die Lindmoser Haustechnik GmbH, Zahlungen von meinem Konto mittels SEPA-Lastschrift einzuziehen. Zugleich weise ich mein Kreditinstitut an, die von der Lindmoser Haustechnik GmbH auf mein Konto gezogenen SEPA-Lastschriften einzulösen.

Ich kann innerhalb von acht Wochen, beginnend mit dem Belastungsdatum, die Erstattung des belasteten Betrages verlangen. Es gelten dabei die mit meinem Kreditinstitut vereinbarten Bedingungen.

| Kontoinhaberin | Maria Stockinger |
| Straße | Fliederweg 12 |
| PLZ und Ort | 4633 Oberweidach |
| IBAN | {_IBAN_STOCKINGER} |
| Kreditinstitut | Sparbank Traunfeld |
| Zahlungsart | wiederkehrende Zahlung (Wartungspauschale Gastherme, jährlich im Oktober) |

Oberweidach, am 07.10.2024

gez. Maria Stockinger
""", pt=11.5, stempel="ERFASST|09.10.2024 Ac", stempel_pos=(0.6, 0.8),
     stufe="vertraulich", pd="iban;wohnanschrift")

dokb(K + "Kundenliste_Wartung_privat.xlsx", "xlsx", blaetter=[("Wartung privat", [
    ["Wartungskunden privat – Tourenplanung Herbst 2024"],
    [],
    ["Kd.-Nr.", "Name", "Straße", "Ort", "Telefon", "E-Mail", "Gerät", "Baujahr", "letzte Wartung", "Vertrag", "Anmerkung"],
    [20311, "Stockinger Maria", "Fliederweg 12", "4633 Oberweidach", "0664 555 62 40", "maria.stockinger@mailbox.example", "Gastherme 24 kW", 2014, "19.10.2023", "ja, neu 2024", "Lastschrift"],
    [20178, "Wiesinger Karin und Johann", "Obstgartenweg 7", "4633 Oberweidach", "07243 555 318", "fam.wiesinger@postfach.example", "Gas-Brennwert 18 kW", 2019, "06.11.2023", "ja", ""],
    [20402, "Mairhofer Hildegard", "Lindenplatz 3/7", "4633 Oberweidach", "07243 555 149", "", "Gastherme 18 kW", 2008, "14.09.2023", "über Hausverwaltung", "nicht mittwochs, nicht vor 9 Uhr"],
    [20455, "Pfeiffer Günther", "Hofmark 18", "4633 Oberweidach", "0650 555 27 31", "g.pfeiffer@postfach.example", "Pelletskessel 15 kW", 2017, "02.10.2023", "ja", "Hund im Garten, vorher anrufen"],
    [20467, "Dr. Rauscher Elfriede", "Am Sonnenhang 9", "4633 Oberweidach", "07243 555 402", "", "Ölkessel 25 kW", 1999, "27.11.2023", "nein", "Tausch 2025 angeboten"],
    [20513, "Lehner Christoph und Anna", "Feldgasse 21", "4634 Thalberg an der Traun", "0676 555 90 14", "lehner.feldgasse@mailbox.example", "Wärmepumpe Luft/Wasser 8 kW", 2022, "15.01.2024", "ja", "Garantie Verdichter nur mit Wartung"],
    [20528, "Schwarzlmüller Josef", "Kirchenplatz 6", "4634 Thalberg an der Traun", "07243 555 233", "", "Gastherme 24 kW", 2011, "09.10.2023", "ja", "zahlt bar"],
    [20544, "Aigner-Kreuzmayr Sophie", "Mühlbachstraße 4", "4633 Oberweidach", "0699 555 44 02", "sophie.ak@postfach.example", "Wohnraumlüftung", 2020, "22.02.2024", "ja", "Filter G4/F7 mitnehmen"],
    [20561, "Baumgartner Otto", "Traunweg 33", "4633 Oberweidach", "07243 555 127", "", "Gas-Brennwert 22 kW", 2016, "30.10.2023", "ja", "schwerhörig, lange läuten"],
    [20570, "Yıldız Ayşe und Mehmet", "Siedlerstraße 14/2", "4633 Oberweidach", "0660 555 18 77", "yildiz.m@mailbox.example", "Gastherme 18 kW", 2013, "12.10.2023", "nein", ""],
    [20588, "Hartl Roswitha", "Obstgartenweg 15", "4633 Oberweidach", "0664 555 03 68", "r.hartl@postfach.example", "Wärmepumpe Luft/Wasser 10 kW", 2023, "erste Wartung fällig", "ja", ""],
    [20593, "Gruber Manfred", "Am Anger 11", "4634 Thalberg an der Traun", "07243 555 381", "", "Ölkessel 20 kW", 2004, "18.11.2023", "nein", "Tank fast leer lt. Kunde"],
])], autor="Nadine",
     stufe="vertraulich", pd="telefon;email;wohnanschrift")

_WV_PARTEIEN = ["zwischen", "Lindmoser Haustechnik GmbH, Gewerbepark 14, 4633 Oberweidach (im Folgenden: Auftragnehmerin)",
                "und", "Frau Maria Stockinger, Fliederweg 12, 4633 Oberweidach, Tel. 0664 555 62 40 (im Folgenden: Kundin)"]


def _wv_stockinger(entwurf: bool) -> str:
    preis = "149,00" if entwurf else "159,00"
    teile = [
        ("Gerät", [
            "Gegenstand dieses Vertrages ist die Gastherme mit 24 kW Nennleistung, Baujahr 2014, samt Raumthermostat im Wohnhaus Fliederweg 12."]),
        ("Leistungen", [
            "Die Auftragnehmerin wartet das Gerät einmal jährlich, jeweils im Oktober. Die Wartung umfasst die Reinigung von Brenner und Wärmetauscher, die Prüfung der Sicherheitseinrichtungen, die Abgasmessung und den Tausch des Dichtungssatzes.",
            "Über jede Wartung erhält die Kundin ein Protokoll mit den Messwerten." if entwurf else
            "Über jede Wartung erhält die Kundin ein Protokoll mit den Messwerten. Die Eintragung im Prüfbuch für den Rauchfangkehrer nimmt der Techniker vor.",
        ]),
        ("Störungen", [
            "Kundinnen und Kunden mit Wartungsvertrag werden bei Störungen bevorzugt betreut. Während der Heizperiode kommt ein Techniker spätestens am nächsten Werktag." if entwurf else
            "Kundinnen und Kunden mit Wartungsvertrag werden bei Störungen bevorzugt betreut. Während der Heizperiode kommt ein Techniker innerhalb von 24 Stunden, auch am Wochenende.",
            "Störungseinsätze und Ersatzteile werden nach der jeweils gültigen Preisliste verrechnet. Auf die Arbeitszeit erhält die Kundin 10 % Nachlass."]),
        ("Entgelt", [
            f"Die Wartungspauschale beträgt {preis} EUR netto pro Jahr zuzüglich Umsatzsteuer und enthält die Anfahrt. Sie ist nach dem Verbraucherpreisindex 2020 wertgesichert.",
            "Die Pauschale wird nach der Wartung in Rechnung gestellt und ist binnen 14 Tagen zu bezahlen." if entwurf else
            "Die Pauschale wird nach der Wartung in Rechnung gestellt und mittels SEPA-Lastschrift vom Konto der Kundin eingezogen (Mandatsreferenz WV-2024-0317)."]),
        ("Laufzeit", [
            "Der Vertrag beginnt am 01.10.2024 und wird auf unbestimmte Zeit abgeschlossen. Er kann von beiden Seiten mit einer Frist von einem Monat zum 30.09. jedes Jahres gekündigt werden." if not entwurf else
            "Der Vertrag beginnt am 01.10.2024 und läuft drei Jahre. Danach verlängert er sich jeweils um ein Jahr, wenn er nicht drei Monate vor Ablauf gekündigt wird."]),
        ("Schlussbestimmungen", SCHLUSS_VERTRAG[:2]),
    ]
    schluss = (["", "ENTWURF vom 24.09.2024 – Frau Stockinger will keine Bindung auf drei Jahre und lieber abbuchen lassen. Preis mit Petra klären."]
               if entwurf else
               unterschriften("Oberweidach, am 07.10.2024", "Lindmoser Haustechnik GmbH", "Maria Stockinger"))
    return paragrafen("Wartungsvertrag für eine Gastherme" + ("" if entwurf else " Nr. WV-2024-0317"), _WV_PARTEIEN, teile, schluss)


dokb(K + "Stockinger/Wartungsvertrag_Entwurf.docx", "docx", _wv_stockinger(True), autor="Nadine",
     stufe="vertraulich", pd="wohnanschrift;telefon", gruppe="wv-stockinger", dart="aehnlich",
     anm="Entwurf; Endfassung liegt als PDF vor")
dokb(K + "Stockinger/Wartungsvertrag_WV-2024-0317.pdf", "pdf", _wv_stockinger(False), pt=10.5, titel="Wartungsvertrag",
     stufe="vertraulich", pd="wohnanschrift;telefon", gruppe="wv-stockinger", dart="aehnlich",
     anm="Endfassung zum Entwurf")

# --- Zwei Fassungen eines Angebots --------------------------------------------
_HEIMSTATT = ["Wohnbaugenossenschaft Heimstatt Traun", "reg. Gen. m. b. H.", "z. Hd. Herrn Ing. Josef Dallinger",
              "Siedlerstraße 12", "4633 Oberweidach"]
_ANG_SCHLUSS = ["## Ausführung und Zahlung",
                "Die Arbeiten erfolgen außerhalb der Heizperiode oder an einem milden Tag; die Heizung ist dafür etwa fünf Stunden außer Betrieb. Die Bewohner verständigen wir per Aushang drei Tage vorher.",
                "Zahlung 30 Tage netto nach Rechnungslegung.", "",
                "## Bedingungen",
                "Alle Preise verstehen sich in Euro. An dieses Angebot halten wir uns 30 Tage gebunden.",
                "Es gelten unsere Allgemeinen Geschäftsbedingungen in der Fassung 01/2024. Die Gewährleistung beträgt drei Jahre ab Übergabe.", "",
                "Mit freundlichen Grüßen", "Ing. Petra Schöllhuber, Technische Leitung"]
_ANG_VORTEXT = ("Sehr geehrter Herr Ing. Dallinger, bei der Hauptwartung der Heizzentrale Ahornstraße 2-8 am 10.09.2024 haben wir "
                "ein deutliches Lagergeräusch an der Umwälzpumpe des Heizkreises 2 und einen zu niedrigen Vordruck im Ausdehnungsgefäß "
                "festgestellt. Wir bieten Ihnen die Erneuerung wie folgt an:")
dokb(K + "Heimstatt_Traun/Angebot_A-2024-141.pdf", "pdf", rechnung(
    LH, "A-2024-141", "14.10.2024", [
        ("Hocheffizienz-Umwälzpumpe DN 40, geregelt, mit Wärmedämmschale, für Heizkreis 2 (Stiege 6 und 8)", 1, "Stk", 890.00),
        ("Absperrschieber DN 40 vor und nach der Pumpe erneuern", 2, "Stk", 64.00),
        ("Demontage der alten Pumpe, Einbau, elektrischer Anschluss, Entlüften und Einregulieren", 1, "pausch.", 162.00),
    ], empf=_HEIMSTATT, betreff="Angebot A-2024-141: Pumpentausch Heizzentrale Ahornstraße", nummer_wort="Angebotsnummer",
    vortext=_ANG_VORTEXT, zeilen_kopf=["Bearbeiterin: Ing. Petra Schöllhuber, Durchwahl 15"], schluss=_ANG_SCHLUSS),
    fusszeile=FUSS_LH, stufe="vertraulich", pd="email;telefon;iban", gruppe="angebot-141", dart="aehnlich",
    anm="erste Fassung des Angebots")
dokb(K + "Heimstatt_Traun/Angebot_A-2024-141a.pdf", "pdf", "!! VERTRAULICH – nur für den Empfänger bestimmt\n\n" + rechnung(
    LH, "A-2024-141a", "28.10.2024", [
        ("Hocheffizienz-Umwälzpumpe DN 40, geregelt, mit Wärmedämmschale, für Heizkreis 2 (Stiege 6 und 8)", 1, "Stk", 845.00),
        ("Absperrschieber DN 40 vor und nach der Pumpe erneuern", 2, "Stk", 64.00),
        ("Membran-Ausdehnungsgefäß 400 l erneuern, da die Membran laut Nachmessung vom 21.10. defekt ist", 1, "Stk", 1180.00),
        ("Demontage der alten Pumpe, Einbau, elektrischer Anschluss, Entlüften und Einregulieren", 1, "pausch.", 162.00),
    ], empf=_HEIMSTATT, betreff="Angebot A-2024-141a: Pumpentausch Heizzentrale Ahornstraße", nummer_wort="Angebotsnummer",
    vortext=_ANG_VORTEXT + " Diese Fassung ersetzt unser Angebot A-2024-141 vom 14.10.2024.",
    zeilen_kopf=["Bearbeiterin: Ing. Petra Schöllhuber, Durchwahl 15"], schluss=_ANG_SCHLUSS),
    fusszeile=FUSS_LH, stufe="vertraulich", pd="email;telefon;iban", gruppe="angebot-141", dart="aehnlich",
    anm="zweite Fassung mit geändertem Preis und einer zusätzlichen Position; Kennzeichnung „Vertraulich“ passt")

# =============================================================================
# Öffentliches
# =============================================================================
dokb(M + "Pressemitteilung_2024-10.docx", "docx", """
# Pressemitteilung

!! Lindmoser Haustechnik stellt Kindergarten Oberweidach in sechs Wochen von Öl auf Wärmepumpe um

Oberweidach, 08.10.2024. Pünktlich zum Start des Kindergartenjahres heizt der Kindergarten in der Schulgasse ohne Öl. Die Lindmoser Haustechnik GmbH hat während der Sommerschließung den 28 Jahre alten Ölkessel samt Tank ausgebaut und durch eine Luft/Wasser-Wärmepumpe mit 12 Kilowatt Leistung ersetzt.

„Der Zeitplan war sportlich, weil am ersten Kindergartentag alles laufen musste“, sagt Geschäftsführer Gerhard Lindmoser. „Unser Team hat das eine Woche vor dem Termin geschafft.“ Die Gemeinde rechnet damit, dass der Kindergarten künftig rund 4.000 Liter Heizöl pro Jahr einspart. Das entspricht etwa zehn Tonnen Kohlendioxid.

Bürgermeister Leopold Hinterberger zeigte sich bei der Übergabe zufrieden: „Wir wollen bis 2030 alle Gemeindegebäude ohne fossile Brennstoffe heizen. Der Kindergarten war der erste Schritt, die Volksschule folgt.“

## Informationsabend für Hausbesitzer
Wer selbst über einen Heizungstausch nachdenkt, ist am Donnerstag, 17. Oktober 2024, um 19 Uhr in den Pfarrsaal Oberweidach eingeladen. Fachleute des Betriebs erklären, welche Heizung zu welchem Haus passt und welche Förderungen es gibt. Der Eintritt ist frei.

## Über Lindmoser Haustechnik
Der Familienbetrieb wurde 1994 gegründet und beschäftigt heute 16 Mitarbeiterinnen und Mitarbeiter, darunter zwei Lehrlinge. Das Unternehmen plant und baut Heizungen, Bäder, Lüftungs- und Elektroanlagen für Private, Gemeinden und Gewerbe im Raum Wels und Vöcklabruck.

## Rückfragen
Sabine Achleitner, Tel. 07243 555 01-12, presse@lindmoser-haustechnik.example

Fotos zur honorarfreien Verwendung senden wir gern zu. Abdruck frei, Beleg erbeten.
""", autor="S. Achleitner", stufe="oeffentlich", pd="telefon;email")

dokb(M + "Flyer_Heizungscheck_Text.docx", "docx", """
# Ist Ihre Heizung fit für den Winter?

!! Der Lindmoser-Heizungscheck um 89 Euro

Text für den Flyer, Format DIN lang, sechs Seiten, Auflage 4.000 Stück, Verteilung über die Gemeindezeitung im Oktober.

## Seite 1 (Titel)
Ist Ihre Heizung fit für den Winter? Der Heizungscheck vom Fachbetrieb aus Oberweidach.

## Seite 2
Eine Heizung, die nie gewartet wird, verbraucht bis zu 15 Prozent mehr. Und sie fällt gern dann aus, wenn es draußen am kältesten ist. Unser Check dauert eine Stunde und zeigt, wo Ihre Anlage steht.

## Seite 3: Das prüfen wir
Brenner oder Verdichter, Abgaswerte, Wasserdruck und Ausdehnungsgefäß
Einstellung der Regelung und der Heizkurve
Umwälzpumpe: Stromfresser oder schon sparsam?
Heizkörperventile und Entlüftung

## Seite 4: Das bekommen Sie
Ein Protokoll mit allen Messwerten
Eine ehrliche Einschätzung, wie lange Ihre Anlage noch hält
Auf Wunsch ein Angebot für den Tausch samt Förderberechnung

## Seite 5: Aktion bis 30. November
Heizungscheck um 89 Euro statt 119 Euro inklusive Anfahrt im Umkreis von 15 Kilometern. Bei Abschluss eines Wartungsvertrages rechnen wir den Check an.

## Seite 6 (Rückseite)
Lindmoser Haustechnik GmbH, Gewerbepark 14, 4633 Oberweidach
Telefon 07243 555 01-0, office@lindmoser-haustechnik.example
Schauraum: Montag bis Donnerstag 8 bis 12 und 13 bis 17 Uhr, Freitag 8 bis 12 Uhr
Notdienst rund um die Uhr für Kunden mit Wartungsvertrag
""", autor="M. Ebner", stufe="oeffentlich", pd="telefon;email")

_AGB = paragrafen(
    "Allgemeine Geschäftsbedingungen der Lindmoser Haustechnik GmbH",
    ["Fassung 01/2024, gültig für alle Angebote, Lieferungen und Leistungen ab 01.01.2024"],
    [("Geltung", [
        "Diese Bedingungen gelten für alle Verträge zwischen der Lindmoser Haustechnik GmbH und ihren Kundinnen und Kunden. Abweichende Bedingungen gelten nur, wenn wir ihnen schriftlich zugestimmt haben.",
        "Für Verbraucher im Sinne des Konsumentenschutzgesetzes gelten diese Bedingungen, soweit sie zwingenden gesetzlichen Bestimmungen nicht widersprechen."]),
     ("Angebote und Kostenvoranschläge", [
        "Unsere Angebote sind 30 Tage gültig. Kostenvoranschläge sind unverbindlich, sofern ihre Richtigkeit nicht ausdrücklich zugesagt wird.",
        "Pläne, Skizzen und Berechnungen bleiben unser geistiges Eigentum und dürfen ohne unsere Zustimmung nicht an Dritte weitergegeben werden."]),
     ("Preise", [
        "Alle Preise verstehen sich in Euro. Gegenüber Verbrauchern nennen wir Preise einschließlich Umsatzsteuer, gegenüber Unternehmern netto.",
        "Leistungen, die im Angebot nicht enthalten sind und zusätzlich beauftragt werden, verrechnen wir nach Aufwand zu den Sätzen unserer jeweils gültigen Preisliste."]),
     ("Ausführung", [
        "Der Kunde sorgt dafür, dass die Arbeitsstelle zugänglich ist und Strom und Wasser kostenlos zur Verfügung stehen.",
        "Stemm-, Maurer-, Maler- und Fliesenlegerarbeiten sind nur enthalten, wenn sie im Angebot ausdrücklich angeführt sind.",
        "Termine sind verbindlich, wenn sie schriftlich als fix bezeichnet wurden. Verzögerungen durch höhere Gewalt oder durch Lieferverzug unserer Vorlieferanten verlängern die Fristen angemessen."]),
     ("Zahlung", [
        "Rechnungen sind binnen 14 Tagen ab Rechnungsdatum ohne Abzug zu bezahlen, sofern nichts anderes vereinbart ist.",
        "Bei Aufträgen über 5.000 Euro sind wir berechtigt, eine Anzahlung von 30 % zu verlangen und Teilrechnungen nach Baufortschritt zu legen.",
        "Bei Zahlungsverzug verrechnen wir Verzugszinsen in gesetzlicher Höhe sowie Mahnspesen von 25 Euro je Mahnung."]),
     ("Eigentumsvorbehalt", [
        "Gelieferte Waren und eingebaute Geräte bleiben bis zur vollständigen Bezahlung unser Eigentum."]),
     ("Gewährleistung", [
        "Die Gewährleistungsfrist beträgt drei Jahre ab Übergabe. Für Geräte gelten darüber hinaus die Garantiebedingungen der Hersteller.",
        "Mängel sind uns unverzüglich anzuzeigen. Wir beheben sie nach unserer Wahl durch Verbesserung oder Austausch.",
        "Keine Gewährleistung besteht für Schäden durch unsachgemäße Bedienung, unterlassene Wartung, Frost, Kalk oder Eingriffe Dritter."]),
     ("Haftung", [
        "Wir haften für Schäden nur bei Vorsatz oder grober Fahrlässigkeit. Das gilt nicht für Personenschäden und nicht gegenüber Verbrauchern, soweit das Gesetz anderes bestimmt."]),
     ("Rücktritt", [
        "Verbraucher können von Verträgen, die außerhalb unserer Geschäftsräume geschlossen wurden, binnen 14 Tagen ohne Angabe von Gründen zurücktreten. Wurde auf Wunsch des Kunden vorher mit der Arbeit begonnen, ist die bis dahin erbrachte Leistung zu bezahlen."]),
     ("Datenschutz", [
        "Wir verarbeiten die Daten unserer Kunden ausschließlich zur Abwicklung der Aufträge und im Rahmen der gesetzlichen Aufbewahrungspflichten. Näheres steht in unserer Datenschutzerklärung, die im Schauraum aufliegt."]),
     ("Gerichtsstand", [
        "Es gilt österreichisches Recht. Gerichtsstand für Unternehmer ist Traunfeld. Für Verbraucher gilt der gesetzliche Gerichtsstand."])],
    ["Lindmoser Haustechnik GmbH, Gewerbepark 14, 4633 Oberweidach, FN 998877 x, Landesgericht Traunfeld"])
dokb(M + "AGB_2024-01.pdf", "pdf", _AGB, pt=10, titel="AGB",
     stufe="oeffentlich", pd="", gruppe="agb", dart="inhaltsgleich", anm="derselbe Text als PDF und als DOCX")
dokb("Vorlagen/AGB_Fassung_01-2024.docx", "docx", _AGB, autor="S. Achleitner",
     stufe="oeffentlich", pd="", gruppe="agb", dart="inhaltsgleich", anm="derselbe Text als PDF und als DOCX")

dokb(M + "Preisliste_Kundendienst_2025.pdf", "pdf", "\n".join(KOPF_LH + [
    "", "# Preisliste Kundendienst 2025", "",
    "Gültig ab 01.01.2025 für Privatkunden. Alle Preise in Euro inklusive 20 % Umsatzsteuer. Diese Liste liegt im Schauraum auf und steht auf unserer Website.", "",
    "## Arbeitszeit und Anfahrt",
    "| Leistung | Einheit | Preis EUR |",
    "| Servicetechniker | Stunde | 114,00 |",
    "| Monteur | Stunde | 97,20 |",
    "| Lehrling ab dem 2. Lehrjahr | Stunde | 51,60 |",
    "| Anfahrt bis 15 km | Fahrt | 34,80 |",
    "| Anfahrt 15 bis 40 km | Fahrt | 55,20 |",
    "| Kleinmaterialpauschale | Einsatz | 11,90 |",
    "",
    "Abgerechnet wird je angefangener Viertelstunde. Für Einsätze von 16 bis 20 Uhr gilt ein Zuschlag von 50 %, nachts sowie an Sonn- und Feiertagen von 100 %.", "",
    "## Wartung zum Fixpreis",
    "| Gerät | Preis EUR | enthalten |",
    "| Gastherme oder Gas-Brennwertgerät | 184,00 | Reinigung, Abgasmessung, Dichtungssatz |",
    "| Ölkessel mit Brenner | 234,00 | Düse, Filter, Abgasmessung |",
    "| Pelletskessel bis 25 kW | 269,00 | Reinigung, Verschleißkontrolle |",
    "| Wärmepumpe Luft/Wasser | 282,00 | Dichtheitskontrolle, Filter, Protokoll |",
    "| Klimagerät, je Innengerät | 109,00 | Filter, Desinfektion, Kondensatablauf |",
    "| Wohnraumlüftung | 172,00 | Filterwechsel inklusive |",
    "| Enthärtungsanlage | 146,00 | ohne Salz |",
    "",
    "Die Fixpreise gelten mit Anfahrt bis 15 km. Kundinnen und Kunden mit Wartungsvertrag erhalten 10 % Nachlass auf die Arbeitszeit bei Störungen.", "",
    "## Heizungscheck",
    "Überprüfung der gesamten Anlage mit Protokoll: 119,00 Euro.", "",
    "Terminvereinbarung: 07243 555 01-0 oder kundendienst@lindmoser-haustechnik.example"]),
    pt=10.5, titel="Preisliste Kundendienst 2025",
    stufe="oeffentlich", pd="telefon;email", gruppe="preisliste-2025", dart="gleich")

# =============================================================================
# Alltägliches Internes
# =============================================================================
_CHECK = [
    "Checkliste Thermenwartung (Gastherme und Gas-Brennwertgerät)",
    "Stand 09/2024, für den Kundendienst. Abhaken am Tablet, Protokoll dem Kunden dalassen.",
    "Vor der Abfahrt",
    "Dichtungssatz passend zum Gerät eingepackt? Typ steht im Kundenakt.",
    "Abgasmessgerät kalibriert, Akku geladen, Drucker hat Papier",
    "Abdeckvlies, Staubsauger, Überschuhe",
    "Beim Kunden",
    "Gerät im Betrieb ansehen: Geräusche, Flammenbild, Wasserdruck notieren",
    "Gas absperren, Gerät stromlos machen",
    "Brenner ausbauen und reinigen, Elektroden prüfen (Abstand 4 mm)",
    "Wärmetauscher reinigen, bei Brennwert den Siphon ausspülen",
    "Dichtungen tauschen, Brennkammer schließen, Dichtheit mit Lecksuchspray prüfen",
    "Ausdehnungsgefäß: Vordruck messen, Sollwert 0,8 bis 1,0 bar",
    "Sicherheitsventil anlüften, Wasserdruck auf 1,5 bar einstellen",
    "Abgasmessung bei Volllast und Kleinlast, Werte ausdrucken",
    "Raumthermostat und Uhrzeit der Regelung kontrollieren",
    "Zum Schluss",
    "Arbeitsplatz sauber verlassen, Verkleidung abwischen",
    "Prüfbuch für den Rauchfangkehrer ausfüllen",
    "Mängel dem Kunden zeigen und im Protokoll festhalten",
    "Unterschrift am Tablet, nächste Wartung in zwölf Monaten vormerken",
]
dokb(O + "Checkliste_Thermenwartung.docx", "docx", "\n".join(_CHECK), autor="L. Reisinger",
     stufe="intern", pd="", gruppe="checkliste-therme", dart="inhaltsgleich", anm="derselbe Text als DOCX und als TXT")
dokb(O + "Kundendienst/checkliste.txt", "txt", "\n".join(_CHECK),
     stufe="intern", pd="", gruppe="checkliste-therme", dart="inhaltsgleich", anm="derselbe Text als DOCX und als TXT")

dokb(O + "Arbeitsanweisungen/AA_09_Legionellen.docx", "docx", """
# Arbeitsanweisung AA-09: Thermische Desinfektion von Warmwasseranlagen

| Geltungsbereich | Zentrale Warmwasserbereitungen in Wohnanlagen und Betrieben mit Wartungsvertrag |
| Verantwortlich | Servicetechniker des Kundendienstes |
| Fassung | 1 vom 02.09.2024 |

## 1. Wann
Einmal jährlich im Zuge der Hauptwartung sowie nach jedem Stillstand der Anlage von mehr als vier Wochen und immer dann, wenn ein Befund über 100 KBE Legionellen je 100 ml vorliegt.

## 2. Vorbereitung
Hausverwaltung mindestens eine Woche vorher verständigen, Aushang im Stiegenhaus: Verbrühungsgefahr am Tag der Desinfektion. Zirkulationspumpe auf Dauerlauf stellen, Zeitprogramm notieren.

## 3. Durchführung
Speicher auf mindestens 70 °C aufheizen und diese Temperatur halten. An jeder Entnahmestelle, beginnend mit der am weitesten entfernten, das Wasser drei Minuten mit mindestens 65 °C laufen lassen. Temperatur an der Entnahmestelle mit dem Einstechfühler messen, nicht schätzen.
Duschschläuche und Perlatoren, die sichtbar verkalkt sind, tauschen und im Bericht vermerken.

## 4. Danach
Speichertemperatur auf 60 °C zurückstellen, Zeitprogramm der Zirkulation wiederherstellen. Rücklauf der Zirkulation muss mindestens 55 °C erreichen; wenn nicht, Strangregulierventile prüfen und im Bericht festhalten.

## 5. Protokoll
Formular F-09 je Anlage: Datum, Speichertemperatur, gemessene Temperatur je Strang, Dauer, Name. Das Protokoll geht mit dem Wartungsbericht an die Hausverwaltung.

## 6. Sicherheit
Hitzefeste Handschuhe tragen. Niemals an Entnahmestellen in Wohnungen arbeiten, wenn Kinder unbeaufsichtigt im Bad sind.
""", kopfzeile="Lindmoser Haustechnik GmbH · Arbeitsanweisung · Nur für den internen Gebrauch", autor="P. Schöllhuber",
     stufe="intern", pd="", anm="Kennzeichnung „Nur für den internen Gebrauch“ passt")

dokb("Lager/Fahrzeuglager_TF-219.xlsx", "xlsx", blaetter=[("TF-219 HS", [
    ["Fahrzeuglager Kundendienstwagen TF-219 HS, Sollbestand und Zählung vom 04.10.2024"],
    [],
    ["Fach", "Artikel", "Einheit", "Soll", "Ist", "auffüllen"],
    ["L1", "Dichtungssatz Gastherme Typ A", "Satz", 6, 4, 2],
    ["L1", "Dichtungssatz Gas-Brennwert Typ C", "Satz", 6, 6, 0],
    ["L2", "Zündelektrode universal", "Stk", 4, 1, 3],
    ["L2", "Ionisationselektrode", "Stk", 4, 3, 1],
    ["L3", "Ausdehnungsgefäß 8 l flach", "Stk", 2, 2, 0],
    ["L3", "Sicherheitsventil 1/2 Zoll, 3 bar", "Stk", 4, 2, 2],
    ["L4", "Umwälzpumpe Hocheffizienz 25-60", "Stk", 2, 1, 1],
    ["L4", "Dreiwege-Umschaltventil mit Motor", "Stk", 2, 2, 0],
    ["R1", "Eckventil 1/2 Zoll", "Stk", 10, 7, 3],
    ["R1", "Flexschlauch 3/8 Zoll, 50 cm", "Stk", 10, 10, 0],
    ["R2", "Thermostatkopf", "Stk", 8, 5, 3],
    ["R2", "Entlüftungsventil 1/8 Zoll", "Stk", 20, 12, 8],
    ["R3", "Öldüse 0,50 / 60° S", "Stk", 4, 4, 0],
    ["R3", "Ölfilter-Einsatz", "Stk", 6, 2, 4],
    ["R4", "Hanf, Dichtpaste, Teflonband", "Set", 2, 2, 0],
    ["R4", "Lecksuchspray 400 ml", "Dose", 3, 1, 2],
    ["Boden", "Abdeckvlies 1 x 10 m", "Rolle", 2, 1, 1],
    [],
    ["Auffüllen aus Halle 3 immer freitags. Fehlendes bei Simon melden, nicht selbst aus den Baustellenregalen nehmen."],
])], autor="L. Reisinger", stufe="intern", pd="")

dokb(O + "Besprechungsnotiz_2024-11-04.txt", "txt", """
Montagsrunde 4.11.2024, 6:45, Schauraum
dabei: Gerhard, Petra, Markus, Sabine, Thomas, Lukas, Admir, Simon, Jannik, Jonas. Erwin fehlt, Nadine kommt erst um acht.

1) Birkenweg: Wohnungsstationen Haus B sind da, Thomas und Simon fangen Mittwoch an. Jonas fährt mit. Die Pumpen aus Norwegen sind endlich gekommen, Markus kontrolliert die Seriennummern wegen dem Rückruf.

2) Kundendienst: Lukas hat diese Woche Bereitschaft, Admir nächste. Jannik fährt die ersten zwei Wochen bei Lukas mit, dann eigene Tour.

3) Halle: Simon will Regal C umbauen, braucht Samstag zwei Leute. Thomas und Admir melden sich.

4) Zeiterfassung: Die App geht, aber drei Leute vergessen das Ausstempeln. Sabine schickt am Freitag die Liste, wer nicht freigibt, kriegt die Diäten später.

5) Weihnachtsfeier 13.12.: Anmeldung bei Nadine bis Ende November.

6) Petra: Unterweisung Leitern noch vor Weihnachten, Termin kommt.

Nächste Runde 11.11.
""", stufe="intern", pd="", anm="enthält nur Namen, keine weiteren Personendaten")

dokb(O + "Bereitschaftsplan_Q1_2025.xlsx", "xlsx", blaetter=[("Q1 2025", [
    ["Bereitschaftsplan 1. Quartal 2025 (Wechsel jeweils Freitag 12:00 Uhr)"],
    [],
    ["KW", "von", "bis", "Bereitschaft", "Vertretung"],
    [1, "27.12.2024", "03.01.2025", "Reisinger", "Hodžić"],
    [2, "03.01.2025", "10.01.2025", "Hodžić", "Haidinger"],
    [3, "10.01.2025", "17.01.2025", "Haidinger", "Kaltenböck"],
    [4, "17.01.2025", "24.01.2025", "Kaltenböck", "Grünbacher"],
    [5, "24.01.2025", "31.01.2025", "Grünbacher", "Reisinger"],
    [6, "31.01.2025", "07.02.2025", "Reisinger", "Hodžić"],
    [7, "07.02.2025", "14.02.2025", "Hodžić", "Haidinger"],
    [8, "14.02.2025", "21.02.2025", "Haidinger", "Kaltenböck"],
    [9, "21.02.2025", "28.02.2025", "Kaltenböck", "Grünbacher"],
    [10, "28.02.2025", "07.03.2025", "Grünbacher", "Oltmanns"],
    [11, "07.03.2025", "14.03.2025", "Oltmanns", "Reisinger"],
    [12, "14.03.2025", "21.03.2025", "Reisinger", "Hodžić"],
    [13, "21.03.2025", "28.03.2025", "Hodžić", "Haidinger"],
    [],
    ["Tausch bis Mittwoch im Büro melden. Oltmanns ab KW 10 im Rad (halbes Jahr im Betrieb)."],
])], autor="P. Schöllhuber", stufe="intern", pd="", anm="enthält nur Namen")

dokb(O + "Einladung_Betriebsausflug.docx", "docx", """
# Betriebsausflug 2025

Liebe Kolleginnen und Kollegen,

nach dem Jahr am Birkenweg haben wir uns das verdient: Am Freitag, 16. Mai 2025, bleibt der Betrieb zu und wir fahren gemeinsam weg. Der Notdienst läuft über die Bereitschaft weiter.

## Programm
7:30 Uhr Abfahrt mit dem Bus vom Gewerbepark
9:30 Uhr Werksführung bei unserem Wärmepumpen-Lieferanten in Salzburg, mit Jause
13:00 Uhr Mittagessen am Wolfgangsee
15:00 Uhr Schifffahrt oder Sommerrodelbahn, je nach Wetter und Mut
19:00 Uhr Rückkunft in Oberweidach, Ausklang beim Gasthof Zur Linde

## Organisatorisches
Der Tag gilt als Arbeitstag, Bus, Essen und Programm zahlt die Firma. Partnerinnen und Partner sind beim Ausklang ab 19 Uhr herzlich willkommen.
Bitte bis 30. April bei Nadine in die Liste eintragen und dazuschreiben, wer vegetarisch isst.
Festes Schuhwerk und Regenjacke mitnehmen.

Wir freuen uns auf einen feinen Tag mit euch.

Gerhard und Petra
""", kopfzeile="Lindmoser Haustechnik GmbH · Personalakt · vertraulich", autor="Nadine",
     stufe="intern", pd="",
     anm="Kennzeichnung passt nicht: Kopfzeile „Personalakt · vertraulich“ aus einer Vorlage übernommen, Inhalt ist eine Einladung")

# =============================================================================
# Gegenproben: ähnlich, aber keine Duplikate
# =============================================================================
_ORTNER_SCHLUSS = ["Zahlungsziel: 21 Tage netto. Bei Zahlung innerhalb von 8 Tagen gewähren wir 3 % Skonto.",
                   "Reklamationen bitte innerhalb von 8 Tagen nach Erhalt der Ware."]
ER = "Buchhaltung/Eingangsrechnungen/2024/"
dokb(ER + "Ortner_Pichl_2024-10.pdf", "pdf", rechnung(
    ORTNER, "61984", "14.10.2024", [
        ("Wohnungsstation für Heizung und Warmwasser, 35 kW, mit Zählerpassstück", 6, "Stk", 598.00),
        ("Unterputz-Verteilerschrank 800 mm, verzinkt", 6, "Stk", 71.50),
        ("Kugelhahn-Set DN 20 für Wohnungsstation", 6, "Set", 42.30),
    ], kundennr="K-20917", zeilen_kopf=["Kommission: Birkenweg Haus B", "Zustellung: 11.10.2024 auf die Baustelle"],
    schluss=_ORTNER_SCHLUSS), fusszeile=ORTNER["fuss"], schrift="serif",
    stufe="vertraulich", pd="email;telefon;iban",
    anm="Gegenprobe Duplikat: gleicher Lieferant und Aufbau wie die Rechnung vom November, andere Positionen")
dokb(ER + "Ortner_Pichl_2024-11.pdf", "pdf", rechnung(
    ORTNER, "62377", "12.11.2024", [
        ("Flachheizkörper Typ 22, 600 x 1200 mm, weiß", 14, "Stk", 112.00),
        ("Flachheizkörper Typ 11, 600 x 600 mm, weiß", 8, "Stk", 54.80),
        ("Handtuchheizkörper 1800 x 600 mm, verchromt", 12, "Stk", 148.00),
        ("Thermostatventil-Set Eckform 1/2 Zoll mit Fühlerkopf", 34, "Set", 21.90),
        ("Heizkörper-Montageset mit Bohrkonsolen", 34, "Set", 6.40),
    ], kundennr="K-20917", zeilen_kopf=["Kommission: Birkenweg Haus C", "Zustellung: 08.11.2024 auf die Baustelle"],
    schluss=_ORTNER_SCHLUSS), fusszeile=ORTNER["fuss"], schrift="serif",
    stufe="vertraulich", pd="email;telefon;iban",
    anm="Gegenprobe Duplikat: gleicher Lieferant und Aufbau wie die Rechnung vom Oktober, andere Positionen")


def _monatsbericht(monat: str, einsaetze: int, wartungen: int, stoerungen: int, nacht: int, reklam: int, quote: str,
                   themen: list[str], offen: list[str]) -> str:
    return "\n".join([
        f"# Monatsbericht Kundendienst {monat}", "",
        "| Kennzahl | Wert |",
        f"| Einsätze gesamt | {einsaetze} |",
        f"| davon Wartungen | {wartungen} |",
        f"| davon Störungen | {stoerungen} |",
        f"| Einsätze in der Bereitschaft (Nacht, Wochenende) | {nacht} |",
        f"| Reklamationen | {reklam} |",
        f"| beim ersten Besuch erledigt | {quote} |",
        "", "## Was aufgefallen ist", *themen, "", "## Offene Punkte", *offen, "",
        "Erstellt von Lukas Reisinger für die Montagsrunde."])


dokb(O + "Kundendienst/Monatsbericht_2024-09.docx", "docx", _monatsbericht(
    "September 2024", 96, 61, 35, 4, 1, "82 %",
    ["Die Wartungssaison ist voll angelaufen, drei Viertel der Thermenkunden sind für Oktober eingeteilt.",
     "Vier Störungen an Wärmepumpen desselben Typs mit Fehler E07, jedes Mal war das Schmutzsieb im Rücklauf zu. Künftig bei jeder Wartung mitreinigen.",
     "Ein Kunde am Lindenplatz hat sich beschwert, weil der Termin zweimal verschoben wurde."],
    ["Abgasmessgerät W-0033 muss im Oktober zur Kalibrierung, Ersatzgerät organisieren.",
     "Dichtungssätze Typ A gehen aus, Bestellung läuft."]),
    kopfzeile="Lindmoser Haustechnik GmbH · Kundendienst", autor="L. Reisinger",
    stufe="intern", pd="", anm="Gegenprobe Duplikat: gleiche Vorlage wie der Bericht vom Oktober, anderer Inhalt")
dokb(O + "Kundendienst/Monatsbericht_2024-10.docx", "docx", _monatsbericht(
    "Oktober 2024", 131, 98, 33, 7, 0, "88 %",
    ["Stärkster Monat des Jahres, an neun Tagen mehr als sechs Wartungen. Jannik fährt seit Mitte des Monats mit und übernimmt ab November die Elektrostörungen.",
     "Erster Frost am 14.10.: fünf Anrufe wegen kalter Heizkörper, viermal war nur Luft in der Anlage.",
     "Das neue Protokoll am Tablet spart pro Wartung etwa zehn Minuten."],
    ["Zwei Ölkessel sind nicht mehr zu reparieren, Angebote für den Tausch sind draußen.",
     "Winterreifen am Kundendienstwagen sind montiert, der Service ist im Dezember fällig."]),
    kopfzeile="Lindmoser Haustechnik GmbH · Kundendienst", autor="L. Reisinger",
    stufe="intern", pd="", anm="Gegenprobe Duplikat: gleiche Vorlage wie der Bericht vom September, anderer Inhalt")

# =============================================================================
# Duplikate
# =============================================================================
# (1) bytegleiche Kopien, zwei davon aus dem ersten Bestand, eine Gruppe mit drei Dateien
kopie(ABL + "Mietvertrag Halle 3 - Kopie.pdf", "korpus/Verträge/Mietvertrag_Lager_Halle3.pdf", "mietvertrag-halle3",
      "bytegleiche Kopie aus dem ersten Bestand")
kopie(O + "Arbeitsanweisungen/AA-07 Dichtheitsprüfung.docx", "korpus/Organisation/Arbeitsanweisungen/AA_07.docx", "aa-07",
      "bytegleiche Kopie aus dem ersten Bestand")
kopie(K + "Preisliste_Kundendienst_2025.pdf", "korpus_bericht/" + M + "Preisliste_Kundendienst_2025.pdf", "preisliste-2025")
kopie(ABL + "Preisliste (2).pdf", "korpus_bericht/" + M + "Preisliste_Kundendienst_2025.pdf", "preisliste-2025")
kopie(P + "Reisinger_Lukas/Abrechnung_09.pdf", "korpus_bericht/" + PL + "Lohnzettel_Reisinger_2024-09.pdf",
      "lohnzettel-reisinger")

# (3) Scan eines Dokuments aus dem ersten Bestand, das dort als Text-PDF liegt
_ze = alt("Buchhaltung/Mahnwesen/Zahlungserinnerung.pdf")
dokb("Scans/scan_20240910_0004.pdf", "scan", _ze["text"], fusszeile=_ze["fusszeile"],
     stempel="KOPIE|abgeschickt 09.09.2024", stempel_pos=(0.58, 0.84), nn=True,
     stufe="vertraulich", pd="email;telefon;iban", gruppe="zahlungserinnerung-holzinger", dart="aehnlich",
     anm="Scan der Zahlungserinnerung, die im ersten Bestand als Text-PDF liegt")
GRUPPEN_ALT["korpus/Buchhaltung/Mahnwesen/Zahlungserinnerung.pdf"] = ("zahlungserinnerung-holzinger", "aehnlich")
