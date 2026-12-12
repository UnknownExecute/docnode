"""Personal: Dienstverträge, Zeugnisse, Schulungen, Zeiterfassung, Lohn, Bewerbungen,
Betriebsvereinbarungen, Mitarbeiterhandbuch und Lehrlinge der Achleitner Metallbau GmbH.

Alle Personen, Nummern, Anschriften und Beträge sind frei erfunden.
"""
from .basis import AM, EMPF, FUSS_AM, KOPF_AM, SCHLUSS_VERTRAG, absender, brief, dok, eur

P = "Personal/"
DV = P + "Dienstverträge/"
ZG = P + "Zeugnisse/"
SCH = P + "Schulungen/"
ZEIT = P + "Zeiterfassung/"
LOHN = P + "Lohn/"
BEW = P + "Bewerbungen/"
BVO = P + "Betriebsvereinbarungen/"
LEHR = P + "Lehrlinge/"

KOPF = "\n".join(KOPF_AM)


def paragrafen(titel: str, vorspann: list[str], teile: list[tuple[str, list[str]]], schluss: list[str]) -> str:
    """Setzt einen Vertrag aus nummerierten Paragrafen zusammen."""
    z = [f"# {titel}", ""] + vorspann + [""]
    for nr, (ueberschrift, absaetze) in enumerate(teile, 1):
        z.append(f"## § {nr} {ueberschrift}")
        for i, a in enumerate(absaetze, 1):
            z.append(f"({i}) {a}" if len(absaetze) > 1 else a)
            z.append("")
    z += schluss
    return "\n".join(z)


def unterschriften(ort_datum: str, links: str, rechts: str) -> list[str]:
    return ["", ort_datum, "", "", "______________________________          ______________________________",
            f"{links}          {rechts}"]


# ---------------------------------------------------------------------------
# Dienstverträge (Serie: gleicher Aufbau, andere Person und andere Einzelheiten)
# ---------------------------------------------------------------------------
DG = "Achleitner Metallbau GmbH, Industriestraße 8, 8472 Sankt Veit am Forst, FN 912345 k (im Folgenden: Dienstgeberin)"


def dienstvertrag(titel, person, beginn, taetigkeit, entgelt, arbeitszeit, besonderes, datum, name,
                  urlaub="Der Urlaubsanspruch richtet sich nach dem Urlaubsgesetz und beträgt 25 Arbeitstage je Dienstjahr.",
                  kuendigung="Das Dienstverhältnis kann von beiden Seiten unter Einhaltung der gesetzlichen und kollektivvertraglichen Fristen gelöst werden. Als Kündigungstermine gelten der 15. und der Letzte eines Kalendermonats als vereinbart."):
    teile = [
        ("Beginn des Dienstverhältnisses", beginn),
        ("Verwendung und Dienstort", taetigkeit),
        ("Einstufung und Entgelt", entgelt),
        ("Arbeitszeit", arbeitszeit),
        ("Urlaub und Dienstverhinderung", [
            urlaub + " Der Zeitpunkt des Urlaubsantritts ist rechtzeitig, mindestens aber drei Wochen im Voraus, mit der oder dem Vorgesetzten zu vereinbaren. Der Betriebsurlaub zum Jahreswechsel ist einzurechnen.",
            "Jede Dienstverhinderung ist am ersten Tag vor Arbeitsbeginn telefonisch im Personalbüro (Frau Stradner, Durchwahl 14) zu melden. Bei Krankheit ist ab dem ersten Tag eine Bestätigung der Ärztin oder des Arztes vorzulegen.",
        ]),
    ] + besonderes + [
        ("Verschwiegenheit", [
            "Über alle Geschäfts- und Betriebsgeheimnisse, insbesondere Kalkulationen, Angebotspreise, Konstruktionsunterlagen und Kundendaten, ist während und nach dem Dienstverhältnis Stillschweigen zu bewahren. Unterlagen und Datenträger sind bei Beendigung unaufgefordert zurückzustellen.",
        ]),
        ("Betriebliche Vorsorge", [
            "Die Dienstgeberin leistet die Beiträge nach dem Betrieblichen Mitarbeiter- und Selbständigenvorsorgegesetz an die Steirische Vorsorgekasse AG (erfundene Kasse, Leitzahl 71990).",
        ]),
        ("Beendigung", [kuendigung]),
        ("Schlussbestimmungen", SCHLUSS_VERTRAG[:2] + [
            "Es gilt österreichisches Recht. Auf das Dienstverhältnis sind der genannte Kollektivvertrag und die Betriebsvereinbarungen der Dienstgeberin in der jeweils gültigen Fassung anzuwenden. Sie liegen im Personalbüro und im Aufenthaltsraum der Werkstatt zur Einsicht auf.",
        ]),
    ]
    return paragrafen(titel, ["zwischen", DG, "und", person], teile,
                      unterschriften(datum, "Achleitner Metallbau GmbH", name))


AZ_WERKSTATT = [
    "Die wöchentliche Normalarbeitszeit beträgt 38,5 Stunden. Sie ist in der Werkstatt verteilt auf Montag bis Donnerstag von 6:30 bis 15:30 Uhr (45 Minuten unbezahlte Pause) und Freitag von 6:30 bis 12:00 Uhr.",
    "Überstunden werden nur vergütet, wenn sie von der Werkstattleitung oder der Projektleitung angeordnet oder nachträglich genehmigt wurden. Sie werden nach Wahl des Dienstnehmers ausbezahlt oder durch Zeitausgleich abgegolten.",
]
AZ_MONTAGE = [
    "Die wöchentliche Normalarbeitszeit beträgt 38,5 Stunden. Auf Montage richtet sich die Lage der Arbeitszeit nach der Baustelle; in der Regel Montag bis Donnerstag 8,5 Stunden und Freitag 4,5 Stunden. Die Fahrt vom Betrieb zur Baustelle im Partiewagen gilt als Arbeitszeit.",
    "Überstunden werden nur vergütet, wenn sie von der Projektleitung angeordnet oder am Wochenbericht bestätigt wurden. Sie werden nach Wahl des Dienstnehmers ausbezahlt oder durch Zeitausgleich abgegolten.",
]

dok(DV + "Dienstvertrag_Hodzic_Elvir.pdf", "pdf", dienstvertrag(
    "Dienstvertrag",
    "Herrn Elvir Hodžić, geboren am 03.02.1978, wohnhaft Auenweg 14, 8472 Sankt Veit am Forst (im Folgenden: Dienstnehmer)",
    ["Der Dienstnehmer steht seit 02.05.2006 im Betrieb. Mit Wirkung vom 01.01.2022 wird er zum Werkstattleiter bestellt und in das Angestelltenverhältnis übernommen. Dieser Vertrag ersetzt den Arbeitsvertrag vom 24.04.2006; sämtliche Vordienstzeiten im Betrieb bleiben angerechnet."],
    ["Der Dienstnehmer leitet die Werkstatt in der Industriestraße 8 mit Zuschnitt, Zusammenbau, Schweißerei und Endkontrolle. Er teilt die Arbeit ein, führt die 16 Beschäftigten der Werkstatt, ist für die Einhaltung der Termine laut Arbeitsvorbereitung verantwortlich und vertritt den technischen Leiter in dessen Abwesenheit bei der werkseigenen Produktionskontrolle nach EN 1090.",
     "Dienstort ist Sankt Veit am Forst. Ein vorübergehender Einsatz am Standort Bahnhofstraße 31 ist zulässig."],
    ["Es gilt der Kollektivvertrag für Angestellte im Metallgewerbe. Der Dienstnehmer wird in die Verwendungsgruppe M II (Meister) nach dem 10. Verwendungsgruppenjahr eingestuft.",
     "Das Bruttomonatsgehalt beträgt 4.350,00 EUR und gebührt vierzehnmal jährlich. Mit diesem Gehalt sind bis zu zehn Überstunden im Monat abgegolten (Überstundenpauschale).",
     "Zusätzlich gebührt eine Leitungszulage von 280,00 EUR brutto monatlich, zwölfmal jährlich, solange die Funktion des Werkstattleiters ausgeübt wird."],
    ["Die wöchentliche Normalarbeitszeit beträgt 38,5 Stunden. Der Dienstnehmer richtet seine Arbeitszeit nach dem Betrieb der Werkstatt (Montag bis Donnerstag 6:30 bis 15:30 Uhr, Freitag 6:30 bis 12:00 Uhr) und ist in der Regel eine Viertelstunde vor Schichtbeginn anwesend.",
     "Über die Pauschale hinausgehende Überstunden sind vom technischen Leiter anzuordnen und werden gesondert abgerechnet."],
    [("Befugnisse", [
        "Der Dienstnehmer darf Verbrauchsmaterial und Werkzeug bis zu einem Wert von 1.500,00 EUR netto je Bestellung selbständig über den Einkauf anfordern. Darüber hinaus ist die Freigabe des technischen Leiters nötig.",
        "Er ist berechtigt, in der Werkstatt Weisungen zu erteilen, Urlaube bis zu drei Tagen zu genehmigen und bei Verstößen gegen Sicherheitsvorschriften die Arbeit einzustellen."]),
     ("Fortbildung", [
        "Die Dienstgeberin übernimmt die Kosten der Auffrischung als Schweißaufsicht (Stufe B nach EN ISO 14731) alle drei Jahre sowie der jährlichen Sicherheitsunterweisung für Führungskräfte."])],
    "Sankt Veit am Forst, am 13.12.2021", "Elvir Hodžić",
    urlaub="Der Urlaubsanspruch beträgt 30 Arbeitstage je Dienstjahr, da die Dienstzeit im Betrieb 25 Jahre unter Anrechnung der Vordienstzeiten bei der Vorgängerfirma Schlosserei Achleitner übersteigt.",
    kuendigung="Die Dienstgeberin kann das Dienstverhältnis unter Einhaltung der gesetzlichen Frist von derzeit vier Monaten zum Ende eines Kalendervierteljahres kündigen, der Dienstnehmer mit einer Frist von zwei Monaten zum Monatsletzten."),
    pt=10.0, titel="Dienstvertrag", fusszeile=FUSS_AM)

dok(DV + "Dienstvertrag_Gschier_Anton_Neufassung.pdf", "scan", dienstvertrag(
    "Dienstvertrag (Neufassung)",
    "Herrn Anton Gschier, geboren am 17.08.1975, wohnhaft Kirchberg 3, 8474 Oberhaag im Forst (im Folgenden: Dienstnehmer)",
    ["Der Dienstnehmer ist am 04.10.1999 als Schlosser in den Betrieb eingetreten. Mit Wirkung vom 01.03.2022 wird er zum Obermonteur bestellt. Diese Neufassung ersetzt den Arbeitsvertrag vom 27.09.1999 samt Nachträgen. Der Stichtag 04.10.1999 bleibt für alle dienstzeitabhängigen Ansprüche maßgeblich."],
    ["Der Dienstnehmer führt als Obermonteur die Montagepartie 1. Er ist auf der Baustelle erster Ansprechpartner der Bauleitung, verantwortlich für das Montagetagebuch, die Wochenberichte seiner Partie, die tägliche Sicherheitseinweisung und das Anschlagen der Lasten beim Kranhub.",
     "Dienstort sind der Betrieb in Sankt Veit am Forst und die wechselnden Baustellen der Dienstgeberin im In- und Ausland."],
    ["Es gilt der Kollektivvertrag für Arbeiter im eisen- und metallverarbeitenden Gewerbe. Der Dienstnehmer wird in die Lohngruppe 1 (Spitzenfacharbeiter) eingestuft.",
     "Der Stundenlohn beträgt 21,80 EUR brutto. Dazu gebührt für jede auf Montage geleistete Stunde eine Partieführerzulage von 1,95 EUR brutto.",
     "Taggelder, Nächtigungsgelder und die Montagezulage gebühren nach dem Kollektivvertrag und der betrieblichen Reise- und Montagerichtlinie."],
    AZ_MONTAGE,
    [("Fahrzeug", [
        "Dem Dienstnehmer wird der Partiewagen mit dem Kennzeichen MF 555 AM 3 zugewiesen. Er darf ihn für die Fahrt zwischen Wohnort und Betrieb oder Baustelle verwenden. Sonstige Privatfahrten sind nicht gestattet.",
        "Der Dienstnehmer führt das Fahrtenbuch, kontrolliert vor Fahrtantritt die Ladungssicherung und meldet Schäden noch am selben Tag."]),
     ("Jubiläumsgeld", [
        "Nach 25 Dienstjahren gebührt ein Jubiläumsgeld in Höhe eines Monatslohns, nach 35 Dienstjahren in Höhe von zwei Monatslöhnen. Der Anspruch entsteht mit dem Monat, in den der Stichtag fällt."])],
    "Sankt Veit am Forst, am 21.02.2022", "Anton Gschier",
    urlaub="Der Urlaubsanspruch beträgt 30 Arbeitstage je Dienstjahr."),
    schrift="serif", stempel="PERSONALAKT|Kopie|abgelegt 22.02.2022", stempel_pos=(0.55, 0.05))

dok(DV + "scan_0412.pdf", "scan", dienstvertrag(
    "Dienstvertrag",
    "Herrn Bogdan Ilić, geboren am 29.11.1986, wohnhaft Bahnhofstraße 44/6, 8472 Sankt Veit am Forst (im Folgenden: Dienstnehmer)",
    ["Das Dienstverhältnis beginnt am 01.03.2019 und wird auf unbestimmte Zeit abgeschlossen. Der erste Monat gilt als Probemonat, in dem das Dienstverhältnis von beiden Seiten jederzeit gelöst werden kann."],
    ["Der Dienstnehmer wird als Schweißer in der Werkstatt aufgenommen. Er schweißt tragende Bauteile nach Schweißanweisung in den Verfahren 135 (MAG) und 141 (WIG) und heftet und richtet nach Zeichnung.",
     "Dienstort ist Sankt Veit am Forst. Ein Einsatz auf Baustellen für Montageschweißungen ist nach Bedarf zulässig."],
    ["Es gilt der Kollektivvertrag für Arbeiter im eisen- und metallverarbeitenden Gewerbe. Der Dienstnehmer wird in die Lohngruppe 2 (qualifizierter Facharbeiter) eingestuft.",
     "Der Stundenlohn beträgt 19,40 EUR brutto. Darin ist eine freiwillige Überzahlung enthalten, die auf künftige Erhöhungen des Kollektivvertrags nicht angerechnet wird.",
     "Für Arbeiten mit gültiger Schweißerprüfung nach EN ISO 9606-1 gebührt eine Schweißerzulage von 0,85 EUR je Stunde. Sie entfällt, solange keine gültige Prüfbescheinigung vorliegt."],
    AZ_WERKSTATT,
    [("Schweißerprüfungen", [
        "Die Dienstgeberin trägt die Kosten der Verlängerungs- und Wiederholungsprüfungen. Der Dienstnehmer achtet selbst auf die Halbjahresbestätigung durch die Schweißaufsicht und legt sein Prüfbuch auf Verlangen vor."]),
     ("Schutzausrüstung", [
        "Der Dienstnehmer erhält einen Automatik-Schweißhelm mit Frischluftgebläse, Schweißerhandschuhe, Lederschürze und schwer entflammbare Arbeitskleidung. Die Benutzung ist verpflichtend."])],
    "Sankt Veit am Forst, am 18.02.2019", "Bogdan Ilić"),
    nn=True)

dok(DV + "Dienstvertrag_Zmugg_Sandra.docx", "docx", dienstvertrag(
    "Dienstvertrag",
    "Frau Sandra Zmugg, geboren am 11.06.1990, wohnhaft Lindenallee 27, 8470 Murfeld (im Folgenden: Dienstnehmerin)",
    ["Das Dienstverhältnis beginnt am 01.09.2020 und wird auf unbestimmte Zeit abgeschlossen. Der erste Monat gilt als Probemonat."],
    ["Die Dienstnehmerin wird als Qualitätsmanagerin aufgenommen. Sie pflegt das Managementsystem nach ISO 9001, bereitet die Überwachungsaudits nach EN 1090 und ISO 9001 vor, führt interne Audits durch, verwaltet Prüfmittel und Reklamationen und berichtet unmittelbar an die Geschäftsführung.",
     "Dienstort ist Sankt Veit am Forst."],
    ["Es gilt der Kollektivvertrag für Angestellte im Metallgewerbe. Die Dienstnehmerin wird in die Verwendungsgruppe IV nach dem 4. Verwendungsgruppenjahr eingestuft.",
     "Das Bruttomonatsgehalt beträgt 3.480,00 EUR und gebührt vierzehnmal jährlich.",
     "Für die Funktion als Sicherheitsvertrauensperson gebührt keine gesonderte Vergütung; die dafür nötige Zeit gilt als Arbeitszeit."],
    ["Die wöchentliche Normalarbeitszeit beträgt 38,5 Stunden. Es gilt die Betriebsvereinbarung über die gleitende Arbeitszeit in der jeweils gültigen Fassung.",
     "Mehr- und Überstunden werden vorrangig durch Zeitausgleich abgegolten."],
    [("Fortbildung", [
        "Die Dienstgeberin ermöglicht der Dienstnehmerin die Ausbildung zur internen Auditorin und trägt die Kosten von bis zu fünf Fortbildungstagen je Kalenderjahr."])],
    "Sankt Veit am Forst, am 17.08.2020", "Sandra Zmugg",
    kuendigung="Die Dienstgeberin kann das Dienstverhältnis unter Einhaltung der gesetzlichen Fristen zum 15. oder Letzten eines Kalendermonats kündigen, die Dienstnehmerin mit einer Frist von einem Monat zum Monatsletzten."),
    autor="M. Stradner", titel="Dienstvertrag", fusszeile=FUSS_AM)

dok(DV + "Dokument3.docx", "docx", dienstvertrag(
    "Dienstvertrag (Teilzeit)",
    "Frau Roswitha Temmel, geboren am 05.01.1971, wohnhaft Am Sonnenhang 9, 8472 Sankt Veit am Forst (im Folgenden: Dienstnehmerin)",
    ["Das Dienstverhältnis hat am 15.04.2013 begonnen. Mit Wirkung vom 01.02.2023 wird das Ausmaß der Arbeitszeit auf Wunsch der Dienstnehmerin von 38,5 auf 25 Wochenstunden herabgesetzt. Dieser Vertrag ersetzt den Dienstvertrag vom 08.04.2013."],
    ["Die Dienstnehmerin ist im Sekretariat und am Empfang tätig. Sie betreut die Telefonzentrale, den Posteingang und Postausgang, die Besprechungsräume, die Reisebuchungen und die Ablage der Geschäftsführung.",
     "Dienstort ist Sankt Veit am Forst."],
    ["Es gilt der Kollektivvertrag für Angestellte im Metallgewerbe. Die Dienstnehmerin ist in die Verwendungsgruppe II nach dem 10. Verwendungsgruppenjahr eingestuft.",
     "Das Bruttomonatsgehalt beträgt für 25 Wochenstunden 1.890,00 EUR und gebührt vierzehnmal jährlich."],
    ["Die wöchentliche Arbeitszeit beträgt 25 Stunden, verteilt auf Montag bis Freitag von 7:30 bis 12:30 Uhr.",
     "Mehrarbeit bis zur kollektivvertraglichen Normalarbeitszeit wird mit einem Zuschlag von 25 Prozent vergütet, sofern sie nicht innerhalb des Kalendervierteljahres durch Zeitausgleich im Verhältnis 1:1 ausgeglichen wird."],
    [("Rückkehr zur Vollzeit", [
        "Die Dienstnehmerin kann mit einer Vorankündigung von drei Monaten die Rückkehr zu einer höheren Stundenzahl verlangen, sofern der Arbeitsanfall im Sekretariat dies zulässt. Ein Rechtsanspruch auf Vollzeit besteht nicht."])],
    "Sankt Veit am Forst, am 16.01.2023", "Roswitha Temmel",
    urlaub="Der Urlaubsanspruch beträgt fünf Wochen je Dienstjahr, das sind bei fünf Arbeitstagen je Woche 25 Arbeitstage."),
    autor="M. Stradner", titel="", nn=True)

# Entwurf und Endfassung desselben Vertrags
_LESJAK_PERSON = "Frau Dipl.-Ing. Katrin Lesjak, geboren am 22.09.1988, wohnhaft Grabenstraße 61/12, 8010 Graz (im Folgenden: Dienstnehmerin)"
_LESJAK_TAET = [
    "Die Dienstnehmerin wird als Projektleiterin Stahlbau aufgenommen. Sie wickelt Aufträge von der Übergabe aus dem Vertrieb bis zur Schlussrechnung ab, führt die Baubesprechungen, verantwortet Termine, Kosten und Nachträge ihrer Projekte und stimmt die statische Bearbeitung mit den externen Büros ab.",
    "Dienstort ist Sankt Veit am Forst. Die Tätigkeit ist mit regelmäßigen Baustellenbesuchen verbunden."]
_LESJAK_AZ = [
    "Die wöchentliche Normalarbeitszeit beträgt 38,5 Stunden. Es gilt die Betriebsvereinbarung über die gleitende Arbeitszeit.",
    "Die Dienstnehmerin führt Aufzeichnungen über ihre Arbeitszeit im elektronischen Zeiterfassungssystem, auch an Tagen mit Baustellenbesuchen."]

dok(DV + "Dienstvertrag_Lesjak_ENTWURF_v2.docx", "docx", dienstvertrag(
    "Dienstvertrag – ENTWURF (Stand 09.11.2022)",
    _LESJAK_PERSON,
    ["Das Dienstverhältnis beginnt am 01.02.2023 und wird auf unbestimmte Zeit abgeschlossen. Der erste Monat gilt als Probemonat."],
    _LESJAK_TAET,
    ["Es gilt der Kollektivvertrag für Angestellte im Metallgewerbe. Die Dienstnehmerin wird in die Verwendungsgruppe V nach dem 2. Verwendungsgruppenjahr eingestuft.",
     "Das Bruttomonatsgehalt beträgt 4.650,00 EUR und gebührt vierzehnmal jährlich. Mit diesem Gehalt sind sämtliche Mehr- und Überstunden abgegolten (All-in). [Anm. SAR: Deckungsprüfung jährlich im Jänner, bitte Satz ergänzen.]",
     "[OFFEN: Dienstwagen ja/nein? Frau Lesjak wünscht Privatnutzung, GA will Poolfahrzeug. Klären bis 18.11.]"],
    _LESJAK_AZ,
    [("Konkurrenzklausel", [
        "Die Dienstnehmerin verpflichtet sich, für die Dauer von zwölf Monaten nach Beendigung des Dienstverhältnisses im Bundesland Steiermark weder selbständig noch unselbständig für ein Unternehmen des Stahl- und Metallbaus tätig zu werden. [Anm. Dr. Sattler: zwölf Monate sind zulässig, Bundesland ist aber weit gefasst. Vorschlag: sechs Monate.]"])],
    "Sankt Veit am Forst, am ____________", "Dipl.-Ing. Katrin Lesjak"),
    autor="S. Achleitner-Roth", titel="Dienstvertrag Entwurf", kopfzeile="ENTWURF – nicht unterschrieben – vertraulich")

dok(DV + "Dienstvertrag_Lesjak_Katrin.pdf", "pdf", dienstvertrag(
    "Dienstvertrag",
    _LESJAK_PERSON,
    ["Das Dienstverhältnis beginnt am 01.02.2023 und wird auf unbestimmte Zeit abgeschlossen. Der erste Monat gilt als Probemonat."],
    _LESJAK_TAET,
    ["Es gilt der Kollektivvertrag für Angestellte im Metallgewerbe. Die Dienstnehmerin wird in die Verwendungsgruppe V nach dem 2. Verwendungsgruppenjahr eingestuft.",
     "Das Bruttomonatsgehalt beträgt 4.800,00 EUR und gebührt vierzehnmal jährlich. Mit diesem Gehalt sind sämtliche Mehr- und Überstunden abgegolten (All-in). Die Dienstgeberin prüft jeweils im Jänner anhand der Zeitaufzeichnungen, ob das Gehalt die tatsächlich geleisteten Stunden deckt, und zahlt einen Fehlbetrag nach.",
     "Der Dienstnehmerin wird ein Dienstwagen der unteren Mittelklasse (Anschaffungswert bis 38.000,00 EUR brutto) auch zur privaten Nutzung überlassen. Der Sachbezug wird nach den gesetzlichen Bestimmungen abgerechnet. Treibstoff für Privatfahrten im Ausland trägt die Dienstnehmerin selbst."],
    _LESJAK_AZ,
    [("Konkurrenzklausel", [
        "Die Dienstnehmerin verpflichtet sich, für die Dauer von sechs Monaten nach Beendigung des Dienstverhältnisses in den Bezirken Murfeld und Graz-Umgebung weder selbständig noch unselbständig für ein Unternehmen des Stahl- und Metallbaus tätig zu werden. Die Klausel gilt nicht, wenn die Dienstgeberin kündigt, ohne dass die Dienstnehmerin dazu schuldhaft Anlass gegeben hat."])],
    "Sankt Veit am Forst, am 28.11.2022", "Dipl.-Ing. Katrin Lesjak"),
    pt=10.0, titel="Dienstvertrag", fusszeile=FUSS_AM)

dok(DV + "Zusatzvereinbarung_Homeoffice_Poelzl.docx", "docx", """
# Zusatzvereinbarung zum Dienstvertrag vom 14.05.2018

zwischen Achleitner Metallbau GmbH (Dienstgeberin) und Herrn Dominik Pölzl, geboren am 30.03.1992, wohnhaft Schulgasse 2, 8473 Weitenbach (Dienstnehmer)

## 1. Gegenstand
Der Dienstnehmer ist für IT und Arbeitsvorbereitung zuständig. Ab 01.03.2024 erbringt er seine Arbeitsleistung an zwei festen Tagen je Woche, nämlich Dienstag und Donnerstag, im Homeoffice an seiner Wohnadresse. An den übrigen Tagen arbeitet er im Betrieb.

## 2. Erreichbarkeit
An Homeoffice-Tagen ist der Dienstnehmer von 8:00 bis 12:00 Uhr und von 13:00 bis 15:30 Uhr telefonisch und über den Fernzugang erreichbar. Fällt der Server, die Zeiterfassung oder die Steuerung der Brennschneidanlage aus, kommt er auf Abruf innerhalb von 60 Minuten in den Betrieb.

## 3. Arbeitsmittel
Die Dienstgeberin stellt ein Notebook mit Dockingstation, zwei Bildschirme, ein Mobiltelefon und den verschlüsselten Fernzugang (VPN) zur Verfügung. Private Geräte dürfen für betriebliche Daten nicht verwendet werden. Ausdrucke mit Personen- oder Kalkulationsdaten sind zu Hause nicht zulässig.

## 4. Kostenersatz
Der Dienstnehmer erhält eine Homeoffice-Pauschale von 3,00 EUR je Homeoffice-Tag, höchstens für 100 Tage im Kalenderjahr. Damit sind Strom, Heizung und Internet abgegolten.

## 5. Arbeitszeit und Unfallversicherung
Die Betriebsvereinbarung über die gleitende Arbeitszeit gilt auch im Homeoffice. Die Zeit wird über die Weboberfläche der Zeiterfassung gebucht. Der Dienstnehmer wurde darüber informiert, dass der Schutz der Unfallversicherung im Homeoffice nur für Tätigkeiten gilt, die mit der Arbeit zusammenhängen.

## 6. Dauer und Widerruf
Die Vereinbarung gilt zunächst bis 28.02.2025 und verlängert sich um jeweils ein Jahr, wenn sie nicht von einer Seite mit einer Frist von einem Monat zum Monatsletzten widerrufen wird. Aus wichtigem Grund, insbesondere bei längerem Ausfall von Herrn Hodžić oder während der Einführung der neuen Fertigungssoftware, kann die Dienstgeberin die Anwesenheit im Betrieb auch an Homeoffice-Tagen verlangen.

Sankt Veit am Forst, am 19.02.2024

______________________________          ______________________________
Mag. Sabine Achleitner-Roth          Dominik Pölzl
""", autor="M. Stradner", titel="Zusatzvereinbarung")

# Ziel einer umschriebenen Frage (Rückersatz von Ausbildungskosten)
dok(DV + "Vereinbarung_Ausbildungskosten_Kurzmann.pdf", "pdf", KOPF + """

# Vereinbarung über den Rückersatz von Ausbildungskosten

zwischen Achleitner Metallbau GmbH (Dienstgeberin) und Herrn Florian Kurzmann, geboren am 08.05.1995, wohnhaft Dorfstraße 18, 8475 Hartl bei Murfeld (Dienstnehmer)

## 1. Ausbildung
Der Dienstnehmer besucht auf eigenen Wunsch und im Interesse der Dienstgeberin den Lehrgang „Schweißwerkmeister / International Welding Specialist (IWS)“ an der Schweißtechnischen Lehranstalt Graz. Der Lehrgang umfasst 249 Unterrichtseinheiten in vier Blöcken von 13.01.2025 bis 16.05.2025 und schließt mit einer schriftlichen und einer mündlichen Prüfung ab. Die erworbene Qualifikation ist auch bei anderen Unternehmen verwertbar.

## 2. Kosten
Die Dienstgeberin trägt folgende Ausbildungskosten:
| Position | Betrag EUR |
| Lehrgangsgebühr laut Anmeldung vom 02.12.2024 | 5.640,00 |
| Prüfungsgebühr und Diplom | 590,00 |
| Skripten und Normen | 250,00 |
| Summe | 6.480,00 |
Fahrtkosten nach Graz ersetzt die Dienstgeberin nach der Reise- und Montagerichtlinie; sie sind nicht Teil dieser Vereinbarung. Für die Unterrichtstage wird der Dienstnehmer unter Fortzahlung des Lohns freigestellt. Der fortgezahlte Lohn wird nicht rückgefordert.

## 3. Bindung und Rückersatz
Endet das Dienstverhältnis innerhalb von drei Jahren nach dem Abschluss der Ausbildung durch Kündigung des Dienstnehmers, durch unberechtigten Austritt oder durch verschuldete Entlassung, so hat der Dienstnehmer die Ausbildungskosten aliquot zu ersetzen. Der Betrag von 6.480,00 EUR verringert sich für jeden vollen Monat, den das Dienstverhältnis nach dem Abschluss der Ausbildung gedauert hat, um ein Sechsunddreißigstel, das sind 180,00 EUR.

Keine Pflicht zum Rückersatz besteht bei Kündigung durch die Dienstgeberin, bei berechtigtem Austritt, bei einvernehmlicher Auflösung auf Initiative der Dienstgeberin sowie bei Ablauf der drei Jahre.

## 4. Nichtbestehen und Abbruch
Bricht der Dienstnehmer die Ausbildung ohne wichtigen Grund ab, sind die bis dahin angefallenen Ausbildungskosten zur Gänze zu ersetzen. Besteht er die Prüfung nicht, trägt die Dienstgeberin die Gebühr für einen zweiten Antritt.

## 5. Fälligkeit
Ein Rückersatz wird mit dem Ende des Dienstverhältnisses fällig und kann mit offenen Ansprüchen aus der Endabrechnung aufgerechnet werden, soweit das gesetzlich zulässig ist. Auf Ersuchen wird eine Ratenzahlung von bis zu zwölf Monatsraten ohne Zinsen gewährt.

Sankt Veit am Forst, am 09.12.2024

______________________________          ______________________________
Gerhard Achleitner, Geschäftsführer          Florian Kurzmann
""", pt=10.0, fusszeile=FUSS_AM)

dok(DV + "fax_20240628_0915.pdf", "scan", KOPF + """

# Dienstzettel für Ferialpraktikanten

!! Dienstgeberin
Achleitner Metallbau GmbH, Industriestraße 8, 8472 Sankt Veit am Forst

!! Dienstnehmer
Simon Rauch, geboren am 19.02.2007
wohnhaft Mühlweg 6, 8472 Sankt Veit am Forst
Schüler der HTL für Maschinenbau, 3. Jahrgang

!! Dauer
Befristet von 08.07.2024 bis 02.08.2024 (vier Wochen). Das Dienstverhältnis endet durch Zeitablauf, ohne dass es einer Kündigung bedarf.

!! Verwendung
Pflichtpraktikum laut Lehrplan. Mithilfe im Zuschnitt und im Zusammenbau, Entgraten, Bohren, Sägen, Kommissionieren von Kleinteilen. Keine Arbeiten an der Brennschneidanlage, keine Kranbedienung, keine Schweißarbeiten ohne Aufsicht.

!! Entgelt
Laut Kollektivvertrag für Arbeiter im eisen- und metallverarbeitenden Gewerbe, Pflichtpraktikanten: 1.420,00 EUR brutto für den Kalendermonat, aliquot für die Dauer des Praktikums, zuzüglich anteiliger Sonderzahlungen.

!! Arbeitszeit
38,5 Stunden je Woche, Montag bis Donnerstag 6:30 bis 15:30 Uhr, Freitag 6:30 bis 12:00 Uhr. Keine Überstunden.

!! Betreuer
Elvir Hodžić, Werkstattleiter. Sicherheitsunterweisung am ersten Tag durch Sandra Zmugg.

!! Sonstiges
Sicherheitsschuhe S3 sind selbst mitzubringen, Arbeitskleidung, Gehörschutz und Schutzbrille werden gestellt. Die Praktikumsbestätigung für die Schule stellt das Personalbüro am letzten Tag aus.

Sankt Veit am Forst, am 27.06.2024

Monika Stradner, Personalbüro

Zur Kenntnis genommen (Erziehungsberechtigte): ______________________
Bitte unterschrieben per Fax an 03453 555 40-9 retour.
""", guete="fax", nn=True)

dok(DV + "Aufloesungsvereinbarung_Schantl.pdf", "pdf", KOPF + """

# Einvernehmliche Auflösung des Dienstverhältnisses

zwischen Achleitner Metallbau GmbH (Dienstgeberin) und Frau Manuela Schantl, geboren am 14.12.1993, wohnhaft Hauptplatz 11/3, 8470 Murfeld (Dienstnehmerin)

1. Das seit 01.10.2017 bestehende Dienstverhältnis wird auf Wunsch der Dienstnehmerin im beiderseitigen Einvernehmen mit Ablauf des 31.08.2023 aufgelöst. Die Dienstnehmerin übersiedelt aus familiären Gründen nach Oberösterreich.

2. Die Dienstnehmerin verbraucht von 16.08.2023 bis 31.08.2023 ihren restlichen Urlaub von elf Arbeitstagen. Ein darüber hinausgehender Urlaubsanspruch besteht nicht; eine Urlaubsersatzleistung fällt daher nicht an.

3. Das Zeitguthaben aus der Gleitzeit von 14,5 Stunden wird mit der Endabrechnung im Verhältnis 1:1 ausbezahlt.

4. Die Sonderzahlungen werden aliquot bis zum Auflösungstag abgerechnet. Die Abfertigung richtet sich nach dem System der betrieblichen Vorsorge; die Dienstnehmerin kann über ihr Guthaben bei der Vorsorgekasse nach den gesetzlichen Bestimmungen verfügen.

5. Die Dienstnehmerin übergibt bis 14.08.2023 ihre Agenden im Sekretariat geordnet an Frau Roswitha Temmel und gibt Schlüssel (Nr. 17 und Nr. 23), Zutrittskarte und Diensthandy im Personalbüro ab.

6. Die Dienstgeberin stellt ein qualifiziertes Dienstzeugnis aus.

7. Mit der Erfüllung dieser Vereinbarung sind sämtliche wechselseitigen Ansprüche aus dem Dienstverhältnis bereinigt und verglichen. Die Dienstnehmerin wurde darauf hingewiesen, dass sie sich vor der Unterfertigung bei der Arbeiterkammer beraten lassen kann, und hat darauf verzichtet.

Sankt Veit am Forst, am 20.07.2023

______________________________          ______________________________
Mag. Sabine Achleitner-Roth          Manuela Schantl
""", pt=10.5, fusszeile=FUSS_AM)

dok(DV + "Kuendigung_Niederl_2024-08-26.pdf", "scan", """
Christoph Niederl
Feldweg 12
8474 Oberhaag im Forst

Achleitner Metallbau GmbH
z. Hd. Herrn Gerhard Achleitner
Industriestraße 8
8472 Sankt Veit am Forst

>> Oberhaag, 26.08.2024

!! Kündigung meines Dienstverhältnisses

Sehr geehrter Herr Achleitner,

hiermit kündige ich mein Dienstverhältnis als Monteur unter Einhaltung der Kündigungsfrist zum 30.09.2024.

Die Entscheidung ist mir nach sechs Jahren nicht leicht gefallen. Ich habe ein Angebot als Hausschlosser bei einem Betrieb in meiner Wohngemeinde angenommen, weil ich wegen der Kinder nicht mehr auf Montage auswärts übernachten möchte. Mit dem Betrieb oder den Kollegen hat das nichts zu tun.

Meinen restlichen Urlaub würde ich gern, soweit es die Baustellen zulassen, noch im September verbrauchen. Was übrig bleibt, bitte ich auszuzahlen. Mein Werkzeug, die Absturzsicherung und den Schlüssel für den Partiewagen gebe ich am letzten Arbeitstag beim Toni Gschier ab.

Ich ersuche um Ausstellung eines Dienstzeugnisses und um eine schriftliche Bestätigung dieser Kündigung.

Danke für die gute Zeit.

Mit freundlichen Grüßen

Christoph Niederl
""", schrift="serif", stempel="EINGELANGT|26. Aug. 2024|Personalbüro", stempel_pos=(0.55, 0.78))

# ---------------------------------------------------------------------------
# Zeugnisse
# ---------------------------------------------------------------------------
dok(ZG + "Dienstzeugnis_Niederl_Christoph.pdf", "pdf", KOPF + """

# Dienstzeugnis

Herr Christoph Niederl, geboren am 06.07.1991, war vom 03.09.2018 bis 30.09.2024 in unserem Unternehmen als Monteur beschäftigt.

Die Achleitner Metallbau GmbH ist ein Stahl- und Metallbaubetrieb mit rund 48 Beschäftigten. Wir fertigen und montieren Stahltragwerke, Stiegen, Geländer, Balkone und Fassaden für gewerbliche und öffentliche Auftraggeber in der Steiermark und den angrenzenden Bundesländern.

Herr Niederl gehörte der Montagepartie 1 an. Zu seinen Aufgaben zählten:
- Montage von Stahltragwerken, Stiegenanlagen, Balkonen und Geländern nach Montageplan
- Verschrauben von Anschlüssen mit vorgespannten Garnituren einschließlich Dokumentation der Anziehmomente
- Setzen von Verbundankern und Schwerlastdübeln
- Bedienen von Hubarbeitsbühnen und Teleskopstaplern
- Einweisen des Krans und Anschlagen von Lasten
- Aufmaß und kleinere Anpassungsarbeiten vor Ort

Herr Niederl hat die ihm übertragenen Arbeiten stets sorgfältig, selbständig und zu unserer vollsten Zufriedenheit ausgeführt. Er verfügt über ein sehr gutes handwerkliches Können und hat sich auch unter Termindruck und bei schwierigen Verhältnissen auf der Baustelle als umsichtig und verlässlich erwiesen. Die Vorschriften zur Arbeitssicherheit hat er vorbildlich eingehalten.

Sein Verhalten gegenüber Vorgesetzten, Kollegen und den Vertretern unserer Auftraggeber war jederzeit einwandfrei. In der Partie war er wegen seiner ruhigen und hilfsbereiten Art sehr geschätzt; Lehrlinge hat er geduldig angeleitet.

Herr Niederl verlässt uns auf eigenen Wunsch, um eine Stelle ohne auswärtige Montage anzutreten. Wir bedauern seinen Weggang, danken ihm für sechs Jahre guter Zusammenarbeit und wünschen ihm beruflich wie privat alles Gute.

Sankt Veit am Forst, am 30.09.2024

Gerhard Achleitner                         Ing. Thomas Wurzinger
Geschäftsführer                              Technischer Leiter
""", pt=10.5, schrift="serif", fusszeile=FUSS_AM)

dok(ZG + "Dienstzeugnis_Schantl_Manuela.docx", "docx", """
# Dienstzeugnis

Frau Manuela Schantl, geboren am 14.12.1993, war vom 01.10.2017 bis 31.08.2023 in unserem Unternehmen im Sekretariat beschäftigt.

Ihr Aufgabenbereich umfasste die Telefonzentrale und den Empfang, den Posteingang und Postausgang, das Schreiben von Angeboten und Auftragsbestätigungen nach Vorgabe der Projektleitung, die Terminkoordination der Geschäftsführung, die Organisation von Dienstreisen sowie die Vorbereitung der Unterlagen für Ausschreibungen öffentlicher Auftraggeber. Seit 2020 betreute sie zusätzlich unsere Internetseite und die Referenzmappe.

Frau Schantl hat sich rasch in die Abläufe eines Stahlbaubetriebs eingearbeitet. Sie arbeitete genau, zügig und selbständig und behielt auch bei hohem Arbeitsanfall, etwa vor Abgabeterminen von Angeboten, den Überblick. Ihre Schriftstücke waren fehlerfrei und ansprechend gestaltet. Die ihr übertragenen Aufgaben hat sie stets zu unserer vollsten Zufriedenheit erledigt.

Im Umgang mit Kundschaft, Lieferanten und Behörden trat sie freundlich und sicher auf. Ihr Verhalten gegenüber Vorgesetzten und Kolleginnen und Kollegen war stets vorbildlich.

Das Dienstverhältnis endet im besten Einvernehmen, da Frau Schantl ihren Wohnsitz nach Oberösterreich verlegt. Wir verlieren mit ihr eine sehr geschätzte Mitarbeiterin, danken ihr für ihre Arbeit und wünschen ihr für die Zukunft alles Gute und weiterhin viel Erfolg.

Sankt Veit am Forst, am 31.08.2023

Mag. Sabine Achleitner-Roth
Kaufmännische Leitung, Prokuristin
""", autor="S. Achleitner-Roth", titel="Dienstzeugnis", kopfzeile="Achleitner Metallbau GmbH · Industriestraße 8 · 8472 Sankt Veit am Forst")

dok(ZG + "Reference_Zielinski_Piotr.pdf", "pdf", KOPF + """

>> Sankt Veit am Forst, 12 January 2024

# To whom it may concern

!! Letter of reference for Mr Piotr Zieliński

Mr Piotr Zieliński, born on 21 April 1984 in Opole, Poland, was employed by Achleitner Metallbau GmbH as a welder from 1 July 2019 until 31 December 2023.

Achleitner Metallbau is a structural steel and metalwork contractor with about 48 employees, certified to EN 1090 (execution class EXC2) and ISO 9001. We manufacture and erect steel structures, staircases, balustrades and façades.

Mr Zieliński worked in our fabrication shop and, when required, on site. His duties included:
- MAG welding (process 135) of load-bearing components in S235 and S355, plate thickness 3 to 40 mm, positions PA, PB, PF
- TIG welding (process 141) of stainless steel handrails and balustrades
- tack welding and fitting from workshop drawings
- visual inspection of his own welds and preparation of components for non-destructive testing
- site welding on two bridge and staircase projects

Throughout his employment Mr Zieliński held valid welder qualifications according to EN ISO 9606-1 for processes 135 and 141, which were prolonged every six months by our welding coordinator without a single rejection. In external ultrasonic and magnetic particle tests his welds showed a repair rate well below our shop average.

Mr Zieliński is a highly skilled, reliable and careful craftsman. He worked independently, read drawings without difficulty and always kept to the welding procedure specifications. He spoke German at a good working level and was well liked by his colleagues, to whom he readily passed on his experience. His conduct towards supervisors and customers was beyond reproach at all times.

Mr Zieliński left our company at his own request because he and his family moved to Cork, Ireland. We very much regret losing him and would re-employ him at any time. We wish him every success in his future career.

Should you require further information, please contact me on +43 3453 555 40-21 or at t.wurzinger@achleitner-metallbau.example.

Yours faithfully

Ing. Thomas Wurzinger
Technical Manager, Responsible Welding Coordinator
""", pt=10.5, fusszeile=FUSS_AM)

dok(ZG + "scan_0399.pdf", "scan", KOPF + """

# Zwischenzeugnis

Herr Markus Prettenthaler, geboren am 02.10.1983, ist seit 01.04.2011 in unserem Unternehmen beschäftigt, zunächst als Konstrukteur im technischen Büro und seit 01.01.2016 als Projektleiter für Geländer und Fassaden.

In dieser Funktion betreut Herr Prettenthaler jährlich rund 60 Aufträge mit einem Volumen zwischen 5.000 und 600.000 EUR. Er berät Architekten und Bauherren, erstellt Kalkulationen und Angebote, führt die Auftragsverhandlungen gemeinsam mit der Geschäftsführung, koordiniert Konstruktion, Fertigung, Oberflächenbehandlung und Montage und rechnet die Projekte ab. Er vertritt unser Unternehmen bei Baubesprechungen und Abnahmen.

Herr Prettenthaler verfügt über ein ausgezeichnetes Fachwissen im Metall- und Glasbau, das er durch regelmäßige Weiterbildung, zuletzt zum zertifizierten Fassadentechniker, laufend erweitert. Er arbeitet äußerst gewissenhaft und wirtschaftlich. Die von ihm geleiteten Projekte wurden termingerecht und mit überdurchschnittlichem Deckungsbeitrag abgeschlossen. Seine Leistungen finden stets unsere vollste Anerkennung.

Er ist bei Kundschaft und Planern als verlässlicher und lösungsorientierter Ansprechpartner geschätzt. Sein Verhalten gegenüber Vorgesetzten, Kolleginnen und Kollegen ist stets einwandfrei.

Dieses Zwischenzeugnis wird auf Wunsch von Herrn Prettenthaler ausgestellt, da er sich um die Aufnahme in den berufsbegleitenden Lehrgang „Baumanagement“ bewirbt. Das Dienstverhältnis ist ungekündigt.

Sankt Veit am Forst, am 15.05.2024

Gerhard Achleitner
Geschäftsführer
""", schrift="serif", nn=True)

# ---------------------------------------------------------------------------
# Schulungsnachweise (Serie: Teilnahmebestätigungen desselben Anbieters)
# ---------------------------------------------------------------------------
BZM_KOPF = "\n".join([
    ">> Bildungszentrum Murfeld",
    ">> Berufliche Aus- und Weiterbildung für Gewerbe und Industrie",
    ">> Gewerbepark 3, 8470 Murfeld",
    ">> Tel. 03452 555 610 · kurse@bz-murfeld.example",
])


def teilnahme(kurs, kursnr, wer, geb, termin, dauer, inhalte, trainer, ergebnis, hinweis, zert, datum):
    z = [BZM_KOPF, "", "# Teilnahmebestätigung", "",
         f"!! {kurs}", f"Kursnummer: {kursnr}", "",
         f"Teilnehmer/in: {wer}, geboren am {geb}",
         "Entsendender Betrieb: Achleitner Metallbau GmbH, 8472 Sankt Veit am Forst",
         f"Termin: {termin}", f"Dauer: {dauer}", f"Vortragende/r: {trainer}", "",
         "!! Inhalte"]
    z += [f"- {i}" for i in inhalte]
    z += ["", "!! Ergebnis", ergebnis, "", hinweis, "",
          f"Zertifikatsnummer: {zert}", "", f"Murfeld, am {datum}", "",
          "Mag. Ulrike Hammerl, Leitung Bildungszentrum Murfeld",
          "Diese Bestätigung wurde elektronisch erstellt und ist ohne Unterschrift gültig. "
          "Zweitschriften gegen eine Gebühr von 15,00 EUR im Kursbüro."]
    return "\n".join(z)


dok(SCH + "Teilnahme_Staplerfuehrer_Ferstl.pdf", "scan", teilnahme(
    "Ausbildung zum Führen von Hubstaplern (Staplerführerausweis)", "ST-2024-07",
    "Lukas Ferstl", "12.03.2006", "15.04.2024 bis 17.04.2024", "21 Unterrichtseinheiten, davon 8 Praxis",
    ["Rechtliche Grundlagen, Fachkenntnisnachweis-Verordnung",
     "Aufbau und Arten von Flurförderzeugen, Antriebe, Anbaugeräte",
     "Standsicherheit, Lastschwerpunkt, Tragfähigkeitsdiagramm",
     "Tägliche Sichtprüfung, Laden von Batterien, Betanken",
     "Fahrübungen im Parcours, Ein- und Auslagern im Regal, Verladen von Langgut"],
    "Ing. Walter Pscheidl",
    "Theoretische Prüfung: bestanden (38 von 40 Punkten). Praktische Prüfung: bestanden.",
    "Der Ausweis gilt unbefristet. Vor dem Fahren im Betrieb ist eine schriftliche Fahrbewilligung des Arbeitgebers erforderlich.",
    "BZM-24-1187", "17.04.2024"),
    stempel="PERSONALAKT|Kopie", stempel_pos=(0.6, 0.84))

dok(SCH + "Teilnahme_Kranfuehrer_Uhl.pdf", "scan", teilnahme(
    "Ausbildung zum Führen von flurgesteuerten Lauf-, Bock- und Portalkranen über 50 kN", "KR-2024-03",
    "Stefan Uhl", "27.01.1980", "03.06.2024 bis 04.06.2024", "16 Unterrichtseinheiten, davon 6 Praxis",
    ["Rechtliche Grundlagen, Pflichten des Kranführers",
     "Aufbau von Brückenkranen, Sicherheitseinrichtungen, Lastbegrenzung",
     "Anschlagmittel: Ketten, Seile, Hebebänder, Ablegereife",
     "Handzeichen und Verständigung mit dem Einweiser",
     "Praktische Übungen am 5-t-Hallenkran mit Funkfernsteuerung, Wenden von Trägern"],
    "Ing. Walter Pscheidl",
    "Theoretische Prüfung: bestanden (34 von 40 Punkten). Praktische Prüfung: bestanden.",
    "Der Ausweis gilt unbefristet. Vor dem Führen von Kranen im Betrieb ist eine schriftliche Bewilligung des Arbeitgebers erforderlich.",
    "BZM-24-3391", "04.06.2024"))

dok(SCH + "scan_0388.pdf", "scan", teilnahme(
    "Erste Hilfe – Auffrischungskurs für betriebliche Ersthelfer", "EH-2024-02",
    "Roswitha Temmel", "05.01.1971", "12.03.2024", "8 Unterrichtseinheiten",
    ["Rettungskette, Notruf, Absichern der Unfallstelle",
     "Bewusstlosigkeit, stabile Seitenlage, Wiederbelebung mit Defibrillator",
     "Starke Blutung, Druckverband, Amputationsverletzungen",
     "Verbrennungen und Augenverletzungen im Metallbetrieb, Verblitzen",
     "Inhalt und Kontrolle des Verbandskastens, Führen des Verbandsbuchs"],
    "Gernot Maierhofer, Notfallsanitäter und Lehrbeauftragter",
    "Teilnahme an allen Einheiten. Praktische Übungen erfolgreich durchgeführt.",
    "Die Auffrischung ist spätestens alle vier Jahre zu wiederholen. Nächster Termin bis März 2028.",
    "BZM-24-0742", "12.03.2024"),
    nn=True, stempel="EINGELANGT|14. März 2024|Personalbüro", stempel_pos=(0.58, 0.86))

dok(SCH + "Teilnahme_Hubarbeitsbuehne_Gschier.pdf", "scan", teilnahme(
    "Bedienerschulung für fahrbare Hubarbeitsbühnen (Scheren- und Gelenkteleskopbühnen)", "HB-2024-05",
    "Anton Gschier", "17.08.1975", "22.05.2024", "9 Unterrichtseinheiten, davon 4 Praxis",
    ["Bauarten, Einsatzgrenzen, Windgeschwindigkeit, Tragfähigkeit des Untergrunds",
     "Persönliche Schutzausrüstung gegen Absturz im Korb, Anschlagpunkt",
     "Sichtprüfung vor Arbeitsbeginn, Notablass",
     "Typische Unfälle: Katapulteffekt, Einquetschen, Umsturz",
     "Praktische Übungen an Scherenbühne 12 m und Gelenkteleskopbühne 20 m"],
    "Bernd Kollmann, Sicherheitsfachkraft",
    "Theoretische Prüfung: bestanden (27 von 30 Punkten). Praktische Prüfung: bestanden.",
    "Eine Auffrischung wird nach fünf Jahren empfohlen, das ist bis Mai 2029. Die Einweisung auf das jeweilige Gerät durch den Vermieter bleibt erforderlich.",
    "BZM-24-2915", "22.05.2024"),
    guete="schlecht")

dok(SCH + "scan_0391.pdf", "scan", teilnahme(
    "Ausbildung zum Brandschutzwart nach TRVB 117 O", "BS-2024-04",
    "Sandra Zmugg", "11.06.1990", "08.10.2024 bis 09.10.2024", "16 Unterrichtseinheiten",
    ["Brandlehre, Brandklassen, Löschmittel",
     "Vorbeugender Brandschutz im Betrieb, Brandschutzordnung, Brandschutzbuch",
     "Feuergefährliche Arbeiten: Freigabeschein für Schweißen, Schneiden, Trennschleifen",
     "Lagerung von Gasen, Lacken und Pulver, Explosionsschutz in der Beschichtung",
     "Löschübung mit tragbaren Feuerlöschern, Räumungsübung planen"],
    "Brandinspektor Friedrich Lenz",
    "Abschlussprüfung: mit Erfolg abgelegt.",
    "Die Fortbildung ist alle fünf Jahre nachzuweisen. Die Bestellung zum Brandschutzwart erfolgt schriftlich durch den Betrieb.",
    "BZM-24-6102", "09.10.2024"),
    nn=True)

dok(SCH + "Teilnahme_Anschlagen_Ilic.pdf", "scan", teilnahme(
    "Sicheres Anschlagen von Lasten", "AL-2024-06",
    "Bogdan Ilić", "29.11.1986", "19.09.2024", "8 Unterrichtseinheiten, davon 3 Praxis",
    ["Verantwortung des Anschlägers, Zusammenarbeit mit dem Kranführer",
     "Auswahl der Anschlagmittel, Neigungswinkel, Belastungstabellen",
     "Schwerpunkt, Anschlagarten, Kantenschutz bei scharfkantigen Blechen und Trägern",
     "Prüfung und Ablegereife von Ketten, Schäkeln und Hebebändern",
     "Praktische Übungen: Anschlagen von Trägern, Blechpaketen und Stiegenläufen"],
    "Bernd Kollmann, Sicherheitsfachkraft",
    "Teilnahme an allen Einheiten. Lernzielkontrolle bestanden.",
    "Eine jährliche Unterweisung im Betrieb bleibt davon unberührt.",
    "BZM-24-5530", "19.09.2024"))

dok(SCH + "Schulungsmatrix_2024.xlsx", "xlsx", blaetter=[
    ("Matrix", [
        ["Schulungsmatrix Werkstatt und Montage, Stand 15.10.2024 (geführt von S. Zmugg)"],
        [],
        ["Name", "Bereich", "Stapler", "Hallenkran", "Hubarbeitsbühne", "Anschlagen", "Erste Hilfe", "PSA gegen Absturz", "Jahresunterweisung 2024", "nächste Fälligkeit"],
        ["Hodžić Elvir", "Werkstatt", "2007", "2006", "–", "2019", "06/2022", "–", "16.01.2024", "Erste Hilfe 06/2026"],
        ["Uhl Stefan", "Werkstatt", "2011", "06/2024", "–", "2021", "–", "–", "16.01.2024", "Anschlagen Auffrischung 2025"],
        ["Ilić Bogdan", "Werkstatt", "2019", "2019", "–", "09/2024", "–", "–", "16.01.2024", "–"],
        ["Trummer Hannes", "Werkstatt", "2015", "2015", "–", "2020", "11/2021", "–", "16.01.2024", "Erste Hilfe 11/2025"],
        ["Marković Ivana", "Pulverbeschichtung", "2022", "–", "–", "–", "–", "–", "17.01.2024", "Stapler Nachschulung Lagertechnik offen"],
        ["Gschier Anton", "Montage", "2001", "2001", "05/2024", "2018", "09/2023", "02/2024", "18.01.2024", "PSA gegen Absturz 02/2025"],
        ["Draxler Rene", "Montage", "2016", "–", "03/2021", "2018", "–", "02/2024", "18.01.2024", "PSA gegen Absturz 02/2025"],
        ["Kurzmann Florian", "Montage", "2017", "2017", "03/2021", "2018", "09/2023", "02/2024", "18.01.2024", "Hubarbeitsbühne 03/2026"],
        ["Hasenhüttl Mario", "Montage", "1998", "–", "offen", "offen", "–", "offen", "07.10.2024 (Erstunterweisung)", "PSA gegen Absturz bis 31.10.2024"],
        ["Ferstl Lukas", "Lehrling", "04/2024", "–", "–", "–", "–", "02/2024", "16.01.2024", "–"],
        ["Reinprecht Tobias", "Lehrling", "–", "–", "–", "–", "–", "–", "16.01.2024", "Stapler nach dem 18. Geburtstag (08/2025)"],
        ["Wölfl Jana", "Lehrling", "–", "–", "–", "–", "–", "–", "02.09.2024 (Erstunterweisung)", "–"],
        [],
        ["Legende: Jahr oder Monat/Jahr = zuletzt absolviert; – = nicht erforderlich; offen = erforderlich, noch nicht absolviert"],
        ["Betriebliche Ersthelfer Büro: Temmel (03/2024), Stradner (06/2022)"],
    ]),
    ("Termine 2025", [
        ["Geplante Schulungen 2025"],
        [],
        ["Termin", "Schulung", "Anbieter", "Teilnehmende", "Kosten netto EUR"],
        ["15.01.2025", "Jahresunterweisung Werkstatt", "intern (Zmugg, Hodžić)", "alle Werkstatt", 0],
        ["17.01.2025", "Jahresunterweisung Montage", "intern (Zmugg, Gschier)", "alle Montage", 0],
        ["11.02.2025", "PSA gegen Absturz, Auffrischung mit Rettungsübung", "Bildungszentrum Murfeld", "Gschier, Draxler, Kurzmann, Hasenhüttl", 760],
        ["03/2025", "Anschlagen von Lasten", "Bildungszentrum Murfeld", "Uhl, Trummer", 380],
        ["11/2025", "Erste Hilfe Auffrischung", "Bildungszentrum Murfeld", "Trummer", 95],
    ]),
], autor="S. Zmugg")

dok(SCH + "Einfuehrungstag_neue_Mitarbeiter.pptx", "pptx", folien=[
    ("Willkommen bei Achleitner Metallbau", ["Einführungstag für neue Mitarbeiterinnen und Mitarbeiter", "Personalbüro, Monika Stradner · Stand September 2024"]),
    ("Ablauf des ersten Tages", [
        "7:00 Uhr Treffpunkt Empfang, Frau Temmel gibt Zutrittskarte und Spindschlüssel aus",
        "7:15 Uhr Personalbüro: Unterlagen, Bankverbindung, Foto für den Ausweis",
        "8:00 Uhr Sicherheitsunterweisung mit Sandra Zmugg (rund 90 Minuten, mit Unterschrift)",
        "9:45 Uhr Rundgang Werkstatt und Lager mit Elvir Hodžić",
        "11:00 Uhr Ausgabe Arbeitskleidung und Schutzausrüstung im Magazin",
        "ab 12:30 Uhr am Arbeitsplatz mit der Patin oder dem Paten"]),
    ("Was wir am ersten Tag brauchen", [
        "Lichtbildausweis und e-card", "Bankverbindung (IBAN)", "Zeugnisse und Prüfbescheinigungen im Original zur Kopie",
        "Staplerausweis, Kranausweis, Schweißerprüfungen, falls vorhanden", "Führerschein, wenn ein Firmenfahrzeug gelenkt wird"]),
    ("Wer ist wer", [
        "Geschäftsführung: Gerhard Achleitner", "Kaufmännische Leitung: Mag. Sabine Achleitner-Roth",
        "Technik und Schweißaufsicht: Ing. Thomas Wurzinger", "Werkstatt: Elvir Hodžić · Montage: Anton Gschier",
        "Personal und Lohn: Monika Stradner (Durchwahl 14)", "Betriebsrat: Stefan Uhl (Werkstatt)"]),
    ("Das Patensystem", [
        "Jede neue Kraft bekommt für die ersten sechs Wochen eine Patin oder einen Paten aus der eigenen Abteilung",
        "Die Patin oder der Pate zeigt Abläufe, Maschinen und die ungeschriebenen Regeln",
        "Nach zwei Wochen kurzes Gespräch mit der oder dem Vorgesetzten",
        "Nach sechs Wochen Rückmeldebogen an das Personalbüro",
        "Paten erhalten nach der Probezeit des Schützlings einen Gutschein über 100 EUR"]),
    ("Sicherheit geht vor Termin", [
        "Sicherheitsschuhe und Schutzbrille überall in Werkstatt und Lager",
        "Gehörschutz in der Halle 2 (Zuschnitt) durchgehend", "Kran und Stapler nur mit Ausweis und schriftlicher Bewilligung",
        "Beinaheunfälle melden: Zettel in den Kasten beim Aufenthaltsraum oder direkt an Sandra Zmugg",
        "Ersthelfer und Verbandskasten: Tafel beim Meisterbüro"]),
    ("Die ersten Wochen", [
        "Probemonat: jederzeit Gespräch möglich, von beiden Seiten",
        "Mitarbeiterhandbuch lesen und Empfang bestätigen (Formular in der Mappe)",
        "Zeiterfassung: Chip am Terminal beim Eingang Halle 1, im Büro über den PC",
        "Erste Lohnabrechnung kommt per Post, danach über das Lohnportal",
        "Fragen jederzeit an das Personalbüro"]),
], autor="M. Stradner")

dok(SCH + "doc01127.pdf", "scan", """
>> Brightforge Tooling Ltd.
>> Unit 7, Carbrook Works, Sheffield S9 2XX, United Kingdom
>> Tel. +44 114 555 0172 · service@brightforge.example

# Certificate of Operator Training

!! Brightforge PlasmaCut PX-3015 CNC plasma cutting table
Machine serial no. PX3015-22-0486 · Order ref. BF-SO-118274

This is to certify that the following employees of Achleitner Metallbau GmbH, Sankt Veit am Forst, Austria, have completed the manufacturer's operator training on site on 11 and 12 March 2024 (2 days, 14 hours in total):

| No. | Name | Function | Level |
| 1 | Elvir Hodžić | Workshop manager | Operator and first-line maintenance |
| 2 | Stefan Uhl | Fitter | Operator |
| 3 | Dominik Pölzl | Production planning, IT | Operator, nesting software, post-processor |

!! Topics covered
- Machine safety: fume extraction, light curtain, emergency stop, lock-out before torch service
- Daily checks, consumables (electrode, nozzle, shield), changing the torch head
- Loading plates up to 3000 x 1500 mm, plate alignment, height control
- Cutting parameters for mild steel 3 to 30 mm and stainless steel up to 20 mm, bevel cuts up to 45 degrees
- Nesting software NestWright 6: import of DXF files, common-line cutting, remnant management
- First-line maintenance: slag removal, water table level, lubrication plan, air filter

!! Assessment
All three participants cut the test part set TP-04 within tolerance and passed the written questionnaire. Mr Hodžić additionally completed the maintenance module and may train further operators in-house.

Trainer: Callum Whitaker, Field Service Engineer
Sheffield, 14 March 2024

This certificate does not replace the employer's own risk assessment and instruction under national health and safety law.
""", nn=True)

dok(SCH + "mail_brightforge_training.txt", "txt", """From: Callum Whitaker <c.whitaker@brightforge.example>
To: Dominik Pölzl <d.poelzl@achleitner-metallbau.example>
Cc: service@brightforge.example
Date: Thu, 22 Feb 2024
Subject: RE: PX-3015 commissioning and operator training - dates

Hi Dominik,

thanks for confirming that the foundation and the compressed air line are ready.

Here is the plan from our side:
- Mon 4 March: machine leaves Sheffield, delivery to your works expected Thu 7 March (haulier will call the day before)
- Fri 8 March: our fitter Owen positions and levels the table, connects extraction unit
- Mon 11 and Tue 12 March: commissioning and operator training with me, 8.00 to 16.00 both days
- Wed 13 March morning: spare half day for open questions, I fly back from Graz at 15.40

Training is included in the order for up to four operators. Please make sure everyone has safety boots, glasses and hearing protection, and that at least two plates of 10 mm and one of 25 mm mild steel are available for the test cuts. A laptop with the nesting software installed would help - licence key is in my mail of 15 Feb.

Could you recommend a hotel near the works for three nights (10 to 13 March)? Nothing fancy.

One more thing: the training is held in English. If needed I can speak slowly, and the manual is available in German (PDF, 212 pages) - link follows separately.

Best regards
Callum

Callum Whitaker
Field Service Engineer
Brightforge Tooling Ltd., Sheffield
Tel. +44 114 555 0172
""")

# ---------------------------------------------------------------------------
# Zeiterfassung: Wochenberichte der Montagepartie 1 (Serie), Urlaub, Zeitkonten
# ---------------------------------------------------------------------------
def stundenliste(kw, von_bis, zeilen, bemerkungen, kran=""):
    """Wochenbericht der Montagepartie. ``zeilen``: (Name, [Mo..Sa], Anmerkung)."""
    blatt = [
        [f"Wochenbericht Montagepartie 1 (Gschier) – KW {kw}/2024, {von_bis}"],
        ["Normalarbeitszeit auf Montage: Mo–Do 8,5 h, Fr 4,5 h = 38,5 h"],
        [],
        ["Name", "Mo", "Di", "Mi", "Do", "Fr", "Sa", "Summe h", "davon Überstunden", "Baustelle / Anmerkung"],
    ]
    gesamt = ueber_gesamt = 0.0
    for name, tage, anm, soll in zeilen:
        summe = sum(tage)
        ueber = max(0.0, summe - soll)
        gesamt += summe
        ueber_gesamt += ueber
        blatt.append([name] + tage + [summe, ueber, anm])
    blatt.append(["Summe Partie", None, None, None, None, None, None, gesamt, ueber_gesamt, ""])
    blatt.append([])
    blatt.append(["Bemerkungen des Obermonteurs"])
    blatt += [[b] for b in bemerkungen]
    if kran:
        blatt.append(["Kran / Geräte: " + kran])
    blatt.append([])
    blatt.append(["Abgegeben: A. Gschier · Geprüft Projektleitung · Erfasst Lohnbüro (Stradner)"])
    return blatt


dok(ZEIT + "Stunden_Montage_KW37.xlsx", "xlsx", blaetter=[("KW 37", stundenliste(
    37, "09.09. bis 13.09.2024",
    [("Gschier Anton", [8.5, 8.5, 9.5, 8.5, 4.5, 0], "P-2024-007 Sonnleiten, Haus 2", 38.5),
     ("Draxler Rene", [8.5, 8.5, 9.5, 8.5, 4.5, 0], "P-2024-007 Sonnleiten, Haus 2", 38.5),
     ("Kurzmann Florian", [8.5, 8.5, 0, 8.5, 4.5, 0], "P-2024-007; Mi Zeitausgleich (8,5 h vom Zeitkonto)", 30.0),
     ("Niederl Christoph", [8.5, 8.5, 9.5, 8.5, 4.5, 0], "P-2024-007 Sonnleiten, Haus 2", 38.5),
     ("Ferstl Lukas (Lehrling)", [8.5, 8.5, 8.5, 8.5, 4.5, 0], "P-2024-007, mit Draxler", 38.5)],
    ["Mo/Di: Balkongeländer Haus 2, Achsen 1 bis 6 montiert, Handläufe gesetzt.",
     "Mi: Glasfüllungen von Glas Lackner erst um 10:15 Uhr geliefert statt um 7:00 Uhr, zwei Stunden Wartezeit, dafür eine Stunde länger gearbeitet.",
     "Do/Fr: Stiegengeländer Stiegenhaus Haus 2, Erdgeschoß bis 2. Obergeschoß. Zwei Wandanker im 1. OG nachgesetzt (Bewehrung getroffen), mit Bauleitung Raiffbau abgestimmt.",
     "Keine Unfälle, keine Beinaheunfälle."],
    kran="Scherenbühne 10 m (eigene), kein Kran"))], autor="A. Gschier")

dok(ZEIT + "Stunden_Montage_KW38.xlsx", "xlsx", blaetter=[("KW 38", stundenliste(
    38, "16.09. bis 21.09.2024",
    [("Gschier Anton", [10, 10, 10, 10, 6, 6], "P-2024-015 Kernstock, Hallenzubau", 38.5),
     ("Draxler Rene", [10, 10, 10, 10, 6, 6], "P-2024-015 Kernstock, Hallenzubau", 38.5),
     ("Kurzmann Florian", [10, 10, 10, 10, 6, 6], "P-2024-015 Kernstock, Hallenzubau", 38.5),
     ("Niederl Christoph", [10, 10, 10, 10, 6, 0], "P-2024-015 Kernstock; Sa nicht eingeteilt", 38.5),
     ("Ferstl Lukas (Lehrling)", [8.5, 8.5, 8.5, 8.5, 4.5, 0], "P-2024-015, keine Überstunden", 38.5)],
    ["Mo: Stützen Achse A bis D gestellt und ausgerichtet, Fußplatten untergossen durch Baumeister.",
     "Di/Mi: Binder 1 bis 5 eingehoben, Pfetten Feld 1 bis 3.",
     "Do: Binder 6 und 7, Windverbände Dach. Fr: Wandriegel Nordseite.",
     "Sa 21.09.: Samstagsarbeit von 6:30 bis 12:30 Uhr auf Wunsch des Kunden, damit der Dachdecker am Montag beginnen kann. Angeordnet von DI Lesjak am 18.09., Zuschlag 50 Prozent.",
     "Anziehprotokoll der vorgespannten Verbindungen Achse A bis D an Frau Zmugg übergeben."],
    kran="Mobilkran 60 t von Kranverleih Hödl Mo bis Do, Fr und Sa Teleskopstapler"))], autor="A. Gschier")

dok(ZEIT + "Stunden_Montage_KW39.xlsx", "xlsx", blaetter=[("KW 39", stundenliste(
    39, "23.09. bis 27.09.2024",
    [("Gschier Anton", [9, 9, 8.5, 8.5, 4.5, 0], "Mo–Mi P-2024-015 Kernstock, Do–Fr P-2024-022 Klinikum", 38.5),
     ("Draxler Rene", [9, 9, 8.5, 8.5, 4.5, 0], "Mo–Mi P-2024-015, Do–Fr P-2024-022", 38.5),
     ("Kurzmann Florian", [9, 9, 8.5, 8.5, 4.5, 0], "Mo–Mi P-2024-015, Do–Fr P-2024-022", 38.5),
     ("Niederl Christoph", [9, 9, 8.5, 0, 0, 0], "Mo–Mi P-2024-015; Do und Fr Urlaub (2 Tage)", 25.5),
     ("Ferstl Lukas (Lehrling)", [8.5, 8.5, 8.5, 8.5, 4.5, 0], "wie Partie", 38.5)],
    ["Mo–Mi: Kernstock Restarbeiten: Wandriegel Ost und West, Torrahmen, Auswechslungen für Lichtkuppeln. Mängelbegehung mit DI Lesjak am Mittwoch, drei Punkte offen (Liste bei der Projektleitung).",
     "Do: Baustelleneinrichtung Landesklinikum Murfeld, Fluchtstiege Trakt C. Eine Stunde Sicherheitseinweisung durch die Haustechnik des Klinikums, Zutrittsausweise ausgegeben.",
     "Fr: Fundamentanker eingemessen und gesetzt, Podestträger Ebene 0 vorbereitet.",
     "Achtung Klinikum: Lärmarbeiten nur zwischen 8:00 und 12:00 sowie 14:00 und 16:30 Uhr."],
    kran="Teleskopstapler (Kernstock), ab Do Scherenbühne 12 m gemietet"))], autor="A. Gschier")

dok(ZEIT + "Mappe3.xlsx", "xlsx", blaetter=[("Tabelle1", stundenliste(
    40, "30.09. bis 04.10.2024",
    [("Gschier Anton", [8.5, 8.5, 8.5, 9.5, 4.5, 0], "P-2024-022 Klinikum, Fluchtstiege Trakt C", 38.5),
     ("Draxler Rene", [8.5, 8.5, 8.5, 9.5, 4.5, 0], "P-2024-022 Klinikum", 38.5),
     ("Kurzmann Florian", [8.5, 8.5, 8.5, 9.5, 4.5, 0], "P-2024-022 Klinikum", 38.5),
     ("Niederl Christoph", [8.5, 0, 0, 0, 0, 0], "Mo letzter Arbeitstag, Werkzeug und PSA abgegeben", 8.5),
     ("Ferstl Lukas (Lehrling)", [0, 0, 0, 0, 0, 0], "Berufsschule (Lehrgang bis 06.12.2024)", 0.0)],
    ["Mo: Stützen und Podestträger Ebene 0 und 1 gestellt.",
     "Di 01.10.: Kranhub der Stiegenläufe um 10:30 Uhr abgebrochen. Sturmböen über 60 km/h, Kranführer hat den Betrieb eingestellt. Vier Stunden Stehzeit auf der Baustelle, danach Rückfahrt in die Werkstatt und Vormontage der Geländerfelder. Stehzeit dem Bauherrn angezeigt (Mail DI Lesjak).",
     "Mi: Stiegenläufe Ebene 0 bis 2 eingehoben, verschraubt.",
     "Do: Läufe Ebene 2 bis 3, eine Stunde länger wegen Kranrückgabe. Fr: Geländerfelder Ebene 0 und 1.",
     "Partie ab Dienstag nur zu dritt."],
    kran="Autokran 40 t von Kranverleih Hödl Di bis Do"))], autor="A. Gschier", nn=True)

dok(ZEIT + "Stunden_Montage_KW41.xlsx", "xlsx", blaetter=[("KW 41", stundenliste(
    41, "07.10. bis 11.10.2024",
    [("Gschier Anton", [8.5, 10, 10, 10, 4.5, 0], "Mo Werkstatt/Laden, Di–Fr P-2024-033 Weingut Tschermonegg", 38.5),
     ("Draxler Rene", [8.5, 10, 10, 10, 4.5, 0], "Mo Werkstatt/Laden, Di–Fr P-2024-033", 38.5),
     ("Kurzmann Florian", [8.5, 10, 10, 10, 4.5, 0], "Mo Werkstatt/Laden, Di–Fr P-2024-033", 38.5),
     ("Hasenhüttl Mario", [8.5, 10, 10, 10, 4.5, 0], "Eintritt 07.10., Mo Erstunterweisung, Di–Fr P-2024-033", 38.5),
     ("Ferstl Lukas (Lehrling)", [0, 0, 0, 0, 0, 0], "Berufsschule", 0.0)],
    ["Mo: Pfosten-Riegel-Profile und Fußpunkte für den Verkostungspavillon kommissioniert und verladen. Herr Hasenhüttl: Erstunterweisung bei Frau Zmugg, Ausgabe PSA.",
     "Di bis Do: Montage Stahlrahmen und Pfosten-Riegel-Fassade. Drei Nächtigungen (Di bis Fr) im Gasthof am Ort, vier Personen, Taggeld laut Reiseabrechnung.",
     "Fr: Restarbeiten bis 9:30 Uhr, Rückfahrt, Entladen. Verglasung durch Glas Lackner folgt in KW 43.",
     "Ein Riegel Achse 4 um 8 mm zu lang, vor Ort gekürzt und Schnittkante nachbeschichtet. Meldung an Arbeitsvorbereitung."],
    kran="Ladekran am Lkw, Gelenkteleskopbühne 16 m gemietet"))], autor="A. Gschier")

dok(ZEIT + "Urlaubsliste_2024.xlsx", "xlsx", blaetter=[
    ("Urlaub 2024", [
        ["Urlaubsliste 2024 – Stand 01.10.2024 (Lohnbüro)"],
        [],
        ["Name", "Abteilung", "Anspruch Tage", "Übertrag 2023", "verbraucht bis 30.09.", "geplant 4. Quartal", "Resturlaub zum 31.12.", "Anmerkung"],
        ["Achleitner-Roth Sabine", "Verwaltung", 30, 4, 21, 6, 7, ""],
        ["Draxler Rene", "Montage", 25, 2, 14, 5, 8, "August 9 Tage"],
        ["Feldhofer Jürgen", "Verwaltung", 25, 0, 15, 5, 5, ""],
        ["Ferstl Lukas", "Lehrling", 25, 0, 15, 5, 5, "Urlaub nur außerhalb der Berufsschulzeit"],
        ["Gschier Anton", "Montage", 30, 6, 18, 8, 10, "Abbau des Übertrags bis März 2025 vereinbart"],
        ["Hasenhüttl Mario", "Montage", 6, 0, 0, 5, 1, "Eintritt 07.10., aliquot"],
        ["Hodžić Elvir", "Werkstatt", 30, 3, 20, 5, 8, ""],
        ["Ilić Bogdan", "Werkstatt", 25, 0, 17, 5, 3, ""],
        ["Kaltenegger Petra", "Verwaltung", 25, 1, 16, 5, 5, ""],
        ["Kurzmann Florian", "Montage", 25, 3, 12, 10, 6, "Oktober 5 Tage statt September"],
        ["Lesjak Katrin", "Technik", 25, 0, 13, 7, 5, ""],
        ["Marković Ivana", "Pulverbeschichtung", 25, 5, 11, 9, 10, "Dezember/Jänner verlängert"],
        ["Niederl Christoph", "Montage", 19, 1, 14, 0, 0, "Austritt 30.09., 6 Tage Ersatzleistung"],
        ["Pölzl Dominik", "Technik", 25, 2, 18, 5, 4, ""],
        ["Prettenthaler Markus", "Technik", 25, 7, 15, 7, 10, "Übertrag hoch, Gespräch geführt"],
        ["Stradner Monika", "Verwaltung", 30, 0, 19, 9, 2, "Oktober 4 Tage"],
        ["Temmel Roswitha", "Verwaltung", 25, 0, 17, 5, 3, ""],
        ["Trummer Hannes", "Werkstatt", 25, 0, 20, 5, 0, ""],
        ["Uhl Stefan", "Werkstatt", 30, 2, 19, 8, 5, ""],
        ["Wurzinger Thomas", "Technik", 30, 9, 16, 8, 15, "Übertrag hoch, Abbauplan fehlt"],
        ["Zmugg Sandra", "Verwaltung", 25, 0, 14, 6, 5, ""],
        [],
        ["Betriebsurlaub zum Jahreswechsel: 5 Urlaubstage, in der Spalte „geplant 4. Quartal“ bereits enthalten."],
        ["Resturlaub über 10 Tage bitte bis 15.11. mit der oder dem Vorgesetzten einen Abbauplan vereinbaren."],
    ]),
], autor="M. Stradner")

dok(ZEIT + "Mappe1.xlsx", "xlsx", blaetter=[
    ("Tabelle1", [
        ["Zeitausgleich – Saldenliste Zeitguthaben und Überstunden, Stand 30.09.2024"],
        ["Stunden; Minus = Zeitschuld. Quelle: Zeiterfassung und Wochenberichte Montage"],
        [],
        ["Name", "Bereich", "Saldo 31.08.", "Zugang September", "Abbau September", "ausbezahlt", "Saldo 30.09.", "Anmerkung"],
        ["Gschier Anton", "Montage", 31.0, 16.5, 0, 12.0, 35.5, "12 h mit Septemberlohn ausbezahlt"],
        ["Draxler Rene", "Montage", 18.5, 16.5, 0, 0, 35.0, ""],
        ["Kurzmann Florian", "Montage", 22.0, 15.5, 8.5, 0, 29.0, "ZA am 11.09."],
        ["Niederl Christoph", "Montage", 9.0, 10.5, 0, 19.5, 0.0, "Austritt, Rest mit Endabrechnung ausbezahlt"],
        ["Hodžić Elvir", "Werkstatt", 0.0, 0.0, 0, 0, 0.0, "Überstundenpauschale"],
        ["Uhl Stefan", "Werkstatt", 12.5, 4.0, 5.5, 0, 11.0, ""],
        ["Ilić Bogdan", "Werkstatt", 27.0, 9.0, 0, 0, 36.0, ""],
        ["Trummer Hannes", "Werkstatt", 6.0, 2.5, 5.5, 0, 3.0, ""],
        ["Marković Ivana", "Pulverbeschichtung", 14.0, 6.0, 0, 0, 20.0, ""],
        ["Zmugg Sandra", "Verwaltung (Gleitzeit)", 21.5, 7.0, 4.0, 0, 24.5, ""],
        ["Stradner Monika", "Verwaltung (Gleitzeit)", 8.0, 11.5, 0, 0, 19.5, "Mehrarbeit Lohnumstellung"],
        ["Kaltenegger Petra", "Verwaltung (Gleitzeit)", -6.5, 3.0, 0, 0, -3.5, ""],
        ["Pölzl Dominik", "Technik (Gleitzeit)", 38.0, 9.5, 7.5, 0, 40.0, "Obergrenze erreicht, Gleittag im Oktober einplanen"],
        ["Feldhofer Jürgen", "Verwaltung (Gleitzeit)", 3.5, 1.0, 4.0, 0, 0.5, ""],
        ["Temmel Roswitha", "Verwaltung (Teilzeit)", 5.0, 4.0, 2.5, 0, 6.5, "Mehrarbeit, Ausgleich bis 31.12."],
        [],
        ["Summe Guthaben zum 30.09.2024", None, None, None, None, None, 260.5, "ohne Zeitschulden"],
        ["Rückstellung für Zeitguthaben an Buchhaltung (Kaltenegger) gemeldet am 03.10.2024"],
    ]),
], autor="M. Stradner", nn=True)


def urlaubsantrag(name, persnr, abt, von, bis, tage, rest_vor, vertretung, anmerkung, entscheidung, lohn):
    return "\n".join([
        "Achleitner Metallbau GmbH · Formular PB-03",
        "# Urlaubsantrag",
        "",
        f"Name: {name}",
        f"Personalnummer: {persnr}     Abteilung: {abt}",
        "",
        f"Ich beantrage Urlaub von {von} bis einschließlich {bis}",
        f"Das sind {tage} Arbeitstage.",
        f"Resturlaub vor Antritt: {rest_vor} Tage",
        f"Vertretung: {vertretung}",
        f"Anmerkung: {anmerkung}",
        "",
        "!! Entscheidung der oder des Vorgesetzten",
    ] + entscheidung + ["", "!! Lohnbüro", lohn])


dok(ZEIT + "IMG_4471.jpg", "foto", urlaubsantrag(
    "Rene Draxler", "1052", "Montage", "05.08.2024", "16.08.2024", "9", "16", "Florian Kurzmann (Partie 1)",
    "15.08. ist Feiertag. Familienurlaub in Kroatien, bereits gebucht.",
    ["GENEHMIGT", "Sonnleiten Haus 1 ist bis dahin fertig, Partie 2 hilft aus.", "14.06.2024, A. Gschier / gesehen T. Wurzinger"],
    "Eingetragen am 17.06.2024, Stradner. Rest danach: 7 Tage."), nn=True)

dok(ZEIT + "IMG_4502.jpg", "foto", urlaubsantrag(
    "Florian Kurzmann", "1038", "Montage", "16.09.2024", "20.09.2024", "5", "16", "Christoph Niederl",
    "Hausbau, Estrich wird in dieser Woche eingebracht.",
    ["ABGELEHNT", "In KW 38 wird das Stahltragwerk der Halle Kernstock montiert, der Kran ist fix bestellt. Die Partie muss vollzählig sein.",
     "Ersatztermin angeboten: 14.10. bis 18.10.2024. Herr Kurzmann ist einverstanden.", "02.09.2024, K. Lesjak / A. Gschier"],
    "Nicht eingetragen. Neuer Antrag für Oktober folgt."), nn=True)

dok(ZEIT + "Urlaubsantrag_Markovic_Winter.pdf", "scan", urlaubsantrag(
    "Ivana Marković", "1061", "Pulverbeschichtung, Bahnhofstraße", "23.12.2024", "10.01.2025", "9", "19", "Leihkraft über Personaldienst, eingeschult durch Schichtführer",
    "Besuch bei den Eltern in Novi Sad. Vier Tage nach dem Betriebsurlaub (07.01. bis 10.01.) zusätzlich. Fünf Tage fallen in den Betriebsurlaub.",
    ["GENEHMIGT", "Die Beschichtung läuft in der zweiten Jännerwoche nur einschichtig, das geht sich aus.", "04.11.2024, E. Hodžić"],
    "Eingetragen am 05.11.2024, Stradner. Rest danach: 10 Tage, Übertrag nach 2025."), guete="schlecht")

dok(ZEIT + "Urlaubsantrag_Stradner_Herbst.pdf", "scan", urlaubsantrag(
    "Monika Stradner", "1009", "Verwaltung, Personalbüro", "28.10.2024", "31.10.2024", "4", "11", "Petra Kaltenegger (nur dringende Lohnfragen)",
    "Herbstferien der Kinder. Der 01.11. ist Feiertag.",
    ["GENEHMIGT", "Bedingung: Die Lohnabrechnung für Oktober wird vorgezogen und bis Freitag, 25.10.2024 an die Bank übermittelt.", "07.10.2024, S. Achleitner-Roth"],
    "Selbst eingetragen am 08.10.2024, gegengezeichnet Kaltenegger. Rest danach: 7 Tage."))

# Ziel einer umschriebenen Frage: Arbeitsunfähigkeitsmeldung als Handyfoto
dok(ZEIT + "IMG_4533.jpg", "foto", """
Dr. med. Helga Wippel
Ärztin für Allgemeinmedizin
Marktplatz 4, 8472 Sankt Veit am Forst · Tel. 03453 555 212

# Arbeitsunfähigkeitsmeldung
Ausfertigung für den Dienstgeber

Versicherte: Ivana Marković
Versicherungsnummer: 4821 170789
Anschrift: Bahnhofstraße 38/2, 8472 Sankt Veit am Forst
Dienstgeber: Achleitner Metallbau GmbH
Tätigkeit: Arbeiterin Oberflächentechnik

Folgemeldung zur Erstmeldung vom 21.10.2024

!! arbeitsunfähig seit: 21.10.2024
!! voraussichtlich bis einschließlich: 08.11.2024

Ursache: Freizeitunfall (kein Arbeitsunfall)
Bettruhe: nein
Ausgehzeit: 9:00 bis 12:00 und 14:00 bis 17:00 Uhr
Nächste Kontrolle in der Ordination: 07.11.2024

Hinweis der Ärztin: Nach dem Ende der Arbeitsunfähigkeit vier Wochen kein Heben über 5 kg mit der rechten Hand.

Sankt Veit am Forst, 28.10.2024
Dr. Wippel (Stempel und Unterschrift)
""", nn=True, stempel="EINGELANGT|29. Okt. 2024|Personalbüro", stempel_pos=(0.55, 0.9))

# Ziel einer umschriebenen Frage: Aushang zum Betriebsurlaub
dok(ZEIT + "Aushang_Betriebsurlaub_2024-25.pdf", "pdf", KOPF + """

# Aushang: Betriebsurlaub zum Jahreswechsel 2024/25

An alle Mitarbeiterinnen und Mitarbeiter in Werkstatt, Montage, Pulverbeschichtung und Büro

Im Einvernehmen mit dem Betriebsrat wird für den Jahreswechsel folgender Betriebsurlaub festgelegt:

!! Der Betrieb bleibt von Montag, 23.12.2024, bis einschließlich Montag, 06.01.2025, geschlossen.
!! Erster Arbeitstag im neuen Jahr ist Dienstag, 07.01.2025.

Dafür sind fünf Urlaubstage einzubringen, nämlich der 23., 27. und 30. Dezember sowie der 2. und 3. Jänner. Der 24. und der 31. Dezember sind laut Kollektivvertrag unter Fortzahlung des Entgelts arbeitsfrei. Wer nicht mehr genug Urlaub hat, meldet sich bitte bis 29.11.2024 bei Frau Stradner; in diesen Fällen wird Zeitguthaben abgebaut oder ein Vorgriff auf den Urlaub 2025 vereinbart.

## Letzter Arbeitstag
Freitag, 20.12.2024. Die Werkstatt arbeitet bis 10:00 Uhr, danach werden Maschinen und Hallen gereinigt. Um 11:30 Uhr lädt die Geschäftsführung zu Würstel und Punsch in die Halle 1.

## Notdienst
Für dringende Fälle bei Kunden (verklemmte Tore, beschädigte Geländer, Gefahr im Verzug) ist ein Journaldienst eingerichtet:
| Zeitraum | Name | Telefon |
| 23.12. bis 29.12.2024 | Anton Gschier | 0664 555 40 31 |
| 30.12.2024 bis 06.01.2025 | Elvir Hodžić | 0664 555 40 22 |
Einsätze im Journaldienst werden als Überstunden mit 100 Prozent Zuschlag abgerechnet, mindestens zwei Stunden je Einsatz.

## Anlieferungen
Die Warenannahme ist bis Donnerstag, 19.12.2024, 14:00 Uhr besetzt. Die Verzinkerei Obersteier holt letztmalig am 17.12. ab und liefert erst wieder ab 08.01.2025. Die Pulverbeschichtung in der Bahnhofstraße nimmt Teile bis 18.12. an.

## Heizung und Sicherheit
Die Hallenheizung läuft im Frostschutzbetrieb. Gasflaschen sind bis 20.12. in das Flaschenlager zu bringen, Kompressoren abzuschalten und die Ladegeräte der Stapler vom Netz zu nehmen. Herr Pölzl kontrolliert Server und Alarmanlage per Fernzugriff.

Wir danken allen für den Einsatz in diesem Jahr und wünschen erholsame Tage.

Sankt Veit am Forst, am 04.11.2024

Gerhard Achleitner, Geschäftsführer          Stefan Uhl, Betriebsratsvorsitzender
""", pt=10.0, fusszeile=FUSS_AM)

# ---------------------------------------------------------------------------
# Lohn: Monatsübersichten (Serie), Endabrechnung, Schriftverkehr
# ---------------------------------------------------------------------------
ABTEILUNGEN = ["Werkstatt", "Montage", "Pulverbeschichtung und Lager", "Technik und Arbeitsvorbereitung",
               "Verwaltung", "Lehrlinge", "Geschäftsführung"]

# Endabrechnung Niederl: Werte werden auch in der Septemberübersicht verwendet
_N_LOHN = round(18.60 * 167, 2)                 # Monatslohn 3.106,20
_N_TAG = round(_N_LOHN / 21.67, 2)              # Tagessatz Urlaubsersatzleistung
_N_UEL = round(6 * _N_TAG, 2)
_N_UEL_SZ = round(_N_UEL / 6, 2)
_N_WR = round(_N_LOHN * 9 / 12, 2)              # Weihnachtsremuneration aliquot
_N_UZ_RUECK = round(_N_LOHN * 3 / 12, 2)        # zu viel erhaltener Urlaubszuschuss
_N_ZA = round(19.5 * 18.60 * 1.5, 2)            # Zeitguthaben mit Zuschlag
_N_SONDER = round(_N_UEL + _N_UEL_SZ + _N_WR - _N_UZ_RUECK, 2)
_G_JUB = round(21.80 * 167, 2)                  # Jubiläumsgeld Gschier, ein Monatslohn


def lohnuebersicht(monat, erstellt, koepfe, laufend, ueber, sonder, lst_satz, veraenderungen, auszahlung):
    z = [KOPF, "", f"# Lohn- und Gehaltsübersicht {monat}", "",
         f"Abrechnungsmonat: {monat} · erstellt am {erstellt} · Lohnbüro, M. Stradner",
         "Vertraulich. Nur für Geschäftsführung, kaufmännische Leitung und Steuerberatung Mag. Url & Partner.", "",
         "## 1. Bruttobezüge nach Abteilungen",
         "| Abteilung | Köpfe | Laufende Bezüge | Überstunden, Zulagen | Sonderzahlungen | Brutto gesamt |"]
    s_k = 0
    s = [0.0, 0.0, 0.0]
    for abt, k, l, u, so in zip(ABTEILUNGEN, koepfe, laufend, ueber, sonder):
        z.append(f"| {abt} | {k} | {eur(l)} | {eur(u)} | {eur(so)} | {eur(l + u + so)} |")
        s_k += k
        s = [s[0] + l, s[1] + u, s[2] + so]
    g = round(sum(s), 2)
    z.append(f"| Summe | {s_k} | {eur(s[0])} | {eur(s[1])} | {eur(s[2])} | {eur(g)} |")
    sv = round(g * 0.1712, 2)
    lst = round(g * lst_satz, 2)
    netto = round(g - sv - lst, 2)
    dg = [("Dienstgeberanteil Sozialversicherung", 0.2098), ("Dienstgeberbeitrag zum Familienlastenausgleichsfonds", 0.037),
          ("Zuschlag zum Dienstgeberbeitrag", 0.0034), ("Kommunalsteuer", 0.03), ("Betriebliche Vorsorgekasse", 0.0153)]
    z += ["", "## 2. Abzüge und Auszahlung",
          "| Position | Betrag EUR |",
          f"| Bruttobezüge gesamt | {eur(g)} |",
          f"| Dienstnehmeranteil Sozialversicherung | {eur(sv)} |",
          f"| Lohnsteuer | {eur(lst)} |",
          f"| Nettobezüge | {eur(netto)} |",
          "", "## 3. Lohnnebenkosten der Dienstgeberin", "| Position | Betrag EUR |"]
    neben = 0.0
    for name, satz in dg:
        b = round(g * satz, 2)
        neben += b
        z.append(f"| {name} | {eur(b)} |")
    z += [f"| Summe Lohnnebenkosten | {eur(neben)} |", f"| Personalaufwand gesamt | {eur(g + neben)} |", "",
          "## 4. Veränderungen und Besonderheiten im Monat"]
    z += [f"- {v}" for v in veraenderungen]
    z += ["", "## 5. Auszahlung", auszahlung]
    return "\n".join(z)


_KOEPFE = [16, 10, 5, 6, 6, 4, 1]
_LAUFEND = [55360.00, 37480.00, 14610.00, 27480.00, 21950.00, 4670.00, 7200.00]

dok(LOHN + "export (3).pdf", "pdf", lohnuebersicht(
    "Juni 2024", "26.06.2024", _KOEPFE, _LAUFEND,
    [3120.00, 5640.00, 410.00, 0.00, 180.00, 0.00, 0.00], list(_LAUFEND), 0.112,
    ["Urlaubszuschuss (13. Bezug) für alle 48 Beschäftigten mit dem Junilohn ausbezahlt, Höhe jeweils ein laufender Monatsbezug.",
     "Keine Eintritte, keine Austritte.",
     "Krankenstände: 31 Arbeitstage, davon 14 Tage ein Langzeitkrankenstand in der Werkstatt.",
     "Zwei Lehrlinge im Berufsschullehrgang (Internatskosten 412,00 EUR direkt an die Schule bezahlt)."],
    "Überweisung am 27.06.2024 vom Konto bei der Volksbank Murfeld, Valuta 28.06.2024. Abgaben an ÖGK und Finanzamt fällig am 15.07.2024."),
    pt=9.5, fusszeile=FUSS_AM, nn=True)

dok(LOHN + "Lohnuebersicht_2024-07.pdf", "pdf", lohnuebersicht(
    "Juli 2024", "29.07.2024", [17, 10, 6, 6, 6, 4, 1],
    [56500.00, 37480.00, 15750.00, 27480.00, 21950.00, 4670.00, 7200.00],
    [4870.00, 7910.00, 620.00, 0.00, 240.00, 0.00, 0.00], [0.00] * 7, 0.148,
    ["Zwei Ferialpraktikanten ab 08.07.2024: Simon Rauch (Werkstatt, bis 02.08.) und Lena Haring (Lager, bis 30.08.). Damit 50 abgerechnete Personen.",
     "Hohe Überstunden in der Montage wegen Wohnanlage Sonnleiten, Haus 1 (Fertigstellung vor dem Bezug).",
     "Krankenstände: 19 Arbeitstage.",
     "Kollektivvertragliche Vorrückung von zwei Angestellten (Technik) ist in den laufenden Bezügen ab August enthalten, nicht in diesem Monat."],
    "Überweisung am 30.07.2024, Valuta 31.07.2024. Abgaben fällig am 16.08.2024."),
    pt=9.5, fusszeile=FUSS_AM)

dok(LOHN + "Lohnuebersicht_2024-08.pdf", "pdf", lohnuebersicht(
    "August 2024", "28.08.2024", [17, 10, 6, 6, 6, 4, 1],
    [55490.00, 37480.00, 16030.00, 27690.00, 21950.00, 4670.00, 7200.00],
    [2240.00, 4380.00, 300.00, 0.00, 0.00, 0.00, 0.00], [21.67, 0.00, 236.67, 0.00, 0.00, 0.00, 0.00], 0.148,
    ["Ferialpraktikant Simon Rauch bis 02.08. aliquot abgerechnet, Lena Haring bis 30.08. Anteilige Sonderzahlungen der Praktikanten ausbezahlt.",
     "Vorrückung von zwei Angestellten in der Technik (zusammen 210,00 EUR monatlich).",
     "Erstmals Abzug aus einer gerichtlichen Lohnpfändung bei einem Arbeiter der Werkstatt berücksichtigt; Berechnung des unpfändbaren Freibetrags liegt im Personalakt.",
     "Krankenstände: 12 Arbeitstage. Viele Urlaube, daher weniger Überstunden."],
    "Überweisung am 29.08.2024, Valuta 30.08.2024. Abgaben fällig am 16.09.2024."),
    pt=9.5, fusszeile=FUSS_AM)

dok(LOHN + "Lohnuebersicht_2024-09.pdf", "pdf", lohnuebersicht(
    "September 2024", "26.09.2024", [16, 10, 5, 6, 6, 5, 1],
    [55360.00, 37480.00, 14610.00, 27690.00, 21950.00, 5520.00, 7200.00],
    [3460.00, round(9870.00 + _N_ZA, 2), 380.00, 0.00, 520.00, 0.00, 0.00],
    [0.00, _N_SONDER, 0.00, 0.00, 0.00, 0.00, 0.00], 0.148,
    ["Eintritt Lehrling Jana Wölfl (Metalltechnik, 1. Lehrjahr) am 02.09.2024. Damit fünf Lehrlinge und 49 abgerechnete Personen.",
     "Austritt Christoph Niederl (Montage) mit 30.09.2024. Endabrechnung mit Urlaubsersatzleistung für sechs Tage, aliquoter Weihnachtsremuneration und Auszahlung von 19,5 Stunden Zeitguthaben in diesem Monat enthalten.",
     "Überstunden Montage hoch wegen Hallenzubau Kernstock (KW 38 mit Samstag).",
     "Mehrarbeit im Lohnbüro wegen Umstellung auf das neue Lohnportal (520,00 EUR in der Verwaltung).",
     "Krankenstände: 17 Arbeitstage."],
    "Überweisung am 27.09.2024, Valuta 30.09.2024. Abgaben fällig am 15.10.2024."),
    pt=9.5, fusszeile=FUSS_AM)

dok(LOHN + "Lohnuebersicht_2024-10.pdf", "pdf", lohnuebersicht(
    "Oktober 2024", "24.10.2024", [16, 10, 5, 6, 6, 5, 1],
    [55360.00, 36830.00, 14610.00, 27690.00, 21950.00, 5520.00, 7200.00],
    [2980.00, 8140.00, 350.00, 0.00, 310.00, 0.00, 0.00],
    [0.00, _G_JUB, 0.00, 0.00, 0.00, 0.00, 0.00], 0.148,
    ["Eintritt Mario Hasenhüttl (Monteur) am 07.10.2024, im ersten Monat aliquot abgerechnet. 49 abgerechnete Personen.",
     f"Jubiläumsgeld für 25 Dienstjahre an Anton Gschier (Stichtag 04.10.1999) in Höhe eines Monatslohns von {eur(_G_JUB)} EUR ausbezahlt.",
     "Abrechnung auf Wunsch des Lohnbüros um drei Tage vorgezogen.",
     "Ein Langzeitkrankenstand in der Pulverbeschichtung seit 21.10., Entgeltfortzahlung läuft.",
     "Krankenstände: 24 Arbeitstage."],
    "Überweisung am 25.10.2024, Valuta 28.10.2024. Abgaben fällig am 15.11.2024."),
    pt=9.5, fusszeile=FUSS_AM)

_N_SEPT = round(_N_LOHN + 10.5 * 18.60 * 1.5, 2)
_N_BRUTTO = round(_N_SEPT + _N_ZA + _N_SONDER, 2)
dok(LOHN + "Endabrechnung_Niederl_2024-09.pdf", "pdf", KOPF + f"""

# Endabrechnung zum Austritt

Dienstnehmer: Christoph Niederl · Personalnummer 1044 · Versicherungsnummer 3907 060791
Eintritt: 03.09.2018 · Austritt: 30.09.2024 · Beendigungsart: Lösung durch den Dienstnehmer
Einstufung: Kollektivvertrag Arbeiter Metallgewerbe, Lohngruppe 3 · Stundenlohn 18,60 EUR · Monatslohn {eur(_N_LOHN)} EUR (167 Stunden)

## Bezüge September 2024
| Lohnart | Menge | Satz EUR | Betrag EUR |
| Monatslohn September | 1 | {eur(_N_LOHN)} | {eur(_N_LOHN)} |
| Überstunden September mit 50 % Zuschlag | 10,5 h | 27,90 | {eur(10.5 * 27.90)} |
| Auszahlung Zeitguthaben mit 50 % Zuschlag | 19,5 h | 27,90 | {eur(_N_ZA)} |
| Urlaubsersatzleistung | 6 Tage | {eur(_N_TAG)} | {eur(_N_UEL)} |
| Sonderzahlungsanteil zur Urlaubsersatzleistung | | | {eur(_N_UEL_SZ)} |
| Weihnachtsremuneration aliquot für 9 Monate | 9/12 | {eur(_N_LOHN)} | {eur(_N_WR)} |
| Rückverrechnung Urlaubszuschuss für 3 Monate | 3/12 | {eur(_N_LOHN)} | - {eur(_N_UZ_RUECK)} |
| Bruttobezug gesamt | | | {eur(_N_BRUTTO)} |

## Erläuterungen
Der Urlaubszuschuss wurde im Juni 2024 in voller Höhe ausbezahlt. Da das Dienstverhältnis vor dem Jahresende endet, wird laut Kollektivvertrag der auf die Monate Oktober bis Dezember entfallende Teil rückverrechnet.
Urlaub: Anspruch im laufenden Urlaubsjahr 19 Tage aliquot zuzüglich ein Tag Übertrag, verbraucht 14 Tage, offen 6 Tage. Die Urlaubsersatzleistung verlängert die Pflichtversicherung bis 08.10.2024.
Taggelder aus KW 38 und KW 39 wurden mit der Reiseabrechnung September gesondert überwiesen.

## Rückgabe und Unterlagen
Werkzeugkiste Nr. 14, Auffanggurt mit Verbindungsmittel, Helm, Zutrittskarte und Fahrzeugschlüssel wurden am 30.09.2024 vollständig zurückgegeben (Übernahme A. Gschier). Kein Abzug.
Mit der Endabrechnung erhält Herr Niederl: Abmeldung bei der ÖGK, Lohnzettel, Arbeitsbescheinigung, Dienstzeugnis, Information der Vorsorgekasse.

Die Nettoauszahlung erfolgt am 27.09.2024 auf das bekannt gegebene Konto.

Sankt Veit am Forst, am 26.09.2024 · Monika Stradner, Lohnverrechnung
""", pt=9.5, fusszeile=FUSS_AM)

dok(LOHN + "scan_0455.pdf", "scan", """
>> Bezirksgericht Murfeld
>> Gerichtsgasse 2, 8470 Murfeld
>> Abteilung 12 · Tel. 03452 555 300

>> Aktenzeichen: 12 E 2317/24k
>> (bitte in allen Eingaben anführen)

An die Drittschuldnerin
Achleitner Metallbau GmbH
Industriestraße 8
8472 Sankt Veit am Forst

# Exekutionsbewilligung und Zahlungsverbot

Betreibende Partei: Murtaler Versandhandel GmbH, Lagerstraße 5, 8470 Murfeld
Verpflichtete Partei: Hannes Trummer, geboren am 16.09.1982, Siedlungsweg 7, 8473 Weitenbach
Wegen: 3.846,20 EUR samt 4 % Zinsen seit 01.02.2024 und Kosten von 412,36 EUR

Auf Grund des vollstreckbaren Zahlungsbefehls des Bezirksgerichts Murfeld vom 14.05.2024, 3 C 418/24p, wird der betreibenden Partei die Exekution durch Pfändung und Überweisung der Forderung bewilligt, die der verpflichteten Partei gegen die Drittschuldnerin an Arbeitseinkommen oder sonstigen wiederkehrenden Bezügen zusteht.

!! Zahlungsverbot
Der Drittschuldnerin wird verboten, den pfändbaren Teil der Bezüge an die verpflichtete Partei auszuzahlen. Der pfändbare Teil ist nach der Existenzminimum-Verordnung in der geltenden Fassung zu berechnen und bis zur Tilgung der Forderung an die betreibende Partei zu überweisen: IBAN AT51 9999 4400 0031 7782, Verwendungszweck 12 E 2317/24k.

!! Drittschuldnererklärung
Die Drittschuldnerin hat binnen vier Wochen ab Zustellung zu erklären, ob und in welcher Höhe sie die Forderung als begründet anerkennt, ob andere Personen Ansprüche auf die Bezüge erheben, ob Unterhaltspflichten bekannt sind und ob die Bezüge bereits für andere Gläubiger gepfändet sind. Für die Erklärung gebührt ein Kostenersatz von 35,00 EUR, der von den überwiesenen Beträgen einbehalten werden darf.

Eine Kündigung oder Benachteiligung der verpflichteten Partei wegen dieser Pfändung ist unzulässig.

Bezirksgericht Murfeld, am 18.07.2024
Mag. Renate Fuchshofer, Rechtspflegerin
""", guete="fax", nn=True, stempel="EINGELANGT|23. Juli 2024|Lohnbüro vertraulich", stempel_pos=(0.5, 0.88))

# Ziel einer umschriebenen Frage: Erfolgsprämie
dok(LOHN + "Erfolgspraemie_2024_Information.docx", "docx", """
# Erfolgsprämie 2024

Information der Geschäftsführung an alle Mitarbeiterinnen und Mitarbeiter, 11.03.2024

Wie in den beiden vergangenen Jahren wollen wir die Belegschaft am Ergebnis des Unternehmens beteiligen. Mit dem Betriebsrat wurde für 2024 folgende Regelung vereinbart.

## Voraussetzung
Eine Erfolgsprämie wird ausbezahlt, wenn das Ergebnis vor Steuern laut vorläufiger Erfolgsrechnung zum 30.09.2024 mindestens 4,0 Prozent des Umsatzes der ersten drei Quartale erreicht. Maßgeblich ist die Auswertung der Steuerberatung, die bis Ende Oktober vorliegt. Liegt das Ergebnis darunter, entfällt die Prämie zur Gänze.

## Höhe
| Ergebnis in Prozent des Umsatzes | Prämie bei Vollzeit EUR |
| ab 4,0 | 400,00 |
| ab 5,0 | 600,00 |
| ab 6,0 | 800,00 |
Teilzeitkräfte erhalten die Prämie im Verhältnis ihrer Wochenstunden, Lehrlinge einheitlich 150,00 EUR. Wer im Lauf des Jahres eingetreten ist, erhält für jeden vollen Monat ein Zwölftel.

## Zuschlag für unfallfreies Arbeiten
Bleibt der gesamte Betrieb von 01.01. bis 31.10.2024 ohne meldepflichtigen Arbeitsunfall, erhöht sich die Prämie für alle um 100,00 EUR. Stand heute: kein meldepflichtiger Unfall seit 14.09.2023.

## Auszahlung
Die Prämie wird mit dem Novemberlohn überwiesen. Sie ist bis zu 3.000,00 EUR im Kalenderjahr als Mitarbeitergewinnbeteiligung von der Lohnsteuer befreit; Beiträge zur Sozialversicherung fallen an. Anspruch hat, wer am 30.11.2024 in einem aufrechten, ungekündigten Dienstverhältnis steht.

## Kein Rechtsanspruch für die Zukunft
Die Prämie ist eine freiwillige Leistung für das Jahr 2024. Aus der wiederholten Gewährung entsteht kein Anspruch für folgende Jahre.

Fragen beantworten Frau Stradner im Personalbüro und Herr Uhl vom Betriebsrat.

Gerhard Achleitner · Mag. Sabine Achleitner-Roth
""", autor="S. Achleitner-Roth", titel="Erfolgsprämie 2024")

dok(LOHN + "Info_KV-Erhoehung_2025.pdf", "pdf", KOPF + """

# Information: Kollektivvertragsabschluss 2025

An alle Arbeiterinnen und Arbeiter sowie Lehrlinge · Personalbüro, 18.12.2024

Die Kollektivvertragsparteien haben sich auf den Abschluss für das Metallgewerbe geeinigt. Ab 01.01.2025 gilt:

## Löhne
- Die kollektivvertraglichen Mindestlöhne steigen um 4,9 Prozent.
- Die tatsächlich bezahlten Löhne (Ist-Löhne) steigen um 4,5 Prozent. Überzahlungen bleiben in ihrer Höhe aufrecht.
- Zulagen (Schmutz-, Erschwernis- und Gefahrenzulage, Montagezulage) steigen um 4,5 Prozent.

## Mindestlöhne je Stunde ab 01.01.2025
| Lohngruppe | bisher EUR | neu EUR |
| 1 Spitzenfacharbeiter | 19,52 | 20,48 |
| 2 Qualifizierter Facharbeiter | 17,94 | 18,82 |
| 3 Facharbeiter | 16,71 | 17,53 |
| 4 Besonders qualifizierter Arbeitnehmer | 14,90 | 15,63 |
| 5 Qualifizierter Arbeitnehmer | 13,76 | 14,43 |
| 6 Arbeitnehmer ohne Zweckausbildung | 12,98 | 13,62 |

## Lehrlingseinkommen je Monat ab 01.01.2025
| Lehrjahr | bisher EUR | neu EUR |
| 1. Lehrjahr | 850,00 | 900,00 |
| 2. Lehrjahr | 1.060,00 | 1.115,00 |
| 3. Lehrjahr | 1.380,00 | 1.450,00 |
| 4. Lehrjahr | 1.820,00 | 1.910,00 |

## Aufwandsentschädigungen
Das Taggeld bleibt mit 30,00 EUR unverändert. Die übrigen Sätze der betrieblichen Reise- und Montagerichtlinie werden zum Jahreswechsel überprüft; die neue Fassung wird im Jänner ausgehängt.

## Was bedeutet das für mich?
Der neue Stundenlohn steht auf der Jännerabrechnung, die Ende Jänner im Lohnportal abrufbar ist. Wer ein Beispiel für sich durchgerechnet haben möchte, kommt bitte ab 08.01.2025 ins Personalbüro. Der Abschluss für die Angestellten folgt gesondert.

Monika Stradner, Lohnverrechnung
""", pt=10.0, fusszeile=FUSS_AM)

dok(LOHN + "Reiseabrechnung_Gschier_2024-10.pdf", "pdf", KOPF + """

# Reiseabrechnung

>> Belegnummer: RK-2024-10-006

Name: Anton Gschier · Personalnummer 1003 · Montagepartie 1
Reiseziel: Weingut Tschermonegg, Verkostungspavillon (P-2024-033)
Zweck: Montage Stahlrahmen und Pfosten-Riegel-Fassade
Abfahrt Betrieb: Dienstag, 08.10.2024, 5:45 Uhr · Rückkehr Betrieb: Freitag, 11.10.2024, 12:10 Uhr
Fahrzeug: Partiewagen MF 555 AM 3 und Lkw mit Ladekran (kein Kilometergeld)

## Taggeld
| Tag | Abwesenheit | Satz EUR | Betrag EUR |
| Di 08.10.2024 | über 11 Stunden | 30,00 | 30,00 |
| Mi 09.10.2024 | ganztägig | 30,00 | 30,00 |
| Do 10.10.2024 | ganztägig | 30,00 | 30,00 |
| Fr 11.10.2024 | über 11 Stunden (ab 0:00 Uhr gerechnet) | 30,00 | 30,00 |
| Summe Taggeld | | | 120,00 |

## Nächtigung
Drei Nächte im Gasthof Zur Weinlaube, Doppelzimmer zur Einzelbenutzung, mit Frühstück. Die Sammelrechnung für vier Personen (1.032,00 EUR) wurde vom Betrieb direkt bezahlt. Daher kein Nächtigungsgeld.

## Barauslagen
| Beleg | Betrag EUR |
| Trennscheiben 125 mm, 10 Stück, Lagerhaus am Ort (Beleg 1) | 23,80 |
| Parkgebühr Zufahrt Altstadt, Materialabholung (Beleg 2) | 4,50 |
| Summe Barauslagen | 28,30 |

!! Auszahlungsbetrag: 148,30 EUR

Die Abrechnungen von Draxler, Kurzmann und Hasenhüttl für dieselbe Reise tragen die Belegnummern RK-2024-10-007 bis RK-2024-10-009 (nur Taggeld, je 120,00 EUR).

Eingereicht am 14.10.2024, A. Gschier
Sachlich geprüft: M. Prettenthaler, 15.10.2024
Angewiesen mit dem Oktoberlohn: M. Stradner
""", pt=10.0, fusszeile=FUSS_AM)

# Ziel einer umschriebenen Frage: Förderzusage des AMS
dok(LOHN + "AMS_Mitteilung_Hasenhuettl.pdf", "scan", """
>> Arbeitsmarktservice Murfeld
>> Service für Unternehmen
>> Bahnhofplatz 6, 8470 Murfeld
>> Tel. 03452 555 720

Achleitner Metallbau GmbH
z. Hd. Frau Monika Stradner
Industriestraße 8
8472 Sankt Veit am Forst

>> Geschäftszahl: EB-6104-2024-00871
>> Murfeld, am 02.10.2024

!! Mitteilung über die Gewährung einer Eingliederungsbeihilfe

Sehr geehrte Frau Stradner,

auf Grund Ihres Begehrens vom 23.09.2024 und des Beratungsgesprächs vom 19.09.2024 wird Ihrem Unternehmen für die Beschäftigung von

Herrn Mario Hasenhüttl, geboren am 03.04.1972,

eine Eingliederungsbeihilfe zuerkannt. Herr Hasenhüttl war seit 11.01.2023 beim Arbeitsmarktservice als arbeitslos vorgemerkt und gehört damit zum förderbaren Personenkreis (Vormerkdauer über zwölf Monate, Lebensalter über 50).

| Angabe | Wert |
| Förderzeitraum | 07.10.2024 bis 06.04.2025 (6 Monate) |
| Wochenstunden | 38,5 |
| Bruttoentgelt laut Dienstvertrag | 3.050,00 EUR monatlich |
| Pauschale für Nebenkosten (50 %) | 1.525,00 EUR |
| Bemessungsgrundlage | 4.575,00 EUR |
| Beihilfe (40 % der Bemessungsgrundlage) | 1.830,00 EUR monatlich |
| Höchstbetrag für den gesamten Zeitraum | 10.980,00 EUR |

Die Beihilfe wird monatlich im Nachhinein ausbezahlt, sobald Sie über das eAMS-Konto den Lohnnachweis übermittelt haben. Die Schlussabrechnung ist bis längstens drei Monate nach dem Ende des Förderzeitraums vorzulegen.

Bitte beachten Sie: Wird das Dienstverhältnis während des Förderzeitraums beendet, ist das dem Arbeitsmarktservice binnen einer Woche zu melden. Die Beihilfe gebührt dann nur bis zum letzten Tag der Beschäftigung. Eine Behaltefrist nach dem Ende der Förderung besteht nicht. Auf die Beihilfe besteht kein Rechtsanspruch.

Mit freundlichen Grüßen

Ingrid Mostögl
Beraterin, Service für Unternehmen
""", stempel="EINGELANGT|04. Okt. 2024|Personalbüro", stempel_pos=(0.08, 0.86))

# ---------------------------------------------------------------------------
# Bewerbungen und Stellenanzeigen
# ---------------------------------------------------------------------------
dok(BEW + "Stellenanzeige_Schweisser_2024.pdf", "pdf", KOPF + """

# Schweißer/in für Stahlbau (Vollzeit)

!! Stellenanzeige · Kennzahl AM-2024-06 · veröffentlicht am 03.06.2024

Wir sind ein Familienbetrieb mit 48 Leuten und bauen Hallen, Stiegen, Brücken, Balkone und Fassaden aus Stahl. Unsere Werkstatt in Sankt Veit am Forst ist nach EN 1090 zertifiziert. Weil die Auftragsbücher voll sind und ein Kollege in Pension geht, suchen wir ab sofort Verstärkung in der Schweißerei.

## Ihre Aufgaben
- MAG-Schweißen (Verfahren 135) von Trägern, Stützen, Rahmen und Stiegenwangen aus Baustahl
- WIG-Schweißen (Verfahren 141) von Geländern und Handläufen aus Edelstahl
- Heften und Zusammenbauen nach Zeichnung, Richten
- Sichtprüfung der eigenen Nähte
- gelegentlich Montageschweißungen auf der Baustelle

## Das bringen Sie mit
- Lehrabschluss als Metalltechniker/in, Schlosser/in oder gleichwertige Praxis
- gültige Schweißerprüfung nach EN ISO 9606-1 oder die Bereitschaft, sie bei uns abzulegen
- sicheres Lesen von Werkstattzeichnungen
- Staplerschein und Kranschein von Vorteil
- Deutsch für die Verständigung in der Werkstatt

## Das bieten wir
- Lohn laut Kollektivvertrag Metallgewerbe, Lohngruppe 2, mindestens 17,94 EUR brutto je Stunde; je nach Erfahrung und Prüfungen deutliche Überzahlung (bisher bezahlen wir Schweißern zwischen 19,00 und 21,50 EUR)
- Schweißerzulage von 0,85 EUR je Stunde bei gültiger Prüfung
- Vier-Tage-Woche in der Werkstatt in Erprobung, Freitag ab Mittag immer frei
- moderne Stromquellen mit Absaugbrennern, Frischlufthelme, helle und geheizte Halle
- Schweißerprüfungen und Weiterbildung auf Firmenkosten, bis zum Schweißwerkmeister
- Arbeitskleidung mit Waschservice, Essensbons, Erfolgsprämie

## Bewerbung
Schicken Sie uns einen kurzen Lebenslauf und Ihre Prüfbescheinigungen an personal@achleitner-metallbau.example oder rufen Sie Frau Monika Stradner an: 03453 555 40-14. Gern können Sie auch einfach zum Probeschweißen vorbeikommen, jeden Donnerstag ab 13 Uhr nach telefonischer Anmeldung bei Werkstattleiter Elvir Hodžić.
""", pt=10.0, fusszeile=FUSS_AM)

dok(BEW + "Stellenanzeige_Konstrukteur_Stahlbau.docx", "docx", """
# Konstrukteur/in Stahlbau (m/w/d)

Stellenanzeige · Kennzahl AM-2024-11 · Entwurf für Tageszeitung und Jobportal, Erscheinen ab 09.11.2024

Für unser technisches Büro in Sankt Veit am Forst suchen wir eine Konstrukteurin oder einen Konstrukteur in Vollzeit. Teilzeit ab 30 Stunden ist möglich.

## Aufgaben
- Erstellen von Übersichts-, Werkstatt- und Montageplänen für Stahltragwerke, Stiegen und Geländer in 3D (Tekla Structures)
- Detaillieren von Anschlüssen in Abstimmung mit dem Statikbüro
- Stücklisten, NC-Daten für Säge, Bohranlage und Plasmaschneidtisch
- Abstimmung mit Projektleitung, Arbeitsvorbereitung und Werkstatt
- Naturmaße auf der Baustelle nehmen, gelegentlich mit dem Tachymeter

## Anforderungen
- HTL Maschinenbau, Bautechnik oder Lehre als Technische/r Zeichner/in mit Berufserfahrung im Stahl- oder Metallbau
- sicherer Umgang mit einem 3D-Stahlbauprogramm, bevorzugt Tekla; Umsteiger werden eingeschult
- Kenntnis der EN 1090 und der üblichen Verbindungsmittel
- genaue, selbständige Arbeitsweise

## Angebot
- Gehalt laut Kollektivvertrag für Angestellte im Metallgewerbe, Verwendungsgruppe IV, ab 3.310,00 EUR brutto monatlich; Überzahlung je nach Qualifikation, bei einschlägiger Erfahrung sind 3.800,00 bis 4.400,00 EUR realistisch
- Gleitzeit, bis zu zwei Tage Homeoffice nach der Einarbeitung
- zwei Bildschirme, leistungsfähige Arbeitsstation, eigene Lizenz
- kurze Wege: Büro und Werkstatt liegen Tür an Tür

Bewerbungen bis 06.12.2024 an Frau Monika Stradner, personal@achleitner-metallbau.example. Fachliche Auskünfte gibt Ing. Thomas Wurzinger, Durchwahl 21.
""", autor="M. Stradner", titel="Stellenanzeige Konstrukteur")

dok(BEW + "Vacancy_Welder_EURES.docx", "docx", """
# Structural steel welder / fitter (m/f/d)

Job vacancy for the EURES job mobility portal · Reference AM-2024-06-EN · Posted 17 June 2024

Employer: Achleitner Metallbau GmbH, Industriestraße 8, 8472 Sankt Veit am Forst, Styria, Austria
Number of posts: 2 · Contract: permanent, full-time (38.5 hours per week) · Start: as soon as possible

## About us
We are a family-owned steel construction company with 48 employees. We fabricate and erect steel frames for industrial buildings, staircases, footbridges, balconies and façades. Our workshop is certified to EN 1090 (EXC2) and ISO 9001.

## Your tasks
- MAG welding (135) of beams, columns and frames in structural steel S235 and S355
- TIG welding (141) of stainless steel balustrades
- fitting and tack welding from workshop drawings
- occasional site welding in Austria

## Requirements
- completed vocational training as a metalworker or at least three years of experience as a welder in steel construction
- valid welder qualification test certificate to EN ISO 9606-1 (135, at least fillet welds; butt welds are an advantage)
- ability to read technical drawings
- basic German (level A2) or good English; we pay for a German course at the adult education centre in Murfeld
- EU/EEA citizenship or a valid Austrian work permit

## What we offer
- gross hourly wage between EUR 19.50 and EUR 22.00 depending on qualifications, paid 14 times a year in accordance with the Austrian collective agreement for the metal trades
- welding allowance of EUR 0.85 per hour
- furnished company flat in Sankt Veit am Forst for the first six months at a rent of EUR 320 per month including heating
- one paid flight or train journey home per quarter during the first year
- work clothing, modern equipment, paid renewal of welder qualifications

## How to apply
Please send your CV and copies of your welding certificates in English or German to personal@achleitner-metallbau.example, for the attention of Ms Monika Stradner. Interviews can be held by video call. A two-day paid trial at our workshop is part of the selection process; travel costs for the trial are reimbursed up to EUR 300.
""", autor="M. Stradner", titel="Vacancy welder")

dok(BEW + "Bewerbung_Strohmaier_Mail.txt", "txt", """Von: Michael Strohmaier <m.strohmaier@postfach-murfeld.example>
An: personal@achleitner-metallbau.example
Datum: Do, 14.11.2024
Betreff: Bewerbung als Konstrukteur Stahlbau, Kennzahl AM-2024-11
Anhänge: Lebenslauf_Strohmaier.pdf, Zeugnisse.pdf

Sehr geehrte Frau Stradner,

in der Wochenendausgabe habe ich Ihre Anzeige gelesen und bewerbe mich um die Stelle als Konstrukteur im Stahlbau.

Ich bin 34 Jahre alt, habe 2010 an der HTL für Bautechnik maturiert und arbeite seit elf Jahren als Stahlbaukonstrukteur, die letzten sieben davon bei einem Hallenbauer in der Obersteiermark. Dort zeichne ich Hallen bis 40 m Spannweite, Bühnen und Stiegen in Tekla Structures und betreue die NC-Daten für die Säge-Bohr-Anlage. Seit drei Jahren bin ich außerdem für die Einschulung neuer Kollegen im Programm zuständig.

Warum ich wechseln möchte: Wir sind vor zwei Jahren nach Weitenbach gezogen, und ich fahre derzeit jeden Tag 70 Minuten in eine Richtung. Zu Ihnen wären es zwölf. Außerdem reizt mich die Mischung aus Tragwerken und feineren Arbeiten wie Geländern und Fassaden, die es bei meinem jetzigen Arbeitgeber nicht gibt.

Meine Kündigungsfrist beträgt drei Monate zum Quartalsende. Ein Eintritt wäre daher mit 01.04.2025 möglich, bei einvernehmlicher Lösung vielleicht früher.

Für ein Gespräch stehe ich ab 16 Uhr oder an einem Freitagnachmittag gern zur Verfügung. Sie erreichen mich unter 0664 555 81 37.

Mit freundlichen Grüßen
Michael Strohmaier
Am Kogel 5, 8473 Weitenbach
""")

# Ziel einer umschriebenen Frage: Absage an einen Bewerber
dok(BEW + "neu (2).docx", "docx", brief(
    AM, ["Herrn", "Armin Seidl", "Josef-Krainer-Gasse 19/4", "8020 Graz"], "Sankt Veit am Forst, 20.12.2024",
    "Ihre Bewerbung als Konstrukteur Stahlbau (Kennzahl AM-2024-11)",
    ["Sehr geehrter Herr Seidl,",
     "vielen Dank für Ihre Bewerbung und für das ausführliche Gespräch am 05.12.2024 in unserem Haus. Wir haben uns gefreut, Sie kennenzulernen, und wissen zu schätzen, dass Sie dafür eigens aus Graz angereist sind.",
     "Auf unsere Anzeige haben sich neun Personen gemeldet, drei haben wir zu einem Gespräch eingeladen. Die Entscheidung ist uns nicht leicht gefallen. Wir müssen Ihnen heute leider mitteilen, dass wir die Stelle mit einem anderen Bewerber besetzen, der bereits mehrere Jahre mit unserem 3D-Programm arbeitet und in der Nähe wohnt.",
     "Das ist kein Urteil über Ihre Fähigkeiten. Ihre Erfahrung im Anlagenbau und Ihre Arbeitsproben haben uns beeindruckt. Wenn Sie einverstanden sind, behalten wir Ihre Unterlagen zwölf Monate in Evidenz und melden uns, sobald im Büro oder in der Arbeitsvorbereitung eine passende Stelle frei wird. Geben Sie uns dazu bitte bis 17.01.2025 kurz Bescheid; ohne Ihre Zustimmung löschen wir die Unterlagen nach sechs Monaten.",
     "Die Fahrtkosten für das Gespräch ersetzen wir Ihnen wie besprochen. Der Betrag von 46,20 EUR wird in den nächsten Tagen auf Ihr Konto überwiesen.",
     "Für Ihren weiteren Weg wünschen wir Ihnen alles Gute."],
    "Mit freundlichen Grüßen\n\nMonika Stradner\nPersonalbüro\nAchleitner Metallbau GmbH"),
    autor="M. Stradner", titel="", nn=True)

# Ziel einer umschriebenen Frage: Vergleich der Bewerber
dok(BEW + "Dokument7.docx", "docx", """
# Bewerbervergleich Konstrukteur/in Stahlbau (AM-2024-11)

Interne Unterlage für GA, SAR und TW · erstellt von M. Stradner am 09.12.2024 · streng vertraulich

Neun Bewerbungen sind eingelangt. Nach der Vorauswahl durch Ing. Wurzinger fanden Gespräche mit folgenden Personen statt.

| Kriterium | Michael Strohmaier | Daniela Pucher | Armin Seidl |
| Gespräch am | 29.11.2024 | 03.12.2024 | 05.12.2024 |
| Ausbildung | HTL Bautechnik | Lehre Konstrukteurin, Werkmeisterschule | HTL Maschinenbau |
| Erfahrung Stahlbau | 11 Jahre, Hallenbau | 6 Jahre, Schlosserei mit 12 Leuten | 4 Jahre Anlagenbau, wenig Hochbau |
| Tekla Structures | 7 Jahre, schult selbst ein | keine, bisher 2D und Advance Steel | 2 Jahre |
| EN 1090 | gut | gut, war QM-Beauftragte | Grundkenntnisse |
| Gehaltsvorstellung brutto | 4.200,00 EUR | 3.900,00 EUR | 4.600,00 EUR |
| Wochenstunden | 38,5 | 30 bis 32 gewünscht | 38,5 |
| Frühester Eintritt | 01.04.2025, eventuell 01.03. | 01.02.2025 | 01.01.2025 |
| Wohnort | Weitenbach (12 Minuten) | Murfeld (20 Minuten) | Graz (55 Minuten) |
| Probearbeit (Anschluss Stütze/Riegel in 2 Stunden) | fehlerfrei, sauber bemaßt | zwei Maßfehler, gute Stückliste | nicht fertig geworden |

## Eindruck aus den Gesprächen
Strohmaier: ruhig, sehr sicher im Programm, kennt die Säge-Bohr-Anlage desselben Herstellers. Wechselt wegen des Arbeitswegs. Fragt gezielt nach Geländern und Fassaden, dort hat er wenig Praxis.
Pucher: praktisch veranlagt, kommt aus der Werkstatt, hätte bei Hodžić sofort Rückhalt. Teilzeit wegen Kinderbetreuung. Müsste Tekla von Grund auf lernen (Einschulung rund 3.500 EUR und drei Monate).
Seidl: fachlich breit, starkes Auftreten, aber deutlich über unserem Rahmen und möchte mittelfristig in die Projektleitung. Pendelt täglich aus Graz.

## Empfehlung
1. Strohmaier, Angebot 4.150,00 EUR mit Zusage einer Anpassung nach zwölf Monaten.
2. Pucher als zweite Kraft im Auge behalten: Sobald Prettenthaler Entlastung in der Geländerkonstruktion braucht, wäre sie mit 30 Stunden ideal.
3. Seidl absagen.

## Entscheidung
Besprechung am 12.12.2024: GA und TW folgen der Empfehlung. Strohmaier hat am 16.12. telefonisch zugesagt, Eintritt 01.03.2025 nach einvernehmlicher Lösung beim bisherigen Arbeitgeber. Dienstvertrag bis 10.01.2025 vorbereiten.
""", autor="M. Stradner", titel="", nn=True)

# ---------------------------------------------------------------------------
# Betriebsvereinbarungen und Betriebsrat
# ---------------------------------------------------------------------------
dok(BVO + "BV_Gleitzeit_2023.pdf", "pdf", """
# Betriebsvereinbarung über die gleitende Arbeitszeit

abgeschlossen zwischen der Achleitner Metallbau GmbH, vertreten durch den Geschäftsführer Gerhard Achleitner, und dem Betriebsrat der Achleitner Metallbau GmbH, vertreten durch den Vorsitzenden Stefan Uhl

BV Nr. 2/2023 · gültig ab 01.07.2023 · ersetzt die Regelung vom 12.03.2015

## Präambel
Die gleitende Arbeitszeit soll es den Beschäftigten im Büro ermöglichen, Beginn und Ende ihrer täglichen Arbeit innerhalb eines vereinbarten Rahmens selbst zu bestimmen und so Beruf, Familie und persönliche Vorhaben besser zu vereinbaren. Zugleich muss der Betrieb für Kundschaft, Baustellen und Werkstatt verlässlich besetzt sein. Diese Vereinbarung legt dafür die Spielregeln fest. Sie beruht auf § 4b des Arbeitszeitgesetzes und § 97 Abs. 1 Z 2 des Arbeitsverfassungsgesetzes.

## § 1 Geltungsbereich
(1) Diese Betriebsvereinbarung gilt für alle Angestellten der Bereiche Verwaltung, Einkauf, Technik und Arbeitsvorbereitung am Standort Industriestraße 8.
(2) Sie gilt nicht für die Werkstatt, die Montage und die Pulverbeschichtung, deren Arbeitszeit sich nach den Schicht- und Einsatzplänen richtet, sowie nicht für Lehrlinge bis zur Vollendung des 18. Lebensjahres.
(3) Für Teilzeitkräfte gilt sie sinngemäß nach Maßgabe von § 9.
(4) Leitende Angestellte, denen maßgebliche Führungsaufgaben selbstverantwortlich übertragen sind, nehmen an der Zeiterfassung teil, die Bestimmungen über Zeitguthaben finden auf sie jedoch keine Anwendung.

## § 2 Begriffe
(1) Normalarbeitszeit ist die Arbeitszeit von 38,5 Stunden in der Woche laut Kollektivvertrag.
(2) Fiktive Normalarbeitszeit ist jene Verteilung, die für bezahlte Abwesenheiten wie Urlaub, Krankenstand oder Arztbesuche herangezogen wird: Montag bis Donnerstag 8 Stunden, Freitag 6,5 Stunden.
(3) Gleitzeitperiode ist das Kalendervierteljahr.
===
## § 3 Gleitzeitrahmen
(1) Der Gleitzeitrahmen reicht an Arbeitstagen von 6:30 Uhr bis 19:00 Uhr. Außerhalb dieses Rahmens geleistete Arbeit zählt nur, wenn sie angeordnet wurde.
(2) Die tägliche Normalarbeitszeit darf zehn Stunden nicht überschreiten. Nach spätestens sechs Stunden ist eine Ruhepause von 30 Minuten einzuhalten; sie wird vom System automatisch abgezogen, wenn keine längere Pause gebucht ist.
(3) An Samstagen, Sonntagen und gesetzlichen Feiertagen wird nicht gegleitet.

## § 4 Kernzeit
(1) Die Kernzeit, in der Anwesenheit Pflicht ist, dauert von Montag bis Donnerstag von 9:00 bis 15:00 Uhr und am Freitag von 9:00 bis 12:00 Uhr.
(2) Abwesenheiten während der Kernzeit bedürfen der Zustimmung der oder des Vorgesetzten. Arztbesuche sind nach Möglichkeit an den Rand der Kernzeit zu legen.
(3) An Tagen mit Homeoffice gilt die Kernzeit als Zeit der Erreichbarkeit.

## § 5 Funktionszeiten
(1) Unabhängig von der Kernzeit müssen folgende Stellen besetzt sein:
| Stelle | besetzt | Mindestbesetzung |
| Empfang und Telefon | Mo–Do 7:00 bis 16:30, Fr 7:00 bis 13:00 | 1 Person |
| Einkauf und Warenannahme Büro | Mo–Do 7:00 bis 15:30, Fr 7:00 bis 12:00 | 1 Person |
| Arbeitsvorbereitung | Mo–Do 6:30 bis 15:30, Fr 6:30 bis 12:00 | 1 Person |
| Lohnbüro in der Abrechnungswoche | Mo–Do 8:00 bis 16:00 | 1 Person |
(2) Die Beschäftigten der jeweiligen Stelle sprechen sich untereinander ab. Kommt keine Einigung zustande, teilt die Abteilungsleitung ein und achtet auf eine gerechte Verteilung der Randzeiten.
(3) In den Wochen vor Angebotsabgaben bei öffentlichen Ausschreibungen kann die Projektleitung mit einer Vorankündigung von drei Arbeitstagen zusätzliche Funktionszeiten festlegen.
===
## § 6 Zeiterfassung
(1) Beginn und Ende der Arbeit sowie Pausen von mehr als 30 Minuten werden am eigenen Bildschirmarbeitsplatz oder am Terminal beim Eingang gebucht. Im Homeoffice und auf Dienstreisen wird über die Weboberfläche gebucht.
(2) Vergessene Buchungen sind bis zum dritten Arbeitstag des Folgemonats über das Korrekturformular nachzutragen und von der oder dem Vorgesetzten zu bestätigen. Mehr als drei Korrekturen im Monat werden mit der betroffenen Person besprochen.
(3) Dienstwege außer Haus (Baustelle, Behörde, Kundschaft) werden als „Dienstgang“ gebucht und zählen voll als Arbeitszeit, Reisezeiten außerhalb des Gleitzeitrahmens als passive Reisezeit nach dem Kollektivvertrag.
(4) Raucherpausen außerhalb der allgemeinen Pause sind auszubuchen.
(5) Jede beschäftigte Person kann ihren Stand jederzeit am Bildschirm einsehen und erhält zum Monatsende einen Ausdruck mit der Lohnabrechnung.

## § 7 Datenschutz bei der Zeiterfassung
(1) Die Buchungsdaten dienen ausschließlich der Abrechnung, der Kontrolle der gesetzlichen Arbeitszeitgrenzen und der Besetzungsplanung. Auswertungen zur Leistungs- oder Verhaltenskontrolle einzelner Personen finden nicht statt.
(2) Zugriff auf die Einzeldaten haben das Lohnbüro, die jeweilige Abteilungsleitung für ihre Abteilung und der Systembetreuer zu Wartungszwecken. Der Betriebsrat erhält auf Verlangen Einsicht in anonymisierte Auswertungen und mit Zustimmung der betroffenen Person in deren Einzeldaten.
(3) Die Buchungsdaten werden sieben Jahre aufbewahrt und danach gelöscht.
===
## § 8 Zeitguthaben und Zeitschulden
(1) Die Differenz zwischen der tatsächlich geleisteten Arbeitszeit und der fiktiven Normalarbeitszeit wird laufend auf dem Gleitzeitkonto fortgeschrieben.
(2) Das Zeitguthaben darf zu keinem Zeitpunkt 40 Stunden übersteigen. Stunden über dieser Grenze verfallen nicht, sondern sind nach Rücksprache mit der oder dem Vorgesetzten im folgenden Monat abzubauen. Die oder der Vorgesetzte erhält dazu vom Lohnbüro eine Meldung.
(3) Die Zeitschuld darf zu keinem Zeitpunkt 16 Stunden übersteigen. Wer diese Grenze erreicht, vereinbart mit der oder dem Vorgesetzten schriftlich, bis wann die Zeitschuld ausgeglichen wird.
(4) In die nächste Gleitzeitperiode können ein Zeitguthaben von bis zu 30 Stunden und eine Zeitschuld von bis zu 8 Stunden übertragen werden.
(5) Ein Zeitguthaben, das am Ende der Gleitzeitperiode 30 Stunden übersteigt und aus betrieblichen Gründen nicht abgebaut werden konnte, wird als Überstunden mit einem Zuschlag von 50 Prozent ausbezahlt. Konnte es aus Gründen, die bei der beschäftigten Person liegen, nicht abgebaut werden, wird es im Verhältnis 1:1 in die nächste Periode übernommen.
(6) Eine Zeitschuld, die am Ende der Gleitzeitperiode 8 Stunden übersteigt, wird nach vorheriger Verständigung vom Entgelt abgezogen, sofern sie nicht auf einer Anordnung der Dienstgeberin beruht.
(7) Bei Beendigung des Dienstverhältnisses ist das Gleitzeitkonto nach Möglichkeit auszugleichen. Ein verbleibendes Zeitguthaben wird mit dem Zuschlag von 50 Prozent abgegolten, außer bei unberechtigtem Austritt.

## § 9 Teilzeit
(1) Für Teilzeitkräfte gelten die Grenzen des § 8 im Verhältnis ihrer vereinbarten Wochenstunden zur Normalarbeitszeit, kaufmännisch gerundet auf halbe Stunden.
(2) Mehrarbeit von Teilzeitkräften innerhalb des Gleitzeitrahmens gilt als Zeitguthaben und ist nicht zuschlagspflichtig, solange sie innerhalb der Gleitzeitperiode ausgeglichen wird.
===
## § 10 Gleittage
(1) Zeitguthaben kann stundenweise, in halben oder in ganzen Tagen verbraucht werden. Ganze Gleittage sind mindestens drei Arbeitstage im Voraus mit der oder dem Vorgesetzten zu vereinbaren und im Abwesenheitskalender einzutragen.
(2) Je Gleitzeitperiode können bis zu sechs ganze Gleittage genommen werden, davon nicht mehr als drei zusammenhängend. Gleittage in Verbindung mit Urlaub sind zulässig.
(3) An Fenstertagen wird großzügig verfahren, die Funktionszeiten nach § 5 müssen aber gewahrt bleiben.
(4) Erkrankt eine beschäftigte Person an einem Gleittag, so gilt der Tag als verbraucht, ausgenommen bei einem Krankenstand von mehr als drei Tagen mit ärztlicher Bestätigung.

## § 11 Überstunden
(1) Überstunden liegen nur vor, wenn sie ausdrücklich angeordnet wurden und entweder außerhalb des Gleitzeitrahmens liegen, die tägliche Arbeitszeit von zehn Stunden überschreiten oder nach § 8 Abs. 5 am Ende der Periode abgegolten werden.
(2) Angeordnete Überstunden werden getrennt vom Gleitzeitkonto geführt und nach Wahl der beschäftigten Person ausbezahlt oder im Verhältnis 1:1,5 als Zeitausgleich gutgeschrieben.
(3) Bei Angestellten mit Überstundenpauschale oder All-in-Vereinbarung wird im Jänner jedes Jahres geprüft, ob die Pauschale die tatsächlich geleisteten Stunden deckt.

## § 12 Dienstreisen und Schulungen
(1) Ganztägige Schulungen und Dienstreisen werden mit der fiktiven Normalarbeitszeit bewertet, sofern nicht nachweislich länger gearbeitet wurde.
(2) Schulungen am Freitagnachmittag oder Samstag, die im Interesse des Betriebs liegen, zählen voll als Arbeitszeit.
===
## § 13 Missbrauch
(1) Wer für andere bucht, Buchungen fälscht oder Arbeitszeit vortäuscht, begeht eine schwere Dienstpflichtverletzung, die zur Entlassung führen kann.
(2) Bei wiederholten Verstößen gegen die Kernzeit oder die Funktionszeiten kann die Dienstgeberin nach Anhörung des Betriebsrats die betroffene Person für bis zu sechs Monate von der Gleitzeit ausnehmen. Für diese Zeit gilt die fiktive Normalarbeitszeit mit Beginn um 7:30 Uhr.

## § 14 Schlichtung
Meinungsverschiedenheiten über die Auslegung dieser Vereinbarung werden zunächst zwischen der betroffenen Person, der oder dem Vorgesetzten und einem Mitglied des Betriebsrats besprochen. Kommt binnen zwei Wochen keine Lösung zustande, entscheiden Geschäftsführung und Betriebsratsvorsitzender gemeinsam.

## § 15 Geltungsdauer
(1) Diese Betriebsvereinbarung tritt am 01.07.2023 in Kraft und wird auf unbestimmte Zeit abgeschlossen.
(2) Sie kann von beiden Seiten unter Einhaltung einer Frist von drei Monaten zum Ende eines Kalendervierteljahres schriftlich gekündigt werden. Nach einer Kündigung wirkt sie für die bis dahin erfassten Beschäftigten weiter, bis eine neue Regelung abgeschlossen ist.
(3) Die Vertragsparteien überprüfen die Regelung erstmals nach zwölf Monaten und danach alle zwei Jahre gemeinsam. Bei der ersten Überprüfung im Juni 2024 wurden keine Änderungen vereinbart.

## § 16 Kundmachung
Diese Betriebsvereinbarung wird im Aufenthaltsraum und im Laufwerk Personal aufgelegt, allen betroffenen Beschäftigten gegen Unterschrift ausgehändigt und bei der zuständigen Stelle hinterlegt.

Sankt Veit am Forst, am 19.06.2023

______________________________          ______________________________
Gerhard Achleitner, Geschäftsführer          Stefan Uhl, Betriebsratsvorsitzender
""", pt=10.5, titel="Betriebsvereinbarung Gleitzeit", fusszeile="BV 2/2023 Gleitende Arbeitszeit · Achleitner Metallbau GmbH")

# Ziel einer umschriebenen Frage: Ortung der Dienstfahrzeuge
dok(BVO + "BV_Fahrzeugortung_2024.pdf", "pdf", """
# Betriebsvereinbarung über den Einsatz eines Ortungssystems in Dienstfahrzeugen

abgeschlossen zwischen der Achleitner Metallbau GmbH und dem Betriebsrat · BV Nr. 1/2024 · gültig ab 01.04.2024

## § 1 Gegenstand und Zweck
(1) Die sechs Partiewagen, die beiden Lkw und der Pritschenwagen der Pulverbeschichtung werden mit einem satellitengestützten Ortungssystem (Telematikbox) ausgestattet. Fahrzeuge, die einzelnen Angestellten auch zur privaten Nutzung überlassen sind, werden nicht ausgestattet.
(2) Das System dient ausschließlich folgenden Zwecken: Einsatzplanung der Montagepartien und Abschätzung von Ankunftszeiten für die Kundschaft, Diebstahlschutz für Fahrzeuge und geladenes Werkzeug, elektronisches Fahrtenbuch für das Finanzamt, Planung der Wartung nach Kilometerstand.
(3) Eine Kontrolle der Leistung oder des Verhaltens einzelner Beschäftigter ist kein Zweck des Systems.

## § 2 Erfasste Daten
Erfasst werden Standort, Zeitpunkt, Zündung ein oder aus, Kilometerstand und Batteriespannung im Abstand von 60 Sekunden bei laufender Zündung. Geschwindigkeit, Bremsverhalten und Fahrstil werden nicht ausgewertet; die entsprechende Funktion ist beim Anbieter gesperrt. Im Innenraum wird nichts aufgezeichnet.

## § 3 Einsicht in die Daten
(1) Den aktuellen Standort der Fahrzeuge auf der Karte sehen nur die Disposition (Arbeitsvorbereitung, Herr Pölzl und Vertretung) und die Projektleitung, und zwar an Arbeitstagen zwischen 6:00 und 18:00 Uhr.
(2) Die Geschäftsführung hat keinen laufenden Zugang zur Karte. Sie erhält auf Anfrage Auskunft im Einzelfall, wenn ein Zweck nach § 1 Abs. 2 vorliegt.
(3) Zurückliegende Fahrten einer bestimmten Person dürfen nur ausgewertet werden, wenn ein begründeter Verdacht auf eine strafbare Handlung oder eine schwere Dienstpflichtverletzung besteht, und nur gemeinsam mit einem Mitglied des Betriebsrats. Über jede solche Auswertung wird ein Protokoll geführt, die betroffene Person wird spätestens nach Abschluss informiert.
(4) Außerhalb der Arbeitszeit wird der Standort nur im Alarmfall (Bewegung ohne Zündschlüssel, Verlassen eines festgelegten Gebiets) angezeigt.

## § 4 Fahrten zwischen Wohnort und Betrieb
Obermonteure, die den Partiewagen für den Arbeitsweg verwenden, können am Gerät die Taste „Arbeitsweg“ drücken. Für diese Fahrten werden nur Kilometer und Dauer gespeichert, nicht die Strecke.

## § 5 Speicherdauer
Standortdaten werden nach 90 Tagen automatisch gelöscht. Die Angaben für das Fahrtenbuch (Datum, Kilometer, Abfahrts- und Zielort, Zweck) werden sieben Jahre aufbewahrt.

## § 6 Information und Rechte der Beschäftigten
(1) Alle Lenkerinnen und Lenker werden vor der Inbetriebnahme schriftlich informiert. An der Sonnenblende jedes ausgestatteten Fahrzeugs wird ein Hinweis angebracht.
(2) Jede beschäftigte Person kann beim Datenschutzkoordinator (Herr Pölzl) Auskunft über die zu ihren Fahrten gespeicherten Daten verlangen.
(3) Aus Daten, die entgegen dieser Vereinbarung ausgewertet wurden, dürfen keine dienstrechtlichen Folgen abgeleitet werden.

## § 7 Auftragsverarbeiter
Das System wird von der Routenwacht Telematik GmbH, Wien, betrieben. Die Daten liegen auf Servern innerhalb der Europäischen Union. Der Vertrag zur Auftragsverarbeitung liegt dem Betriebsrat vor.

## § 8 Geltungsdauer
Diese Betriebsvereinbarung gilt ab 01.04.2024 auf unbestimmte Zeit. Sie kann mit einer Frist von drei Monaten zum Quartalsende gekündigt werden. Eine Ausweitung auf weitere Funktionen oder Fahrzeuge bedarf einer neuen Vereinbarung.

Sankt Veit am Forst, am 14.03.2024

______________________________          ______________________________
Gerhard Achleitner, Geschäftsführer          Stefan Uhl, Betriebsratsvorsitzender
""", pt=10.0, titel="Betriebsvereinbarung Ortungssystem", fusszeile="BV 1/2024 Ortungssystem · Achleitner Metallbau GmbH")

dok(BVO + "BV_Alkohol_Suchtmittel_unterschrieben.pdf", "scan", """
# Betriebsvereinbarung über den Umgang mit Alkohol und Suchtmitteln im Betrieb

abgeschlossen zwischen der Achleitner Metallbau GmbH und dem Betriebsrat · BV Nr. 1/2022 · gültig ab 01.10.2022

## § 1 Ziel
Wer an Kran, Stapler, Brennschneidanlage oder in der Höhe arbeitet, gefährdet unter Alkoholeinfluss sich und andere. Diese Vereinbarung soll Unfälle verhindern, Betroffenen frühzeitig Hilfe anbieten und Vorgesetzten einen klaren Ablauf an die Hand geben. Sie gilt für alle Beschäftigten einschließlich der Geschäftsführung, der Lehrlinge und der überlassenen Arbeitskräfte.

## § 2 Grundsatz
(1) Während der Arbeitszeit und in den Pausen gilt im gesamten Betrieb, auf allen Baustellen und in allen Fahrzeugen ein Alkoholverbot (0,0 Promille). Dasselbe gilt für illegale Suchtmittel.
(2) Wer Medikamente einnimmt, die die Reaktionsfähigkeit beeinträchtigen, meldet das vor Arbeitsbeginn der oder dem Vorgesetzten.
(3) Ausnahmen für Betriebsfeiern nach Arbeitsschluss legt die Geschäftsführung im Einzelfall fest. Für die Heimfahrt wird ein Sammeltaxi organisiert.

## § 3 Vorgehen bei akutem Verdacht
(1) Besteht der Verdacht, dass eine Person nicht arbeitsfähig ist, zieht die oder der Vorgesetzte eine zweite Person (Betriebsrat oder Sicherheitsvertrauensperson) bei und nimmt die betroffene Person sofort von der Arbeit.
(2) Die betroffene Person kann den Verdacht durch einen freiwilligen Test mit dem Atemalkoholgerät im Meisterbüro entkräften. Eine Pflicht zum Test besteht nicht.
(3) Die Heimfahrt wird organisiert; selbst fahren ist untersagt. Die ausgefallene Zeit wird nicht bezahlt, wenn sich der Verdacht bestätigt oder der Test verweigert wird.

## § 4 Stufenplan
| Stufe | Anlass | Maßnahme |
| 1 | erster Vorfall | vertrauliches Gespräch mit der oder dem Vorgesetzten, Hinweis auf Hilfsangebote, keine Eintragung im Personalakt |
| 2 | zweiter Vorfall binnen zwölf Monaten | Gespräch mit Personalbüro und Betriebsrat, schriftliche Vereinbarung, Kontakt zur Suchtberatung Murfeld wird vermittelt |
| 3 | dritter Vorfall | schriftliche Verwarnung, Auflage einer Beratung oder Behandlung, Nachweis binnen vier Wochen |
| 4 | weiterer Vorfall oder Abbruch der Behandlung | letzte Verwarnung mit Androhung der Kündigung |
| 5 | erneuter Vorfall | Beendigung des Dienstverhältnisses; Wiedereinstellung nach erfolgreicher Therapie wird wohlwollend geprüft |

## § 5 Hilfe
Für die Zeit einer stationären Entwöhnung bleibt der Arbeitsplatz erhalten. Gespräche mit der Suchtberatung während der Arbeitszeit werden bis zu fünf Terminen bezahlt freigestellt. Alle Beteiligten sind zur Verschwiegenheit verpflichtet.

## § 6 Schlussbestimmungen
Die Vereinbarung gilt auf unbestimmte Zeit und kann mit einer Frist von drei Monaten gekündigt werden.

Sankt Veit am Forst, am 15.09.2022

Gerhard Achleitner e.h., Geschäftsführer          Stefan Uhl e.h., Betriebsratsvorsitzender
""", schrift="serif", stempel="BETRIEBSRAT|Achleitner Metallbau|Original im BR-Ordner", stempel_pos=(0.5, 0.9))

# Langes Dokument (Scan, fünf Seiten): Protokoll der Betriebsversammlung
dok(BVO + "scan_0467.pdf", "scan", """
>> Betriebsrat der Achleitner Metallbau GmbH

# Protokoll der Betriebsversammlung vom 14.11.2024

Ort: Halle 1, Aufenthaltsraum und Vorplatz · Beginn 14:00 Uhr · Ende 15:50 Uhr
Leitung: Stefan Uhl, Betriebsratsvorsitzender
Schriftführung: Ivana Marković, Betriebsrätin
Anwesend: 39 von 49 Beschäftigten (Liste liegt bei), für die Geschäftsführung ab TOP 2 Gerhard Achleitner und Mag. Sabine Achleitner-Roth
Entschuldigt: Montagepartie 2 (Baustelle Autohaus Pichlmaier), drei Krankenstände, zwei Lehrlinge in der Berufsschule

!! Tagesordnung
1. Bericht des Betriebsrats
2. Bericht der Geschäftsführung zur wirtschaftlichen Lage
3. Vier-Tage-Woche in der Werkstatt: Ergebnis der Erprobung
4. Sozialräume und Verpflegung
5. Allfälliges

## TOP 1 Bericht des Betriebsrats
Stefan Uhl begrüßt die Anwesenden und stellt fest, dass die Versammlung ordnungsgemäß einberufen wurde. Die Teilnahme gilt als Arbeitszeit.

Seit der letzten Versammlung im April hat der Betriebsrat sieben Sitzungen abgehalten. Schwerpunkte waren die Betriebsvereinbarung zum Ortungssystem in den Partiewagen, die im März unterschrieben wurde und nach Einschätzung des Betriebsrats eingehalten wird, die Erprobung der Vier-Tage-Woche sowie zwei Einzelfälle, in denen der Betriebsrat Kollegen bei Gesprächen mit der Geschäftsführung begleitet hat.

Der Betriebsratsfonds weist zum 31.10.2024 einen Stand von 4.218,60 EUR aus. Davon wurden heuer der Ausflug zur Zotter-Führung (1.140,00 EUR Zuschuss) und die Nikolosackerl für 23 Kinder bezahlt. Kassaprüfer Bogdan Ilić bestätigt die Richtigkeit, die Versammlung entlastet den Kassier einstimmig.

Die nächste Betriebsratswahl findet im Frühjahr 2026 statt.
===
## TOP 2 Bericht der Geschäftsführung
Gerhard Achleitner dankt für die Einladung und berichtet:

Auftragslage: Der Auftragsstand beträgt zum 31.10.2024 rund 3,1 Mio. EUR und reicht in der Werkstatt bis Ende März 2025. Im Hallenbau ist die Nachfrage schwächer als im Vorjahr, bei Stiegen, Balkonen und Sanierungen ist sie stabil. Der Umsatz wird heuer voraussichtlich bei 7,4 Mio. EUR liegen und damit auf dem Niveau von 2023.

Laufende Projekte: Die Wohnanlage Sonnleiten wird mit Haus 4 im Dezember abgeschlossen. Der Hallenzubau Kernstock ist übergeben, die Fluchtstiege im Landesklinikum wird Ende November abgenommen. Für das Vordach und den Pylon beim Autohaus Pichlmaier beginnt die Fertigung im Jänner. Er dankt der Montage ausdrücklich für den Einsatz bei Kernstock.

Investitionen: Der Plasmaschneidtisch läuft seit März und hat den Zukauf von Brennteilen um etwa zwei Drittel verringert. Für 2025 sind eine neue Bandsäge mit Bohreinheit (rund 185.000 EUR) und die Erneuerung der Absaugung in der Schweißerei geplant. Die Pulverkabine in der Bahnhofstraße bekommt im Sommer eine neue Rückgewinnung.

Personal: Derzeit 49 Beschäftigte, davon fünf Lehrlinge. Ein Monteur hat den Betrieb im September verlassen, ein neuer ist im Oktober eingetreten, ein Konstrukteur wird gesucht. In der Werkstatt gehen bis 2027 drei Kollegen in Pension, deshalb sollen ab Herbst 2025 zwei zusätzliche Lehrlinge aufgenommen werden.

Erfolgsprämie: Mag. Achleitner-Roth teilt mit, dass das Ergebnis zum 30.09. bei 5,3 Prozent des Umsatzes liegt. Die Prämie von 600,00 EUR bei Vollzeit wird daher mit dem Novemberlohn ausbezahlt, dazu kommt der Zuschlag von 100,00 EUR für das unfallfreie Jahr. (Applaus)

Frage Rene Draxler: Ob die Partiewagen 2 und 5 ersetzt werden. Antwort: Zwei neue Fahrzeuge sind bestellt, Lieferung im Februar.
===
## TOP 3 Vier-Tage-Woche in der Werkstatt
Elvir Hodžić berichtet über die Erprobung von 02.09. bis 31.10.2024. Gearbeitet wurde von Montag bis Donnerstag je 9,5 Stunden (6:00 bis 16:15 Uhr mit 45 Minuten Pause), das sind 38 Stunden; die fehlende halbe Stunde wurde über das Zeitkonto ausgeglichen. Der Freitag war für zwei Drittel der Werkstatt frei, ein Drittel hielt im Wechsel einen Freitagsdienst bis 12:00 Uhr für Verladung und dringende Arbeiten.

Ergebnisse laut Auswertung der Arbeitsvorbereitung:
- Ausstoß in Tonnen je Woche unverändert (plus 1 Prozent)
- Krankenstandstage in der Werkstatt in den zwei Monaten: 9 statt 16 im Vergleichszeitraum des Vorjahres
- Zwei Lieferungen der Verzinkerei mussten auf Donnerstag vorgezogen werden, sonst keine Schwierigkeiten mit Lieferanten
- Die Montage beklagt, dass am Freitag manchmal niemand für Rückfragen erreichbar war

Anonyme Befragung der 16 Beschäftigten der Werkstatt: 13 wollen das Modell behalten, zwei sind dagegen (Kinderbetreuung am frühen Morgen, Müdigkeit gegen Ende der Schicht), eine Enthaltung.

Wortmeldung Hannes Trummer: Der Beginn um 6:00 Uhr sei mit dem ersten Bus aus Weitenbach nicht zu schaffen. Hodžić sagt zu, dass in solchen Fällen ein Beginn um 6:30 Uhr mit kürzerem Freitagsdienst möglich bleibt.

Wortmeldung Anton Gschier: Die Montage wünscht eine feste Ansprechperson am Freitag. Vereinbart wird, dass der Freitagsdienst ein Diensthandy erhält, dessen Nummer in den Partiewagen ausgehängt wird.

Beschluss: Die Versammlung empfiehlt mit großer Mehrheit, die Vier-Tage-Woche in der Werkstatt ab 07.01.2025 unbefristet einzuführen. Betriebsrat und Geschäftsführung arbeiten bis Mitte Dezember eine Betriebsvereinbarung aus. Für Lehrlinge unter 18 Jahren bleibt es bei der Fünf-Tage-Woche.
===
## TOP 4 Sozialräume und Verpflegung
Duschen und Umkleiden Halle 1: Der Betriebsrat hat im Frühjahr die defekten Duschen und die schlechte Lüftung in der Umkleide bemängelt. Mag. Achleitner-Roth berichtet, dass der Auftrag an den Installateur vergeben ist. Die Arbeiten werden während des Betriebsurlaubs begonnen und bis Ende Februar 2025 abgeschlossen. Sechs Duschen werden erneuert, die Umkleide erhält eine Lüftung mit Wärmerückgewinnung und 20 zusätzliche Spinde mit getrenntem Fach für Straßen- und Arbeitskleidung.

Umkleide für Frauen: Für die derzeit vier Kolleginnen in Werkstatt, Beschichtung und Lehre wird im Zuge des Umbaus ein eigener Umkleideraum mit Dusche neben dem Meisterbüro eingerichtet. Jana Wölfl bedankt sich.

Essensbons: Bisher erhalten alle Beschäftigten je Arbeitstag einen Essensbon im Wert von 4,40 EUR, einlösbar beim Gasthaus Forstwirt, bei der Fleischerei Pail und beim Bäcker in der Industriestraße. Der Betriebsrat hat wegen der gestiegenen Preise eine Anhebung verlangt. Die Geschäftsführung sagt zu, den Wert ab 01.01.2025 auf 6,00 EUR je Arbeitstag anzuheben. Neu ist, dass die Bons ab dann als Guthaben auf eine Karte gebucht werden und auch beim Nahversorger am Kreisverkehr gelten. Für Montagepartien bleibt es dabei, dass an Reisetagen kein Bon gebührt.

Aufenthaltsraum Bahnhofstraße: Die Kolleginnen und Kollegen der Pulverbeschichtung wünschen einen zweiten Kühlschrank und eine Mikrowelle. Wird bis Ende November besorgt (Feldhofer).

Trinkwasser: In Halle 2 wird ein Wasserspender mit Festanschluss aufgestellt. Die Kosten der Wartung übernimmt der Betrieb.

Getränkeautomat: Der Preis für Mineralwasser wird auf 0,50 EUR gesenkt, die Differenz trägt der Betriebsratsfonds.
===
## TOP 5 Allfälliges
Parkplatz: Florian Kurzmann weist darauf hin, dass Lieferanten immer wieder die Stellplätze der Belegschaft verstellen. Roswitha Temmel wird am Empfang ein Hinweisblatt auflegen, die Bodenmarkierung wird im Frühjahr erneuert.

Weihnachtsfeier: Freitag, 13.12.2024, ab 18:00 Uhr im Gasthaus Forstwirt. Anmeldung bis 29.11. bei Frau Temmel, Begleitung ist willkommen. Der Betriebsrat organisiert ein Sammeltaxi um 23:00 und 0:30 Uhr.

Betriebsurlaub: Der Aushang hängt seit 04.11. Wer zu wenig Urlaub hat, meldet sich im Lohnbüro.

Lehrlinge: Lukas Ferstl tritt im Februar 2025 zur Lehrabschlussprüfung an. Die Versammlung wünscht viel Erfolg. Jana Wölfl ist seit September die erste Frau in der Metalltechnik-Lehre seit elf Jahren.

Arbeitssicherheit: Sandra Zmugg erinnert daran, dass seit 14 Monaten kein meldepflichtiger Unfall passiert ist, und bittet, Beinaheunfälle weiterhin zu melden. Im Oktober gab es drei Meldungen, alle wegen ungesicherter Blechpakete im Zuschnitt. Die Lagerböcke wurden daraufhin mit Steckrungen nachgerüstet.

Vorschlagswesen: Für den Vorschlag einer Wendevorrichtung für Stiegenwangen erhält Bogdan Ilić eine Anerkennung von 250,00 EUR. (Applaus)

Keine weiteren Wortmeldungen. Stefan Uhl dankt für die Teilnahme und schließt die Versammlung um 15:50 Uhr.

Für die Richtigkeit:
Ivana Marković e.h., Schriftführerin          Stefan Uhl e.h., Vorsitzender

Aushang am Schwarzen Brett von 18.11. bis 02.12.2024.
""", nn=True, pt=10.5)

# ---------------------------------------------------------------------------
# Mitarbeiterhandbuch (lang) und Reiserichtlinie (lang)
# ---------------------------------------------------------------------------
dok(P + "Mitarbeiterhandbuch_2024.pdf", "pdf", """
# Mitarbeiterhandbuch

!! Achleitner Metallbau GmbH · Ausgabe Jänner 2024

Dieses Handbuch erhalten alle neuen Mitarbeiterinnen und Mitarbeiter am ersten Tag. Es fasst zusammen, was im Alltag bei uns gilt. Es ersetzt weder den Dienstvertrag noch den Kollektivvertrag noch die Betriebsvereinbarungen; wo es von diesen abweicht, gehen sie vor.

## Vorwort
Liebe Kollegin, lieber Kollege,

mein Vater hat 1987 in einer gemieteten Halle mit zwei Gesellen begonnen, Tore und Geländer zu bauen. Heute sind wir fast fünfzig Leute, bauen Hallen, Brücken und Fassaden und sind stolz darauf, dass viele von uns seit zehn, zwanzig oder mehr Jahren dabei sind. Das kommt nicht von allein. Es hat damit zu tun, dass man sich bei uns aufeinander verlassen kann: der Monteur auf den Schweißer, die Werkstatt auf das Büro und alle zusammen darauf, dass am Monatsende der Lohn pünktlich am Konto ist.

Dieses Heft soll Ihnen den Einstieg erleichtern. Lesen Sie es in Ruhe durch und fragen Sie nach, wenn etwas unklar ist. Die Tür zum Personalbüro steht offen, meine auch.

Willkommen im Betrieb!

Gerhard Achleitner, Geschäftsführer

## Inhalt
1. Unser Betrieb
2. Wer ist wofür zuständig
3. Arbeitszeit und Pausen
4. Urlaub, Krankenstand und andere Abwesenheiten
5. Lohn und Gehalt
6. Arbeitskleidung, Schutzausrüstung, Spind und Werkzeug
7. Sicherheit, Ordnung und Verhalten
8. Fahrzeuge, EDV und Datenschutz
9. Weiterbildung
10. Wenn es einmal Schwierigkeiten gibt
===
## 1. Unser Betrieb
Die Achleitner Metallbau GmbH fertigt und montiert Stahltragwerke für Hallen und Zubauten, Stiegen und Fluchtstiegen, Balkone, Geländer, Vordächer und Fassaden aus Stahl und Glas. Unsere Kundschaft sind Gemeinden, Wohnbauträger, Industrie- und Gewerbebetriebe sowie Private in der Steiermark, im Burgenland und in Kärnten.

Wir arbeiten an zwei Standorten. In der Industriestraße 8 liegen Büro, Zuschnitt (Halle 2), Zusammenbau und Schweißerei (Halle 1) sowie das Magazin. In der Bahnhofstraße 31, fünf Minuten entfernt, befinden sich das Lager für Langmaterial und die Pulverbeschichtung.

Der Betrieb ist nach EN 1090 für die Ausführungsklasse EXC2 und nach ISO 9001 zertifiziert. Das bedeutet für jede und jeden von uns: Was wir tun, muss nachvollziehbar sein. Schweißanweisungen, Prüfprotokolle, Materialzeugnisse und Anziehprotokolle sind kein Papierkram, sondern Teil des Produkts.

## 2. Wer ist wofür zuständig
| Thema | Ansprechperson | Durchwahl |
| Geschäftsführung | Gerhard Achleitner | 10 |
| Kaufmännische Leitung, Verträge | Mag. Sabine Achleitner-Roth | 11 |
| Technik, Schweißaufsicht | Ing. Thomas Wurzinger | 21 |
| Werkstatt | Elvir Hodžić | 22 |
| Montage, Partie 1 | Anton Gschier | 31 |
| Projektleitung Stahlbau | Dipl.-Ing. Katrin Lesjak | 24 |
| Projektleitung Geländer und Fassaden | Markus Prettenthaler | 25 |
| Lohn, Urlaub, Bestätigungen | Monika Stradner | 14 |
| Buchhaltung, Reiseabrechnung | Petra Kaltenegger | 13 |
| Einkauf, Magazin | Jürgen Feldhofer | 16 |
| Qualität, Arbeitssicherheit | Sandra Zmugg | 18 |
| EDV, Zeiterfassung | Dominik Pölzl | 19 |
| Empfang, Schlüssel, Post | Roswitha Temmel | 0 |
| Betriebsrat | Stefan Uhl | 0664 555 40 55 |

Ihre erste Ansprechperson ist immer die oder der direkte Vorgesetzte: in der Werkstatt der Werkstattleiter, auf Montage der Obermonteur, im Büro die Abteilungsleitung. In den ersten sechs Wochen steht Ihnen außerdem eine Patin oder ein Pate zur Seite.
===
## 3. Arbeitszeit und Pausen
Die Normalarbeitszeit beträgt 38,5 Stunden in der Woche.

Werkstatt und Pulverbeschichtung: Montag bis Donnerstag 6:30 bis 15:30 Uhr, Freitag 6:30 bis 12:00 Uhr. Jausenpause von 9:00 bis 9:15 Uhr (bezahlt), Essenspause von 12:00 bis 12:30 Uhr und eine weitere Viertelstunde nach Einteilung (unbezahlt).

Montage: Abfahrt vom Betrieb in der Regel um 6:30 Uhr. Die Arbeitszeit richtet sich nach der Baustelle und wird vom Obermonteur im Wochenbericht festgehalten. Die Fahrt im Partiewagen vom Betrieb zur Baustelle und retour ist Arbeitszeit.

Büro: Es gilt die Betriebsvereinbarung über die gleitende Arbeitszeit. Dort stehen Rahmen, Kernzeit und die Regeln für das Zeitkonto.

Zeiterfassung: In der Werkstatt wird mit dem Chip am Terminal beim Eingang Halle 1 gebucht, in der Bahnhofstraße am Terminal neben dem Schichtführerbüro, im Büro am Bildschirm. Wer den Chip vergisst, meldet sich am selben Tag bei der oder dem Vorgesetzten. Für andere zu buchen ist verboten und kann den Arbeitsplatz kosten.

Überstunden müssen angeordnet sein. Sie werden nach Ihrer Wahl ausbezahlt oder als Zeitausgleich gutgeschrieben. Die Wahl geben Sie einmal im Jahr im Personalbüro bekannt, sie kann zum Quartal geändert werden.

Pünktlichkeit: Arbeitsbeginn heißt, umgezogen am Arbeitsplatz zu sein. Die Maschinen werden zehn Minuten vor Arbeitsende abgestellt und gereinigt.

## 4. Urlaub, Krankenstand und andere Abwesenheiten
Urlaub: Der Anspruch beträgt 25 Arbeitstage im Jahr, nach 25 Dienstjahren 30. Urlaub wird mit dem Formular PB-03 beantragt, das im Aufenthaltsraum und im Laufwerk aufliegt, und zwar mindestens drei Wochen vorher, für den Sommer bis 31. März. Genehmigt ist ein Urlaub erst, wenn die oder der Vorgesetzte unterschrieben hat. Buchen Sie vorher keine Reise.

Zum Jahreswechsel gibt es einen Betriebsurlaub, für den fünf Urlaubstage einzuplanen sind. Die genauen Tage stehen jedes Jahr ab Anfang November am Schwarzen Brett.

Krankenstand: Rufen Sie am ersten Tag vor Arbeitsbeginn im Personalbüro an (Durchwahl 14, Anrufbeantworter ab 6:00 Uhr) und verständigen Sie zusätzlich Ihre Vorgesetzte oder Ihren Vorgesetzten. Eine Nachricht an Kollegen genügt nicht. Die Bestätigung der Ärztin oder des Arztes brauchen wir ab dem ersten Tag, ein Foto per Mail an das Personalbüro reicht vorerst.

Pflegefreistellung: Für die Pflege naher Angehöriger im gemeinsamen Haushalt oder die Betreuung eines Kindes steht eine Woche im Arbeitsjahr zu, für Kinder unter zwölf Jahren eine zweite.

Arzt- und Behördenwege: Bitte außerhalb der Arbeitszeit oder an deren Rand legen. Ist das nicht möglich, wird die nötige Zeit gegen Bestätigung bezahlt.

Persönliche Anlässe: Für die eigene Hochzeit, die Geburt eines Kindes, einen Wohnungswechsel oder einen Todesfall in der Familie gibt es bezahlte freie Tage nach dem Kollektivvertrag. Fragen Sie im Personalbüro.
===
## 5. Lohn und Gehalt
Auszahlung: Löhne und Gehälter werden so überwiesen, dass sie am letzten Bankarbeitstag des Monats auf Ihrem Konto sind. Überstunden, Zulagen und Taggelder des laufenden Monats werden bis zum 20. berücksichtigt, spätere im Folgemonat.

Lohnzettel: Die Abrechnung steht ab dem Auszahlungstag im Lohnportal zum Herunterladen bereit. Die Zugangsdaten erhalten Sie mit der ersten Abrechnung per Post. Wer keinen Zugang zum Internet hat, bekommt weiterhin einen Ausdruck im verschlossenen Kuvert.

Sonderzahlungen: Der Urlaubszuschuss wird mit dem Junilohn, die Weihnachtsremuneration mit dem Novemberlohn ausbezahlt. Im Eintrittsjahr und im Austrittsjahr gebühren beide anteilig.

Zulagen in Werkstatt und Montage: Schmutz-, Erschwernis- und Gefahrenzulage sowie die Montagezulage richten sich nach dem Kollektivvertrag. Welche Zulage für welche Arbeit gilt, hängt als Liste im Meisterbüro. Die Schweißerzulage gebührt nur bei gültiger Prüfung.

Vorschuss: In Notfällen ist ein Vorschuss bis zur Höhe eines halben Nettolohns möglich. Er wird in längstens drei Monaten vom Lohn einbehalten. Anträge an Frau Stradner, entschieden wird binnen zwei Arbeitstagen.

Erfolgsprämie: Ob und in welcher Höhe es eine Prämie gibt, gibt die Geschäftsführung jedes Jahr im März bekannt.

Jubiläen: Zum 25. und zum 35. Dienstjubiläum gibt es ein Jubiläumsgeld nach dem Kollektivvertrag und einen zusätzlichen freien Tag.

Vertraulichkeit: Ihr Lohn geht nur Sie, das Lohnbüro und die Geschäftsführung etwas an. Niemand ist verpflichtet, Kollegen darüber Auskunft zu geben; verboten ist es aber auch nicht.

Änderungen melden: Neue Anschrift, neue Bankverbindung, Heirat, Geburt eines Kindes, Wegfall des Alleinverdienerabsetzbetrags oder ein geändertes Pendlerpauschale bitte sofort im Personalbüro melden. Nachzahlungen an das Finanzamt, die aus verspäteten Meldungen entstehen, können wir nicht übernehmen.
===
## 6. Arbeitskleidung, Schutzausrüstung, Spind und Werkzeug
Arbeitskleidung: Werkstatt, Montage, Beschichtung und Lehrlinge erhalten beim Eintritt drei Garnituren (Bundhose oder Latzhose, Jacke, zwei T-Shirts je Garnitur) mit Firmenaufdruck, Schweißer zusätzlich schwer entflammbare Kleidung. Die Kleidung ist Mietwäsche. Sie wird alle 14 Tage getauscht, jeweils am Dienstag einer geraden Kalenderwoche: Getragene Stücke kommen bis Montagabend in den grauen Sammelbehälter in der Umkleide, die frischen liegen am Dienstag ab 6:00 Uhr im Fach mit Ihrer Personalnummer. Kleine Reparaturen erledigt der Wäschedienst, bitte den roten Anhänger an das beschädigte Stück hängen. Die Kleidung bleibt im Betrieb und wird nicht mit nach Hause genommen. Der Betrieb trägt die Kosten zur Gänze.

Winterjacke und Regenschutz: Monteure erhalten alle drei Jahre eine Winterjacke und eine Regengarnitur. Diese Stücke gehören nach einem Jahr Ihnen.

Sicherheitsschuhe: Einmal im Jahr ein Paar S3 nach eigener Wahl beim Schuhhaus am Hauptplatz in Murfeld bis 130,00 EUR, darüber zahlen Sie die Differenz. Orthopädische Einlagen mit ärztlicher Verordnung übernimmt der Betrieb zur Hälfte.

Schutzausrüstung: Schutzbrille, Gehörschutz, Handschuhe, Helm und für Arbeiten in der Höhe der Auffanggurt werden gestellt und sind zu tragen. Verbrauchtes gibt es im Magazin im Tausch gegen das alte Stück. Brillenträger erhalten alle zwei Jahre eine Schutzbrille mit Korrekturgläsern.

Spind: Jede und jeder bekommt einen Spind mit zwei Abteilen. Den Schlüssel gibt der Empfang gegen Unterschrift aus; bei Verlust kostet der Ersatz 25,00 EUR. Wertsachen bitte nicht im Spind lassen. Der Betrieb darf Spinde nur im Beisein der betroffenen Person oder eines Mitglieds des Betriebsrats öffnen.

Werkzeug: Monteure und Schlosser erhalten eine nummerierte Werkzeugkiste laut Übergabeliste. Einmal im Jahr, meist im Jänner, wird die Kiste mit dem Magazin durchgesehen. Was durch normalen Gebrauch kaputt geht, wird ersetzt. Privates Werkzeug ist im Betrieb nicht versichert.

Ausleihen: Maschinen und Werkzeug dürfen nach Rücksprache mit dem Werkstattleiter über das Wochenende privat ausgeliehen werden, eingetragen im Leihbuch im Magazin. Schweißgeräte, Hebezeug und Hubarbeitsbühnen sind davon ausgenommen.
===
## 7. Sicherheit, Ordnung und Verhalten
Unterweisung: Vor der ersten Arbeit werden Sie von Frau Zmugg unterwiesen. Danach findet jedes Jahr im Jänner die Jahresunterweisung statt. Die Teilnahme ist Pflicht und Arbeitszeit.

Kran, Stapler, Hubarbeitsbühne: Bedienen darf nur, wer den Ausweis hat und vom Betrieb schriftlich dazu bestimmt wurde. Das gilt auch für kurze Wege und auch dann, wenn es eilig ist.

Feuergefährliche Arbeiten außerhalb der Schweißerei brauchen einen Freigabeschein, den der Werkstattleiter oder der Obermonteur ausstellt.

Unfälle und Beinaheunfälle: Jede Verletzung, auch eine kleine, wird ins Verbandsbuch beim Meisterbüro eingetragen. Beinaheunfälle melden Sie mit dem gelben Zettel oder direkt bei Frau Zmugg. Niemand bekommt deswegen Schwierigkeiten, im Gegenteil.

Alkohol und Suchtmittel: Es gilt null Promille während der Arbeit, in den Pausen, auf Baustellen und in allen Fahrzeugen. Näheres regelt eine eigene Betriebsvereinbarung.

Rauchen: Nur an den drei gekennzeichneten Plätzen im Freien. In der Pulverbeschichtung und im Gaslager herrscht striktes Rauchverbot, auch für E-Zigaretten.

Private Telefonate und Handy: An Maschinen, am Kran, am Stapler und in der Höhe bleibt das private Handy in der Tasche. In den Pausen und für dringende Anrufe der Familie gibt es selbstverständlich keine Einschränkung. Fotos von Bauteilen, Plänen oder Baustellen dürfen nicht in soziale Medien gestellt werden.

Ordnung: Jeder Arbeitsplatz wird am Freitag besenrein verlassen. Restmaterial über 500 mm kommt beschriftet ins Restelager, Schrott getrennt nach Stahl, Edelstahl und Aluminium in die Mulden.

Parken: Die Stellplätze entlang der Halle 2 sind für die Belegschaft, die sechs Plätze vor dem Büro für Kundschaft. Die Ladezone vor dem Tor 3 ist immer frei zu halten.

Umgang miteinander: Wir reden direkt und manchmal laut, aber mit Respekt. Beleidigungen, Belästigung und Benachteiligung wegen Herkunft, Geschlecht, Religion oder Alter dulden wir nicht. Wer so etwas erlebt oder beobachtet, wendet sich an die Geschäftsführung, den Betriebsrat oder Frau Zmugg als Vertrauensperson.
===
## 8. Fahrzeuge, EDV und Datenschutz
Dienstfahrzeuge: Partiewagen und Lkw werden nur von den eingeteilten Lenkern gefahren. Vor der Abfahrt sind Ladungssicherung, Beleuchtung und Reifen zu prüfen. Strafen für Verkehrsübertretungen trägt, wer gefahren ist. Die Fahrzeuge sind mit einem Ortungssystem ausgestattet; was damit geschieht und was nicht, steht in der Betriebsvereinbarung dazu. Im Fahrzeug wird nicht geraucht.

EDV: Zugangsdaten sind persönlich und werden nicht weitergegeben. Fremde Datenträger dürfen nicht an Betriebsrechner oder Maschinensteuerungen angesteckt werden. Verdächtige Mails nicht öffnen, sondern an Herrn Pölzl weiterleiten.

Datenschutz: Pläne, Kalkulationen und Kundendaten bleiben im Haus. Wer Unterlagen für die Baustelle braucht, nimmt nur mit, was nötig ist, und bringt es wieder retour. Ihre eigenen Daten verarbeiten wir für Lohnabrechnung, Zeiterfassung und gesetzliche Meldungen; die Information nach der Datenschutz-Grundverordnung liegt diesem Handbuch bei.

## 9. Weiterbildung
Wir zahlen, was der Betrieb braucht: Schweißerprüfungen, Kran- und Staplerausbildung, Schulungen für Hubarbeitsbühnen, Erste Hilfe. Wer darüber hinaus etwas lernen will, vom Werkmeister bis zum Sprachkurs, spricht mit der oder dem Vorgesetzten. Bei größeren Ausbildungen übernehmen wir die Kosten gegen eine Vereinbarung über die Bindung an den Betrieb.

Lehrlinge werden nach einem eigenen Ausbildungsplan durch alle Abteilungen geführt.

## 10. Wenn es einmal Schwierigkeiten gibt
Reden Sie zuerst mit der Person, um die es geht, dann mit der oder dem Vorgesetzten. Wenn das nicht hilft oder nicht möglich ist, stehen das Personalbüro, der Betriebsrat und die Geschäftsführung zur Verfügung. Für anonyme Hinweise gibt es den Briefkasten neben dem Schwarzen Brett, der nur vom Betriebsrat geleert wird.

!! Empfangsbestätigung
Ich habe das Mitarbeiterhandbuch, Ausgabe Jänner 2024, erhalten und gelesen.

Name: ______________________   Datum: ____________   Unterschrift: ______________________
(Bitte dieses Blatt abtrennen und im Personalbüro abgeben.)
""", pt=10.0, titel="Mitarbeiterhandbuch", fusszeile="Mitarbeiterhandbuch Achleitner Metallbau GmbH · Ausgabe 01/2024")

dok(P + "Reise_und_Montagerichtlinie_2024.pdf", "pdf", """
# Reise- und Montagerichtlinie

!! Achleitner Metallbau GmbH · gültig ab 01.02.2024 · ersetzt die Fassung vom 01.01.2021

## 1. Zweck
Diese Richtlinie regelt, wie Dienstreisen und Montageeinsätze genehmigt, durchgeführt und abgerechnet werden. Sie gilt für alle Beschäftigten einschließlich der Lehrlinge. Sie ergänzt die Bestimmungen der Kollektivverträge für Arbeiter und für Angestellte im Metallgewerbe; wo der Kollektivvertrag günstiger ist, gilt dieser.

Wir wollen, dass niemand für den Betrieb draufzahlt, und wir wollen, dass die Abrechnung einfach und für die Lohnabgabenprüfung nachvollziehbar ist. Beides gelingt nur, wenn die Angaben stimmen und die Belege vollständig sind.

## 2. Begriffe
Dienstreise: Eine Dienstreise liegt vor, wenn jemand im Auftrag des Betriebs den Dienstort Sankt Veit am Forst verlässt, um an einem anderen Ort zu arbeiten, etwa bei Besprechungen, Naturmaßnahmen, Abnahmen, Schulungen oder Lieferantenbesuchen.

Montageeinsatz: Arbeit auf einer Baustelle außerhalb des Betriebs. Für Monteure ist das der Regelfall. Die Bestimmungen über Taggeld und Nächtigung gelten für sie in gleicher Weise, dazu kommt die Montagezulage nach dem Kollektivvertrag.

Nahbereich: Einsatzorte im Umkreis von 12 Straßenkilometern um den Betrieb, einschließlich des Standorts Bahnhofstraße. Im Nahbereich gebührt kein Taggeld.

Reisezeit: Die Zeit vom Verlassen des Betriebs oder, wenn die Reise von zu Hause angetreten wird, der Wohnung bis zur Ankunft am Einsatzort und retour. Für Lenker eines Fahrzeugs ist Reisezeit immer Arbeitszeit. Für Mitfahrende ist die Fahrt im Partiewagen vom Betrieb zur Baustelle ebenfalls Arbeitszeit; sonstige Reisezeit außerhalb der Normalarbeitszeit wird als passive Reisezeit mit dem Normalstundensatz ohne Zuschlag vergütet.

## 3. Genehmigung
Montageeinsätze gelten mit der Einteilung durch die Projektleitung oder den Obermonteur als genehmigt. Alle anderen Dienstreisen genehmigt die oder der Vorgesetzte vor Antritt, formlos per Mail. Reisen ins Ausland und Reisen mit Kosten über 500,00 EUR genehmigt die kaufmännische Leitung.
===
## 4. Verkehrsmittel
Grundsatz: Es ist das Verkehrsmittel zu wählen, das unter Berücksichtigung von Zeit und Kosten am günstigsten ist. Für Fahrten nach Graz, Wien und Linz ist die Bahn zu prüfen; bezahlt wird die 2. Klasse, bei Fahrten über drei Stunden die 1. Klasse.

Dienstfahrzeuge: Für Montageeinsätze stehen die Partiewagen und Lkw zur Verfügung, für das Büro zwei Poolfahrzeuge, die im Kalender am Empfang reserviert werden. Tanken mit der Tankkarte, die im Fahrzeug liegt; der Kilometerstand ist beim Tanken einzugeben. Mautgebühren im Inland sind über die Vignette und die Mautbox abgedeckt.

Privates Kraftfahrzeug: Die Verwendung des eigenen Pkw ist nur zulässig, wenn kein Dienstfahrzeug frei ist und die oder der Vorgesetzte vorher zugestimmt hat. Dann gebührt das amtliche Kilometergeld von derzeit 0,42 EUR je Kilometer, für jede mitbeförderte Person zusätzlich 0,05 EUR. Mit dem Kilometergeld sind Treibstoff, Abnützung, Versicherung, Vignette und Parkgebühren abgegolten. Für Schäden am privaten Fahrzeug auf genehmigten Dienstfahrten besteht eine Dienstreise-Kaskoversicherung mit einem Selbstbehalt von 350,00 EUR, den der Betrieb übernimmt, sofern nicht grobe Fahrlässigkeit vorliegt.

Fahrtenbuch: Für jede Fahrt mit dem privaten Pkw sind Datum, Abfahrts- und Zielort, Zweck, Kilometerstand bei Beginn und Ende einzutragen. Ohne diese Angaben kann das Kilometergeld nicht steuerfrei ausbezahlt werden.

Taxi und Mietwagen: Taxi nur für Wege, die mit öffentlichen Verkehrsmitteln nicht zumutbar sind, etwa mit schwerem Gepäck oder nach 22:00 Uhr. Mietwagen bucht ausschließlich das Sekretariat.

Flug: Flüge bucht das Sekretariat in der Economy-Klasse. Bonusmeilen aus Dienstflügen sollen für Dienstflüge verwendet werden.

Verkehrsstrafen: Strafen wegen Schnellfahrens, Falschparkens oder Telefonierens am Steuer werden nicht ersetzt. Strafen wegen Überladung oder mangelhafter Ladungssicherung trägt der Betrieb, wenn die Beladung angeordnet war und der Lenker auf den Mangel hingewiesen hat.
===
## 5. Taggeld
Das Taggeld soll den Mehraufwand für Verpflegung abdecken. Es beträgt:
| Dauer der Abwesenheit vom Betrieb am Kalendertag | Taggeld EUR |
| bis 5 Stunden | 0,00 |
| mehr als 5 bis 11 Stunden | 15,00 |
| mehr als 11 Stunden | 30,00 |

Bei mehrtägigen Reisen wird jeder Kalendertag für sich gerechnet; der Tag der Abreise ab der Abfahrt, der Tag der Rückkehr von 0:00 Uhr bis zur Ankunft im Betrieb.

Kürzung: Wird ein Arbeitsessen vom Betrieb oder von Dritten bezahlt, verringert sich das Taggeld je Essen um 15,00 EUR. Das Frühstück im Hotel führt zu keiner Kürzung.

Essensbons: An Tagen mit Anspruch auf Taggeld gebührt kein Essensbon.

Ausland: Für Reisen ins Ausland gelten die Sätze der Reisegebührenvorschrift des Bundes für das jeweilige Land, zum Beispiel Deutschland 35,30 EUR, Slowenien 31,00 EUR, Italien 35,80 EUR, Vereinigtes Königreich 36,80 EUR je vollem Tag.

Lehrlinge: Lehrlinge erhalten dasselbe Taggeld wie alle anderen. Während des Besuchs der Berufsschule im Internat gebührt kein Taggeld; die Internatskosten trägt der Betrieb.

## 6. Montagezulage und Erschwernisse
Für Arbeiten auf Baustellen außerhalb des Nahbereichs gebührt Arbeitern die Montagezulage nach dem Kollektivvertrag, derzeit 1,12 EUR je Stunde. Sie gebührt neben dem Taggeld. Für Arbeiten in mehr als 15 m Höhe über dem Boden oder im Korb einer Hubarbeitsbühne über 20 m gebührt zusätzlich die Höhenzulage von 10 Prozent des Stundenlohns für die betroffenen Stunden. Die Stunden vermerkt der Obermonteur im Wochenbericht.
===
## 7. Nächtigung
Wann genächtigt wird: Eine Nächtigung ist vorgesehen, wenn der Einsatzort mehr als 100 Straßenkilometer oder mehr als 75 Minuten Fahrzeit vom Betrieb entfernt ist und der Einsatz am nächsten Tag fortgesetzt wird. Bei kürzeren Entfernungen entscheidet die Projektleitung nach Rücksprache mit der Partie.

Buchung: Unterkünfte für Montagepartien bucht das Sekretariat (Frau Temmel) auf Sammelrechnung an den Betrieb. Gebucht werden Einzelzimmer oder Doppelzimmer zur Einzelbenutzung in Gasthöfen und Hotels der mittleren Kategorie. Mehrbettzimmer werden niemandem zugemutet.

Obergrenzen je Nacht einschließlich Frühstück:
| Ort | Obergrenze EUR |
| Österreich, Landgemeinden und Bezirksstädte | 95,00 |
| Graz, Linz, Salzburg, Innsbruck | 125,00 |
| Wien | 145,00 |
| Ausland | nach Genehmigung im Einzelfall |
Liegt wegen einer Messe oder der Hauptsaison kein Zimmer innerhalb der Obergrenze vor, genehmigt die kaufmännische Leitung die Überschreitung vorab.

Selbst gebuchte Unterkunft: Wer ausnahmsweise selbst bucht und bezahlt, erhält die Kosten gegen eine Rechnung ersetzt, die auf die Achleitner Metallbau GmbH lautet.

Nächtigungsgeld ohne Beleg: Wer auf eine vom Betrieb bezahlte Unterkunft verzichtet und privat unterkommt, etwa bei Verwandten oder Freunden oder im eigenen Wohnmobil, erhält ohne weiteren Nachweis ein pauschales Nächtigungsgeld von 17,00 EUR je Nacht. Der Verzicht ist dem Sekretariat vor der Buchung mitzuteilen, damit kein Zimmer verfällt.

Minibar, Bezahlfernsehen, Wellness und private Telefonate werden nicht ersetzt. Trinkgeld für das Zimmerpersonal ist mit dem Taggeld abgegolten.

## 8. Heimfahrten bei längeren Einsätzen
Dauert ein Montageeinsatz länger als eine Woche, fährt die Partie an jedem Wochenende im Partiewagen heim; die Fahrzeit ist Arbeitszeit. Bei Einsätzen im Ausland über mehr als 500 km wird stattdessen jede zweite Woche eine Heimreise mit Bahn oder Flug bezahlt. Wer am Wochenende freiwillig am Einsatzort bleibt, erhält Taggeld und Unterkunft weiter, aber keine Überstunden.
===
## 9. Nebenkosten und Barauslagen
Ersetzt werden gegen Beleg: Parkgebühren und Garagen bei Fahrten mit Dienstfahrzeugen, Maut im Ausland, öffentliche Verkehrsmittel am Einsatzort, Kleinmaterial und Werkzeug bis 100,00 EUR je Einkauf, wenn auf der Baustelle etwas fehlt (darüber nur nach Anruf beim Einkauf), Bewirtung von Geschäftspartnern nach vorheriger Zustimmung der Geschäftsführung mit Angabe der Teilnehmenden und des Anlasses.

Nicht ersetzt werden: Verpflegung (dafür gibt es das Taggeld), Kleidung, Reinigung, private Wege.

## 10. Vorschuss
Für Einsätze mit mehr als drei Nächtigungen oder für Reisen ins Ausland zahlt die Buchhaltung auf Wunsch einen Vorschuss in der Höhe der voraussichtlichen Taggelder aus. Der Obermonteur erhält für Barauslagen der Partie eine Handkasse von 200,00 EUR, die er mit der Reiseabrechnung auffüllen lässt.

## 11. Abrechnung
Formular: Abgerechnet wird mit dem Formular „Reiseabrechnung“, das eine laufende Belegnummer (RK-Jahr-Monat-Nummer) von der Buchhaltung erhält. Für Montagepartien füllt der Obermonteur die Zeiten für alle aus; jede Person unterschreibt ihre Abrechnung selbst.

Frist: Die Abrechnung ist binnen zwei Wochen nach dem Ende der Reise bei der oder dem Vorgesetzten abzugeben, spätestens aber am fünften Arbeitstag des Folgemonats. Ansprüche, die nicht binnen sechs Monaten geltend gemacht werden, verfallen.

Prüfung: Die oder der Vorgesetzte bestätigt die sachliche Richtigkeit, die Buchhaltung (Frau Kaltenegger) prüft Sätze und Belege. Taggelder und Kilometergelder werden mit dem nächsten Lohn überwiesen, Barauslagen auf Wunsch sofort aus der Kassa.

Belege: Originalbelege oder lesbare Fotos über das Belegpostfach. Thermopapier bitte sofort fotografieren, es verblasst. Belege ohne Datum oder ohne erkennbaren Aussteller können nicht anerkannt werden.

Falsche Angaben: Wer bewusst falsche Zeiten oder Kilometer angibt oder private Ausgaben einreicht, riskiert die Entlassung.

## 12. Inkrafttreten
Diese Richtlinie gilt ab 01.02.2024. Die Sätze werden jeweils zum Jahreswechsel überprüft und bei Änderungen des Kollektivvertrags oder der steuerlichen Grenzen angepasst. Der Betriebsrat wurde angehört.

Sankt Veit am Forst, am 22.01.2024

Mag. Sabine Achleitner-Roth, kaufmännische Leitung
""", pt=10.0, titel="Reise- und Montagerichtlinie", fusszeile="Reise- und Montagerichtlinie · Achleitner Metallbau GmbH · Fassung 02/2024")

# ---------------------------------------------------------------------------
# Lehrlinge
# ---------------------------------------------------------------------------
dok(LEHR + "Lehrvertrag_Ferstl_Lukas.pdf", "scan", """
# Lehrvertrag

!! Lehrberechtigter
Achleitner Metallbau GmbH, Industriestraße 8, 8472 Sankt Veit am Forst
Ausbilder: Elvir Hodžić (Ausbilderprüfung 2009), Stellvertreter Ing. Thomas Wurzinger

!! Lehrling
Lukas Ferstl, geboren am 12.03.2006 in Murfeld
wohnhaft Am Rain 4, 8473 Weitenbach
Gesetzlicher Vertreter: Josef Ferstl (Vater), selbe Anschrift

!! Lehrberuf
Metalltechnik, Hauptmodul Stahlbautechnik (Modullehrberuf)

!! Lehrzeit
Dauer: 3 Jahre und 6 Monate
Beginn: 01.09.2022    Ende: 28.02.2026
Anrechnung von Vorzeiten: keine
Die ersten drei Monate gelten als Probezeit, in der beide Seiten das Lehrverhältnis jederzeit ohne Angabe von Gründen lösen können.

!! Lehrlingseinkommen laut Kollektivvertrag (brutto je Monat, Stand 2022)
| Lehrjahr | Betrag EUR |
| 1. Lehrjahr | 760,00 |
| 2. Lehrjahr | 950,00 |
| 3. Lehrjahr | 1.240,00 |
| 4. Lehrjahr | 1.640,00 |
Erhöhungen des Kollektivvertrags gelten ab ihrem Inkrafttreten.

!! Berufsschule
Landesberufsschule Murfeld, lehrgangsmäßiger Unterricht, je Lehrjahr ein Lehrgang von zehn Wochen, im vierten Lehrjahr fünf Wochen. Die Kosten für das Internat trägt der Lehrberechtigte.
===
!! Pflichten des Lehrberechtigten
Der Lehrberechtigte vermittelt dem Lehrling die Fertigkeiten und Kenntnisse des Berufsbildes nach dem betrieblichen Ausbildungsplan, stellt Werkzeug, Arbeitskleidung und Schutzausrüstung kostenlos bei, gibt die für Schule und Prüfungen nötige Zeit frei und ersetzt die Prüfungstaxe für den ersten Antritt zur Lehrabschlussprüfung.

!! Pflichten des Lehrlings
Der Lehrling bemüht sich, die Fertigkeiten und Kenntnisse des Lehrberufs zu erlernen, befolgt die Weisungen des Ausbilders und die Sicherheitsvorschriften, geht mit Werkzeug und Material sorgsam um, führt das Ausbildungsheft und legt die Schulzeugnisse unaufgefordert vor. Bei Krankheit verständigt er den Betrieb am selben Tag vor 6:30 Uhr.

!! Arbeitszeit
38,5 Stunden in der Woche. Bis zur Vollendung des 18. Lebensjahres gelten die Bestimmungen des Kinder- und Jugendlichen-Beschäftigungsgesetzes: keine Überstunden, keine Arbeit vor 6:00 Uhr, Arbeiten an Kran und Stapler erst nach der jeweiligen Ausbildung und nur unter Aufsicht.

!! Urlaub
25 Arbeitstage je Lehrjahr, nach Möglichkeit in den Schulferien.

!! Besondere Vereinbarungen
1. Bei ausgezeichnetem Erfolg in der Berufsschule erhält der Lehrling eine Prämie von 200,00 EUR, bei gutem Erfolg 100,00 EUR je Lehrgang.
2. Der Betrieb bezahlt im dritten Lehrjahr den Staplerführerausweis und die Schweißerprüfung im Verfahren 135.
3. Bei bestandener Lehrabschlussprüfung mit Auszeichnung übernimmt der Betrieb die Kosten des Führerscheins der Klasse B bis 1.800,00 EUR, sofern das Dienstverhältnis danach mindestens zwölf Monate fortgesetzt wird.
4. Nach dem Ende der Lehrzeit besteht die gesetzliche Behaltezeit von drei Monaten.

Sankt Veit am Forst, am 22.08.2022

______________________     ______________________     ______________________
Lehrberechtigter              Lehrling                         Gesetzl. Vertreter

Bei der Lehrlingsstelle protokolliert unter Nr. 6-2022-04418.
""", schrift="serif", stempel="PROTOKOLLIERT|Lehrlingsstelle|26. Sep. 2022", stempel_pos=(0.6, 0.86))

dok(LEHR + "Ausbildungsplan_Metalltechnik_Stahlbau.pdf", "pdf", """
# Betrieblicher Ausbildungsplan

!! Lehrberuf Metalltechnik · Hauptmodul Stahlbautechnik · Lehrzeit 3 ½ Jahre
Achleitner Metallbau GmbH · Fassung September 2024 · erstellt von E. Hodžić und Ing. T. Wurzinger

## Wozu dieser Plan dient
Der Plan legt fest, was unsere Lehrlinge in welchem Lehrjahr in welcher Abteilung lernen, wer dafür verantwortlich ist und woran wir erkennen, dass es sitzt. Er setzt das Berufsbild der Ausbildungsordnung für unseren Betrieb um. Lehrlinge, Ausbilder und Eltern erhalten je ein Exemplar. Der Plan ist kein starres Korsett: Wenn ein großer Auftrag eine gute Gelegenheit zum Lernen bietet, darf die Reihenfolge getauscht werden, aber am Ende des Lehrjahres muss alles abgehakt sein.

## Wer ausbildet
| Aufgabe | Person |
| Ausbilder, Gesamtverantwortung | Elvir Hodžić, Werkstattleiter |
| Stellvertretung, Schweißtechnik, Prüfungsvorbereitung | Ing. Thomas Wurzinger |
| Zuschnitt, Plasmaschneidtisch, Säge | Stefan Uhl |
| Schweißen | Bogdan Ilić |
| Montage | Anton Gschier |
| Oberflächen, Pulverbeschichtung | Schichtführung Bahnhofstraße |
| Arbeitssicherheit, Qualitätsprüfung | Sandra Zmugg |
| Technisches Büro, Lesen und Erstellen von Plänen | Dominik Pölzl |
| Verträge, Schule, Förderungen | Monika Stradner |

## Grundsätze
1. Lehrlinge sind zum Lernen da. Hilfsarbeiten wie Kehren, Entgraten oder Sortieren gehören dazu, dürfen aber nicht den Tag füllen.
2. Jede neue Tätigkeit wird zuerst vorgezeigt, dann unter Aufsicht geübt, dann selbständig ausgeführt und kontrolliert.
3. Das Ausbildungsheft wird wöchentlich geführt und am Monatsende vom Ausbilder abgezeichnet.
4. Fehler sind erlaubt, Verschweigen nicht.
5. Wer unter 18 ist, macht keine Überstunden und arbeitet nicht vor 6:00 Uhr.
===
## Erstes Lehrjahr: Grundlagen in der Werkstatt
Ziel: Der Lehrling kennt den Betrieb, arbeitet sicher und beherrscht die Grundfertigkeiten der Metallbearbeitung von Hand und an einfachen Maschinen.

| Zeitraum | Abteilung | Inhalte | Verantwortlich |
| September | Einführung | Betriebsrundgang, Erstunterweisung, Schutzausrüstung, Verhalten bei Unfällen, Brandschutz | Zmugg, Hodžić |
| Oktober bis Dezember | Lehrwerkbank Halle 1 | Messen und Anreißen, Feilen, Sägen, Bohren, Senken, Gewindeschneiden, Übungsstücke laut Mappe | Hodžić |
| Jänner bis März | Zuschnitt Halle 2 | Werkstoffkunde am Lager, Profile und Bleche erkennen, Bandsäge, Tafelschere, Bedienen des Hallenkrans nur als Zuseher | Uhl |
| April bis Juni | Zusammenbau | Heften unter Aufsicht, Richten, Winkel und Maße prüfen, einfache Rahmen und Konsolen | Ilić, Hodžić |
| Juli und August | Pulverbeschichtung (zwei Wochen), danach Zusammenbau | Vorbehandlung, Aufhängen, Schichtdicke messen | Schichtführung |

Schule: erster Lehrgang, zehn Wochen, meist ab November.

Nachweise am Ende des Lehrjahres: Übungsstück „Schraubstock“ nach Plan auf ±0,2 mm, Probeheftung Rahmen 600 x 400 mm, mündliche Fragen zur Arbeitssicherheit (Zmugg).

Im ersten Lehrjahr bleiben die Lehrlinge ausnahmslos im Betrieb.

## Zweites Lehrjahr: Schweißen und Zusammenbau
Ziel: Der Lehrling schweißt Kehlnähte im Verfahren 135 in den Positionen PA und PB prüfungsreif, baut Bauteile nach Plan zusammen und liest Werkstattpläne sicher.

| Zeitraum | Abteilung | Inhalte | Verantwortlich |
| September bis November | Schweißerei | Grundkurs MAG im Betrieb (40 Stunden), Nahtvorbereitung, Kehlnähte PA und PB, Sichtprüfung, Nahtfehler erkennen | Ilić, Wurzinger |
| Dezember bis Februar | Zusammenbau Stiegen und Geländer | Stiegenwangen, Stufen, Geländerfelder, Edelstahl: Schleifen und Bürsten | Hodžić |
| März bis Mai | Schweißerei | Stumpfnähte, Position PF, Einführung WIG (141) an Edelstahl | Ilić |
| Juni bis August | Zuschnitt | Bohranlage, Plasmaschneidtisch als zweiter Bediener, Stücklisten lesen | Uhl, Pölzl |

Schule: zweiter Lehrgang, zehn Wochen.

Nachweise: Arbeitsprobe Kehlnaht nach EN ISO 9606-1 intern (Bruchprobe), Zusammenbau einer Podeststiege mit vier Stufen nach Plan.
===
## Einsätze außerhalb des Betriebs
Montagen beim Kunden sind für viele der spannendste Teil der Lehre, aber auch der gefährlichste. Deshalb gilt:

1. Lehrlinge begleiten eine Montagepartie frühestens ab dem zweiten Lehrjahr, und zwar erst nach dem bestandenen internen Nachweis im Zusammenbau und nach der Unterweisung „Persönliche Schutzausrüstung gegen Absturz“.
2. Im zweiten Lehrjahr sind es höchstens vier Wochen im Jahr, verteilt auf einzelne Tage oder Wochen, immer in der Partie 1 bei Anton Gschier.
3. Ab dem dritten Lehrjahr sind bis zu zwölf Wochen im Jahr vorgesehen.
4. Wer noch nicht 18 ist, arbeitet nicht in Höhen über 4 m ohne festes Gerüst, bedient keine Hubarbeitsbühne, schlägt keine Lasten an und übernachtet nicht am Montageort. Der Obermonteur bringt ihn am Abend heim oder der Einsatz unterbleibt.
5. Auf jedem Einsatz ist dem Lehrling ein Monteur namentlich als Aufsicht zugeteilt. Das steht im Wochenbericht.
6. Der Lehrling schreibt über jeden Einsatz eine halbe Seite ins Ausbildungsheft: Was wurde montiert, was habe ich gemacht, was war neu.

## Drittes Lehrjahr: Stahlbau und Montage
Ziel: Der Lehrling fertigt Bauteile des Stahlbaus selbständig, arbeitet in der Montagepartie mit und legt die Schweißerprüfung ab.

| Zeitraum | Abteilung | Inhalte | Verantwortlich |
| September bis November | Zusammenbau Stahlbau | Stützen, Träger, Kopf- und Fußplatten, Anschlüsse bohren und verschrauben, vorgespannte Verbindungen, Anziehprotokoll | Hodžić |
| Dezember bis Februar | Schweißerei | Vorbereitung und Ablegen der Schweißerprüfung 135 (Kehlnaht und Stumpfnaht), Schweißanweisung lesen | Wurzinger, Ilić |
| März bis Mai | Montage, Partie 1 | Einmessen, Verankern, Ausrichten, Verschrauben, Geländermontage, Abdichten | Gschier |
| Juni | Kurse | Staplerführerausweis (extern), Anschlagen von Lasten (ab 18) | Stradner |
| Juli und August | Montage oder Zusammenbau nach Auftragslage | Vertiefung | Gschier, Hodžić |

Schule: dritter Lehrgang, zehn Wochen.

Nachweise: Schweißerprüfbescheinigung, selbständig gefertigte Stütze mit Kopf- und Fußplatte nach Plan einschließlich Prüfprotokoll.
===
## Viertes Lehrjahr (letztes Halbjahr): Vertiefung und Prüfung
Ziel: Der Lehrling arbeitet wie eine angehende Fachkraft und ist auf die Lehrabschlussprüfung vorbereitet.

| Zeitraum | Abteilung | Inhalte | Verantwortlich |
| September und Oktober | Technisches Büro (drei Wochen), danach Zusammenbau | Vom 3D-Modell zum Werkstattplan, Stückliste, NC-Daten; eigenes kleines Projekt von der Stückliste bis zur Endkontrolle | Pölzl, Hodžić |
| November und Dezember | Schule (fünf Wochen), Qualitätsprüfung | Maßkontrolle, Schichtdickenmessung, Sichtprüfung von Nähten, Dokumentation nach EN 1090 | Zmugg |
| Jänner und Februar | Prüfungsvorbereitung | Prüfstück der vergangenen Jahre unter Zeitvorgabe, Fachgespräch üben, Wiederholung Fachrechnen und Werkstoffkunde | Wurzinger |

Lehrabschlussprüfung: Der Betrieb meldet den Lehrling spätestens vier Monate vor dem Ende der Lehrzeit an und bezahlt die Prüfungstaxe für den ersten Antritt. Für die Prüfungsvorbereitung stehen in den letzten sechs Wochen jeden Freitag vier Stunden an der Lehrwerkbank zur Verfügung. Wurzinger nimmt zwei Wochen vor dem Termin eine Probeprüfung ab.

## Wahlmöglichkeiten
Lehre mit Matura: Der Betrieb unterstützt die Berufsreifeprüfung. Für die Kurse am Bildungszentrum Murfeld wird an einem Nachmittag je Woche freigegeben, die Kursgebühren sind für Lehrlinge kostenlos.
Zusatzmodul: Auf Wunsch und bei entsprechender Leistung kann das Spezialmodul Konstruktionstechnik angehängt werden; die Lehrzeit verlängert sich dadurch auf vier Jahre.
Auslandspraktikum: Im dritten Lehrjahr sind vier Wochen bei einem Partnerbetrieb im Ausland über ein Förderprogramm möglich. Bisher waren zwei Lehrlinge in Südtirol.
===
## Schule und Betrieb
Vor jedem Lehrgang spricht der Ausbilder mit dem Lehrling durch, was in der Schule drankommt. Nach dem Lehrgang wird das Zeugnis gemeinsam angeschaut. Bei einem Nicht genügend organisiert der Betrieb Nachhilfe (bis zu 20 Stunden, bezahlt vom Betrieb, in der Freizeit des Lehrlings). Frau Stradner hält den Kontakt zur Schule und zum Internat.

## Rückmeldung und Beurteilung
Zweimal im Jahr, im Februar und im August, führt der Ausbilder mit jedem Lehrling ein Gespräch anhand des Beurteilungsbogens. Beurteilt werden Fachkönnen, Arbeitsweise, Sicherheit, Pünktlichkeit und Zusammenarbeit auf einer Skala von 1 bis 5. Der Lehrling beurteilt umgekehrt die Ausbildung. Bei Lehrlingen unter 18 werden die Eltern einmal im Jahr dazu eingeladen.

## Prämien
| Anlass | Prämie EUR |
| Berufsschule mit ausgezeichnetem Erfolg, je Lehrgang | 200,00 |
| Berufsschule mit gutem Erfolg, je Lehrgang | 100,00 |
| Lehrabschlussprüfung mit gutem Erfolg | 300,00 |
| Lehrabschlussprüfung mit Auszeichnung | 500,00 und Führerschein B bis 1.800,00 |
| Teilnahme am Landeslehrlingswettbewerb | 150,00 und zwei freie Tage |

## Nach der Lehre
Wer die Lehre bei uns abschließt, bekommt ein Angebot für ein unbefristetes Dienstverhältnis, sofern nicht schwerwiegende Gründe dagegen sprechen. Die Einstufung erfolgt in die Lohngruppe 3. Im ersten Jahr nach der Lehre folgen in der Regel die Kranausbildung und die Schulung für Hubarbeitsbühnen.

## Änderungen gegenüber der Fassung 2022
- Plasmaschneidtisch in das zweite Lehrjahr aufgenommen
- Drei Wochen technisches Büro im vierten Lehrjahr neu
- Regeln für Einsätze außerhalb des Betriebs genauer gefasst (nach der Überprüfung durch das Arbeitsinspektorat im Mai 2024, keine Beanstandung)
""", pt=10.0, titel="Ausbildungsplan Metalltechnik", fusszeile="Ausbildungsplan Metalltechnik – Stahlbautechnik · Achleitner Metallbau GmbH · 09/2024")

# Ziel einer umschriebenen Frage: Jahreszeugnis der Berufsschule als Handyfoto
dok(LEHR + "IMG_4610.jpg", "foto", """
>> Landesberufsschule Murfeld
>> Schulstraße 12, 8470 Murfeld

# Jahreszeugnis

Schuljahr 2024/25 · 3. Klasse · Lehrgang von 30.09.2024 bis 06.12.2024
Lehrberuf: Metalltechnik – Stahlbautechnik

Ferstl Lukas, geboren am 12.03.2006
Lehrbetrieb: Achleitner Metallbau GmbH, Sankt Veit am Forst

| Pflichtgegenstand | Beurteilung |
| Politische Bildung | Gut |
| Deutsch und Kommunikation | Befriedigend |
| Berufsbezogenes Englisch | Gut |
| Angewandte Wirtschaftslehre | Gut |
| Fachkunde Stahlbau | Sehr gut |
| Angewandte Mathematik | Gut |
| Fachzeichnen mit CAD | Sehr gut |
| Laboratoriumsübungen Schweißtechnik | Sehr gut |
| Praktische Arbeit | Sehr gut |

Versäumte Unterrichtsstunden: 8, davon unentschuldigt: 0
Verhalten im Internat: sehr zufriedenstellend

Er hat die 3. Klasse mit gutem Erfolg abgeschlossen und ist zum Aufsteigen in die 4. Klasse berechtigt.

Murfeld, am 06.12.2024
Klassenvorstand: Dipl.-Päd. Ing. Erwin Gratzer · Direktorin: OSR Maria Plöschberger
""", nn=True, pt=11.5)

dok(LEHR + "Beurteilungsbogen_Ferstl_2024-08.docx", "docx", """
# Beurteilungsbogen Lehrling

Lehrling: Lukas Ferstl · Lehrberuf Metalltechnik, Stahlbautechnik · Ende 2. Lehrjahr
Gespräch am 27.08.2024 · Ausbilder: Elvir Hodžić · dabei: Anton Gschier (Montage)

Skala: 1 = hervorragend, 2 = gut, 3 = entspricht, 4 = mit Schwächen, 5 = entspricht nicht

| Kriterium | Punkte | Bemerkung des Ausbilders |
| Fachkönnen Schweißen | 2 | Kehlnähte PB sauber, Stumpfnaht PF noch ungleichmäßig, Wurzel fällt manchmal durch |
| Fachkönnen Zusammenbau | 1 | Podeststiege im Mai ohne Nacharbeit, misst zweimal |
| Lesen von Plänen | 2 | Schnitte und Details sicher, bei Schweißsymbolen noch nachfragen |
| Arbeitsweise, Sorgfalt | 2 | arbeitet ruhig, räumt auf, Werkzeugkiste vollständig |
| Arbeitssicherheit | 2 | Brille und Gehörschutz immer; einmal im Juli ohne Helm unter dem Kran, ermahnt |
| Pünktlichkeit | 3 | viermal zu spät seit Februar (Moped), seit er mit Draxler mitfährt besser |
| Zusammenarbeit | 1 | in der Partie beliebt, fragt nach, hilft dem Lehrling im 1. Lehrjahr |
| Ausbildungsheft | 3 | wird geführt, aber oft erst am Monatsende in einem Zug |

## Rückmeldung von der Montage (Gschier)
War heuer in Summe fünf Wochen mit der Partie 1 unterwegs, vor allem Sonnleiten. Stellt sich geschickt an beim Setzen der Anker und beim Ausrichten. Braucht noch Gefühl dafür, wann man den Polier fragen muss und wann nicht.

## Rückmeldung des Lehrlings an den Betrieb
Wünscht sich mehr Zeit an der WIG-Anlage und möchte beim Plasmaschneidtisch auch programmieren, nicht nur auflegen. Findet die Wochen auf Montage am besten. Internat in Murfeld sei in Ordnung, das Essen weniger.

## Vereinbarungen bis Februar 2025
1. Stumpfnaht PF: jeden zweiten Freitag zwei Stunden Übung mit Ilić, Ziel Schweißerprüfung im Jänner.
2. Ausbildungsheft wöchentlich, Hodžić zeichnet jeden ersten Montag ab.
3. Zwei Tage bei Pölzl am Schachtelprogramm im November nach der Schule.
4. Anmeldung zur Lehre mit Matura wird überlegt, Rückmeldung bis Ende Oktober.

Unterschriften: E. Hodžić · L. Ferstl
""", autor="E. Hodžić", titel="Beurteilungsbogen")

dok(LEHR + "scan_0431.pdf", "scan", """
>> Lehrlingsstelle Steiermark
>> Prüfungsservice
>> Prüfungsgasse 7, 8010 Graz
>> Tel. 0316 555 601 · pruefung@lehrlingsstelle-stmk.example

Herrn
Lukas Ferstl
Am Rain 4
8473 Weitenbach

>> Prüfungsnummer: LAP-2025-0347
>> Graz, am 09.12.2024

!! Zulassung und Einladung zur Lehrabschlussprüfung im Lehrberuf Metalltechnik – Stahlbautechnik

Sehr geehrter Herr Ferstl,

auf Grund Ihres Antrags vom 18.11.2024 werden Sie zur Lehrabschlussprüfung zugelassen. Da Sie die letzte Klasse der Berufsschule noch nicht abgeschlossen haben, umfasst die Prüfung den praktischen und den theoretischen Teil; der theoretische Teil entfällt, wenn Sie bis zum Prüfungstag das positive Abschlusszeugnis der Berufsschule vorlegen.

| Teil | Termin | Ort |
| Praktische Prüfung: Prüfarbeit (7 Stunden) | Dienstag, 11.02.2025, 7:00 Uhr | Lehrwerkstätte des Bildungszentrums Murfeld, Gewerbepark 3 |
| Fachgespräch (rund 20 Minuten) | Mittwoch, 12.02.2025, ab 13:00 Uhr | ebendort, Raum 2.04 |
| Theoretische Prüfung, falls erforderlich | Mittwoch, 12.02.2025, 8:00 Uhr | ebendort, Raum 1.12 |

Mitzubringen sind: amtlicher Lichtbildausweis, diese Einladung, Arbeitskleidung, Sicherheitsschuhe, Schutzbrille, Schweißerschutz, Messschieber, Stahlmaßstab, Anschlagwinkel, Reißnadel, Körner, Schreibzeug und ein nicht programmierbarer Taschenrechner. Maschinen, Schweißgeräte und Material werden gestellt.

Die Prüfungstaxe von 127,00 EUR wurde vom Lehrbetrieb Achleitner Metallbau GmbH am 25.11.2024 einbezahlt.

Sollten Sie am Antreten verhindert sein, ersuchen wir um Verständigung bis spätestens zehn Tage vor dem Termin. Bei unentschuldigtem Fernbleiben verfällt die Prüfungstaxe.

Wir wünschen Ihnen viel Erfolg.

Mit freundlichen Grüßen
Karin Suppan, Prüfungsservice

Ergeht in Kopie an den Lehrbetrieb.
""", nn=True, stempel="EINGELANGT|11. Dez. 2024|Personalbüro", stempel_pos=(0.08, 0.88))

dok(LEHR + "neu.txt", "txt", """Telefonnotiz 21.11.2024, 10:40, Stradner

Anruf Fr. Plöschberger, Direktion Berufsschule, wegen Tobias Reinprecht (2. Lj., derzeit im Lehrgang)

- 14 Fehlstunden seit Lehrgangsbeginn, davon 6 unentschuldigt (zwei Montage hintereinander erst zu Mittag gekommen)
- im Internat zweimal nach 22 Uhr nicht am Zimmer, einmal Verwarnung durch Erzieher
- Leistungen: Fachrechnen gefährdet, in der Werkstätte dagegen gut, Lehrer sagt "kann es, wenn er will"
- Schule schlägt Gespräch vor, Lehrling + Ausbilder + Klassenvorstand, noch vor der Schularbeit am 3.12.

Mit Elvir gesprochen (11:15): fährt am Mi 27.11. um 14 Uhr selbst nach Murfeld. Eltern verständigt, Mutter kommt mit.
Tobias angerufen (Pause 12:05): gibt zu, dass er an den Sonntagen nicht mehr ins Internat gefahren ist, sondern Montag früh mit dem Bus, und der geht erst um 9. Ab jetzt bringt ihn Sonntagabend der Vater.

Nachhilfe Fachrechnen: beim Bildungszentrum nachfragen, 10 Std. auf unsere Kosten laut Ausbildungsplan. -> erledigt 22.11., Start nach dem Lehrgang, Di 16-18 Uhr

Lernprämie für diesen Lehrgang fällt voraussichtlich aus.

WV: 28.11. Rückfrage bei Elvir, wie das Gespräch war
""", nn=True)

# Ziel einer umschriebenen Frage: Folien für den Berufsinformationstag
dok(LEHR + "Präsentation2.pptx", "pptx", folien=[
    ("Lehre bei Achleitner Metallbau", ["Berufsinformationstag der Polytechnischen Schule Murfeld", "21.11.2024 · Elvir Hodžić und Jana Wölfl"]),
    ("Was wir bauen", [
        "Hallen aus Stahl, zum Beispiel für die Kernstock Logistik",
        "Stiegen und Fluchtstiegen, zuletzt am Landesklinikum",
        "Brücken: den Steg über den Forstbach kennt ihr alle",
        "Balkone, Geländer, Vordächer, Fassaden aus Stahl und Glas",
        "Alles wird bei uns in Sankt Veit gefertigt und von unseren Leuten montiert"]),
    ("Der Lehrberuf Metalltechnik – Stahlbautechnik", [
        "Dauer: dreieinhalb Jahre", "Messen, Sägen, Bohren, Schweißen, Zusammenbauen, Montieren",
        "Ihr lernt MAG- und WIG-Schweißen und macht die Schweißerprüfung",
        "Arbeiten am Plasmaschneidtisch und an der Bohranlage",
        "Berufsschule in Murfeld, zehn Wochen im Jahr, Internat zahlt der Betrieb"]),
    ("Was ihr mitbringen solltet", [
        "Freude am Arbeiten mit den Händen", "Räumliches Vorstellungsvermögen",
        "In Mathematik kein Fünfer", "Schwindelfrei ist kein Nachteil",
        "Pünktlich und verlässlich sein ist wichtiger als jedes Zeugnis"]),
    ("Lehrlingseinkommen", [
        "1. Lehrjahr: 850 EUR brutto im Monat", "2. Lehrjahr: 1.060 EUR", "3. Lehrjahr: 1.380 EUR", "4. Lehrjahr: 1.820 EUR",
        "14-mal im Jahr, dazu Prämien für gute Leistungen in der Berufsschule",
        "Nach der Lehre als Facharbeiter rund 2.900 EUR brutto"]),
    ("Was es bei uns noch gibt", [
        "Arbeitskleidung und Sicherheitsschuhe gratis", "Staplerschein im dritten Lehrjahr",
        "Führerschein B geschenkt bei Abschluss mit Auszeichnung", "Lehre mit Matura möglich",
        "Vier Wochen Praktikum in Südtirol", "Fünf Lehrlinge, eigene Lehrwerkbank, ein Ausbilder, der Zeit hat"]),
    ("Jana erzählt", [
        "Seit September 2024 im 1. Lehrjahr", "Vorher: Polytechnische Schule Murfeld, Fachbereich Metall",
        "Zwei Schnuppertage im Februar haben den Ausschlag gegeben",
        "Bisher gebaut: Schraubstock, Grillrost, Rahmen für ein Hoftor",
        "Tipp: schnuppern gehen und sich nicht einreden lassen, das sei nichts für Mädchen"]),
    ("So kommt ihr zu uns", [
        "Schnuppern: jederzeit, ein bis fünf Tage, Anruf bei Frau Stradner genügt (03453 555 40-14)",
        "Bewerbung für Herbst 2025 bis 28.02.2025: Lebenslauf und letztes Zeugnis",
        "Aufnahmetest: eine Stunde Rechnen und räumliches Denken, danach ein Werkstück feilen",
        "Wir nehmen 2025 drei Lehrlinge auf"]),
], autor="E. Hodžić", nn=True)

dok(LEHR + "Vereinbarung_Schnupperlehre_Koinegg.pdf", "pdf", KOPF + """

# Vereinbarung über berufspraktische Tage (Schnupperlehre)

Betrieb: Achleitner Metallbau GmbH, Industriestraße 8, 8472 Sankt Veit am Forst
Betreuer im Betrieb: Elvir Hodžić, Werkstattleiter

Schülerin: Miriam Koinegg, geboren am 04.09.2010, wohnhaft Wiesenweg 3, 8472 Sankt Veit am Forst
Schule: Mittelschule Sankt Veit am Forst, 4. Klasse
Erziehungsberechtigte: Claudia Koinegg, Tel. 0664 555 27 90

Zeitraum: Montag, 17.02.2025, bis Mittwoch, 19.02.2025 (individuelle Berufsorientierung außerhalb der Unterrichtszeit, Semesterferien)
Tägliche Anwesenheit: 7:30 bis 13:30 Uhr mit einer halben Stunde Pause

## Zweck
Die Schnupperlehre dient ausschließlich dem Kennenlernen des Lehrberufs Metalltechnik. Sie ist kein Arbeitsverhältnis. Die Schülerin wird nicht in den Arbeitsprozess eingegliedert, erhält kein Entgelt und unterliegt keiner Arbeitspflicht.

## Programm
Tag 1: Sicherheitsunterweisung, Rundgang, Lehrwerkbank: Anreißen, Sägen, Feilen (Schlüsselanhänger).
Tag 2: Zuschauen in der Schweißerei hinter der Schutzwand, Schweißsimulator, Biegen eines Kerzenständers.
Tag 3: Pulverbeschichtung (das eigene Werkstück wird beschichtet), Gespräch mit einem Lehrling, Abschluss mit dem Ausbilder.

## Sicherheit
Die Schülerin arbeitet nur an der Lehrwerkbank und nur mit Handwerkzeug. Maschinen, Kran, Stapler und Schweißgeräte bedient sie nicht. Schutzbrille, Gehörschutz, Handschuhe und Arbeitsmantel stellt der Betrieb; feste, geschlossene Schuhe sind mitzubringen. Lange Haare sind zusammenzubinden, Schmuck ist abzulegen.

## Versicherung
Während der Schnupperlehre besteht der Schutz der gesetzlichen Schülerunfallversicherung. Für Schäden, die die Schülerin im Betrieb verursacht, haftet der Betrieb im Rahmen seiner Betriebshaftpflicht, ausgenommen bei Vorsatz.

## Verpflegung
Jause und Getränke bekommt die Schülerin vom Betrieb.

Sankt Veit am Forst, am 20.01.2025

______________________     ______________________     ______________________
Betrieb (M. Stradner)        Erziehungsberechtigte          Schülerin
""", pt=10.0, fusszeile=FUSS_AM)

# ---------------------------------------------------------------------------
# Fragen: (Frage, Pfad relativ zum Korpus, Art)
# ---------------------------------------------------------------------------
FRAGEN = [
    # wortgleich (6)
    ("Lehrvertrag Ferstl Metalltechnik Probezeit Lehrlingseinkommen", LEHR + "Lehrvertrag_Ferstl_Lukas.pdf", "wortgleich"),
    ("Stellenanzeige Schweißer MAG WIG Überzahlung Probeschweißen", BEW + "Stellenanzeige_Schweisser_2024.pdf", "wortgleich"),
    ("Zusatzvereinbarung Homeoffice Pölzl Dienstag Donnerstag", DV + "Zusatzvereinbarung_Homeoffice_Poelzl.docx", "wortgleich"),
    ("Betriebsvereinbarung Alkohol Suchtmittel Stufenplan", BVO + "BV_Alkohol_Suchtmittel_unterschrieben.pdf", "wortgleich"),
    ("Saldenliste Zeitguthaben Überstunden Stand 30.09.2024", ZEIT + "Mappe1.xlsx", "wortgleich"),
    ("Dienstzeugnis Schantl Telefonzentrale Referenzmappe", ZG + "Dienstzeugnis_Schantl_Manuela.docx", "wortgleich"),
    # nummer (4)
    ("12 E 2317/24k", LOHN + "scan_0455.pdf", "nummer"),
    ("LAP-2025-0347", LEHR + "scan_0431.pdf", "nummer"),
    ("Zertifikat BZM-24-3391", SCH + "Teilnahme_Kranfuehrer_Uhl.pdf", "nummer"),
    ("Beleg RK-2024-10-006", LOHN + "Reiseabrechnung_Gschier_2024-10.pdf", "nummer"),
    # tippfehler (4)
    ("urlaubslsite 2024 resturlab", ZEIT + "Urlaubsliste_2024.xlsx", "tippfehler"),
    ("endabrechng niederl urlaubsersatzleistg", LOHN + "Endabrechnung_Niederl_2024-09.pdf", "tippfehler"),
    ("prasentation einfuhrungstag neue mitarbeter", SCH + "Einfuehrungstag_neue_Mitarbeiter.pptx", "tippfehler"),
    ("zwischnzeugnis pretenthaler", ZG + "scan_0399.pdf", "tippfehler"),
    # serie (8)
    ("Wer hat die Samstagsarbeit der Montagepartie bei Kernstock angeordnet?", ZEIT + "Stunden_Montage_KW38.xlsx", "serie"),
    ("In welcher Woche hatte die Montagepartie Stehzeit, weil der Kran wegen Sturm nicht heben durfte?", ZEIT + "Mappe3.xlsx", "serie"),
    ("Wie hoch waren die Bruttobezüge in der Lohnübersicht für Juni 2024 mit dem Urlaubszuschuss?", LOHN + "export (3).pdf", "serie"),
    ("In welcher Lohnübersicht ist das Jubiläumsgeld für 25 Dienstjahre ausbezahlt worden?", LOHN + "Lohnuebersicht_2024-10.pdf", "serie"),
    ("Wer war der Vortragende beim Erste-Hilfe-Auffrischungskurs im März 2024?", SCH + "scan_0388.pdf", "serie"),
    ("Wie viele Unterrichtseinheiten hatte die Schulung für Hubarbeitsbühnen, die der Gschier gemacht hat?", SCH + "Teilnahme_Hubarbeitsbuehne_Gschier.pdf", "serie"),
    ("Welche Zulage je Stunde steht im Dienstvertrag des Obermonteurs?", DV + "Dienstvertrag_Gschier_Anton_Neufassung.pdf", "serie"),
    ("Wessen Urlaubsantrag für September wurde abgelehnt, weil die Halle montiert wurde?", ZEIT + "IMG_4502.jpg", "serie"),
    # lang (5)
    ("Wie oft wird das dreckige Gewand abgeholt und gewaschen?", P + "Mitarbeiterhandbuch_2024.pdf", "lang"),
    ("Wie viele Miese darf ich mir höchstens erlauben?", BVO + "BV_Gleitzeit_2023.pdf", "lang"),
    ("Was kriege ich, wenn ich auswärts bei Bekannten schlafe und keine Quittung habe?", P + "Reise_und_Montagerichtlinie_2024.pdf", "lang"),
    ("Ab wann dürfen die Jungen mit auf die Baustelle fahren?", LEHR + "Ausbildungsplan_Metalltechnik_Stahlbau.pdf", "lang"),
    ("Ab wann gibt es mehr Geld für die Mittagsjause?", BVO + "scan_0467.pdf", "lang"),
    # fremdsprache (3)
    ("Empfehlungsschreiben für den polnischen Schweißer, der nach Irland gezogen ist", ZG + "Reference_Zielinski_Piotr.pdf", "fremdsprache"),
    ("Wer hat die Herstellerschulung am Plasmaschneidtisch mitgemacht?", SCH + "doc01127.pdf", "fremdsprache"),
    ("Welchen Stundenlohn bieten wir in der englischen Ausschreibung für Schweißer aus dem Ausland?", BEW + "Vacancy_Welder_EURES.docx", "fremdsprache"),
    # umschrieben (10)
    ("Muss ein Kollege den teuren Kurs zurückzahlen, wenn er vorzeitig geht?", DV + "Vereinbarung_Ausbildungskosten_Kurzmann.pdf", "umschrieben"),
    ("Wie lange fällt die Kollegin aus der Pulverei noch aus?", ZEIT + "IMG_4533.jpg", "umschrieben"),
    ("Darf der Chef nachschauen, wo die Firmenautos gerade herumfahren?", BVO + "BV_Fahrzeugortung_2024.pdf", "umschrieben"),
    ("Wo ist das Schreiben an den Kandidaten, den wir als Techniker nicht genommen haben?", BEW + "neu (2).docx", "umschrieben"),
    ("Wer von den Anwärtern für den Zeichnerposten wollte am meisten verdienen?", BEW + "Dokument7.docx", "umschrieben"),
    ("Welche Noten hat unser Bursch heuer heimgebracht?", LEHR + "IMG_4610.jpg", "umschrieben"),
    ("Wovon hängt ab, ob wir zu Weihnachten einen Bonus kriegen?", LOHN + "Erfolgspraemie_2024_Information.docx", "umschrieben"),
    ("Wann sperren wir über die Feiertage zu?", ZEIT + "Aushang_Betriebsurlaub_2024-25.pdf", "umschrieben"),
    ("Wie viel schießt der Staat zu, weil wir einen älteren Jobsuchenden genommen haben?", LOHN + "AMS_Mitteilung_Hasenhuettl.pdf", "umschrieben"),
    ("Was haben wir den Jugendlichen beim Infoabend über den Verdienst als Anfänger gezeigt?", LEHR + "Präsentation2.pptx", "umschrieben"),
]
