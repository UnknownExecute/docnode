"""Personal, Versicherungen und Behörden."""
from .basis import EMPF, FUSS_LH, KOPF_LH, LH, SCHLUSS_VERTRAG, absender, brief, dok
from .vertraege import paragrafen, unterschriften

P = "Personal/"
VS = "Versicherungen/"
POST = "Scans/Posteingang/"

# --- Arbeitsverträge --------------------------------------------------------
dok(P + "Arbeitsvertrag_Reisinger_Lukas.pdf", "pdf", paragrafen(
    "Arbeitsvertrag",
    ["zwischen", "Lindmoser Haustechnik GmbH, Gewerbepark 14, 4633 Oberweidach (im Folgenden: Arbeitgeberin)",
     "und", "Herrn Lukas Reisinger, geboren am 14.07.1996, wohnhaft Mühlbachstraße 22, 4633 Oberweidach (im Folgenden: Arbeitnehmer)"],
    [("Beginn und Probezeit", [
        "Das Arbeitsverhältnis beginnt am 01.04.2022 und wird auf unbestimmte Zeit abgeschlossen.",
        "Der erste Monat gilt als Probemonat, in dem das Arbeitsverhältnis von beiden Seiten jederzeit ohne Angabe von Gründen gelöst werden kann.",
     ]),
     ("Tätigkeit und Arbeitsort", [
        "Der Arbeitnehmer wird als Installations- und Gebäudetechniker (Monteur) aufgenommen. Zu seinen Aufgaben zählen Montage, Inbetriebnahme, Wartung und Reparatur von Heizungs-, Sanitär- und Lüftungsanlagen.",
        "Arbeitsort sind der Betrieb in Oberweidach und die wechselnden Baustellen der Arbeitgeberin in Oberösterreich und Salzburg.",
     ]),
     ("Einstufung und Entlohnung", [
        "Auf das Arbeitsverhältnis ist der Kollektivvertrag für Arbeiter im eisen- und metallverarbeitenden Gewerbe anzuwenden. Der Arbeitnehmer wird in die Lohngruppe 2 (Facharbeiter mit Lehrabschlussprüfung) eingestuft.",
        "Der monatliche Bruttolohn beträgt 3.120,00 EUR und wird vierzehnmal jährlich ausbezahlt. Die Auszahlung erfolgt bargeldlos jeweils zum Monatsletzten.",
        "Taggelder und Nächtigungsgelder gebühren nach den Bestimmungen des Kollektivvertrages.",
     ]),
     ("Arbeitszeit", [
        "Die wöchentliche Normalarbeitszeit beträgt 38,5 Stunden. Sie verteilt sich auf Montag bis Donnerstag von 7:00 bis 16:00 Uhr und Freitag von 7:00 bis 12:30 Uhr, jeweils einschließlich der gesetzlichen Pausen.",
        "Der Arbeitnehmer erklärt sich bereit, im Rahmen der gesetzlichen Bestimmungen Überstunden zu leisten und am Bereitschaftsdienst laut betrieblicher Regelung teilzunehmen.",
     ]),
     ("Urlaub", [
        "Der Urlaubsanspruch beträgt 25 Arbeitstage pro Arbeitsjahr. Der Urlaub ist rechtzeitig mit der Arbeitgeberin zu vereinbaren; der Betriebsurlaub ist dabei zu berücksichtigen.",
     ]),
     ("Werkzeug und Fahrzeug", [
        "Der Arbeitnehmer erhält das für seine Tätigkeit nötige Werkzeug sowie Arbeitskleidung gegen Unterschrift. Für abhandengekommenes Werkzeug haftet er nach den Bestimmungen des Dienstnehmerhaftpflichtgesetzes.",
        "Das zugewiesene Montagefahrzeug darf nur für betriebliche Fahrten und für die Fahrt zwischen Wohnort und Betrieb verwendet werden. Voraussetzung ist der Besitz einer Lenkberechtigung der Klasse B; deren Entzug ist sofort zu melden.",
     ]),
     ("Verschwiegenheit und Nebenbeschäftigung", [
        "Der Arbeitnehmer hat über alle Geschäfts- und Betriebsgeheimnisse, insbesondere Kalkulationen und Kundendaten, auch nach Beendigung des Arbeitsverhältnisses Stillschweigen zu bewahren.",
        "Die Ausübung einer einschlägigen Nebenbeschäftigung, insbesondere Installationsarbeiten auf eigene Rechnung, ist untersagt.",
     ]),
     ("Beendigung", [
        "Für die Kündigung gelten die gesetzlichen Fristen und Termine. Als Kündigungstermin werden der 15. und der Letzte eines jeden Kalendermonats vereinbart.",
     ]),
     ("Schlussbestimmungen", SCHLUSS_VERTRAG[:2])],
    unterschriften("Oberweidach, am 21.03.2022", "Lindmoser Haustechnik GmbH", "Lukas Reisinger")),
    pt=10.5, titel="Arbeitsvertrag")

dok(P + "doc00655.pdf", "pdf", paragrafen(
    "Dienstvertrag (Teilzeit)",
    ["zwischen", "Lindmoser Haustechnik GmbH, Gewerbepark 14, 4633 Oberweidach (im Folgenden: Dienstgeberin)",
     "und", "Frau Nadine Feichtlbauer, geboren am 02.11.1989, wohnhaft Am Anger 5, 4634 Thalberg an der Traun (im Folgenden: Dienstnehmerin)"],
    [("Beginn", [
        "Das Dienstverhältnis beginnt am 01.09.2023 und wird auf unbestimmte Zeit abgeschlossen. Der erste Monat gilt als Probemonat.",
     ]),
     ("Tätigkeit", [
        "Die Dienstnehmerin wird als Bürokauffrau aufgenommen. Ihr Aufgabenbereich umfasst Telefon und Empfang, Terminvergabe für den Kundendienst, Schreiben von Angeboten nach Vorgabe, Ablage sowie Vorbereitung der Belege für die Lohnverrechnung.",
     ]),
     ("Einstufung und Gehalt", [
        "Es gilt der Kollektivvertrag für Angestellte im Handwerk und Gewerbe. Die Dienstnehmerin wird in die Verwendungsgruppe II im fünften Berufsjahr eingestuft.",
        "Das monatliche Bruttogehalt beträgt 1.480,00 EUR, zahlbar vierzehnmal jährlich.",
     ]),
     ("Dienstzeit", [
        "Das Ausmaß der Beschäftigung beträgt 20 Stunden je Kalenderwoche, verteilt auf Montag bis Freitag von 8:00 bis 12:00 Uhr.",
        "Mehrstunden werden vorrangig durch Zeitausgleich im Verhältnis 1:1 innerhalb von drei Monaten abgegolten.",
        "Die Dienstnehmerin kann ihre Dienstleistung an einem Tag pro Kalenderwoche, in der Regel mittwochs, im Homeoffice an ihrer Wohnadresse erbringen. Die Dienstgeberin stellt dafür ein Notebook und ein Mobiltelefon zur Verfügung und leistet eine Pauschale von 3,00 EUR je Homeoffice-Tag.",
     ]),
     ("Urlaub", [
        "Der Urlaubsanspruch beträgt fünf Wochen pro Dienstjahr.",
     ]),
     ("Verschwiegenheit", [
        "Die Dienstnehmerin hat über alle Geschäfts- und Betriebsgeheimnisse sowie über die Gehälter und persönlichen Verhältnisse der Belegschaft Stillschweigen zu bewahren.",
     ]),
     ("Beendigung", [
        "Die Dienstgeberin kann das Dienstverhältnis unter Einhaltung der gesetzlichen Fristen zum 15. oder Letzten eines Monats kündigen, die Dienstnehmerin mit einmonatiger Frist zum Monatsletzten.",
     ]),
     ("Schlussbestimmungen", SCHLUSS_VERTRAG[:2])],
    unterschriften("Oberweidach, am 24.08.2023", "Lindmoser Haustechnik GmbH", "Nadine Feichtlbauer")),
    pt=10.5, titel="Dienstvertrag", nn=True)

# --- Lehrvertrag (Scan, 2 Seiten) -------------------------------------------
dok(P + "doc00871.pdf", "scan", """
# Lehrvertrag

!! Lehrberechtigter
Lindmoser Haustechnik GmbH, Gewerbepark 14, 4633 Oberweidach
Verantwortlich im Betrieb: Ing. Petra Schöllhuber, Meisterin

!! Lehrling
Jonas Pühringer, geboren am 23.05.2007 in Wels
wohnhaft Feldgasse 9, 4634 Thalberg an der Traun
Gesetzliche Vertreterin: Andrea Pühringer (Mutter), selbe Anschrift

!! Lehrberuf
Installations- und Gebäudetechnik, Hauptmodul Gas- und Sanitärtechnik mit Spezialmodul Ökoenergietechnik

!! Lehrzeit
Dauer: 4 Jahre
Beginn: 01.09.2023    Ende: 31.08.2027
Anrechnung von Vorzeiten: keine
Die ersten drei Monate gelten als Probezeit, in der beide Seiten das Lehrverhältnis jederzeit lösen können.

!! Lehrlingseinkommen laut Kollektivvertrag (brutto pro Monat)
| Lehrjahr | Betrag EUR |
| 1. Lehrjahr | 880,00 |
| 2. Lehrjahr | 1.085,00 |
| 3. Lehrjahr | 1.395,00 |
| 4. Lehrjahr | 1.830,00 |

!! Berufsschule
Landesberufsschule Traunfeld, lehrgangsmäßiger Unterricht, je Schuljahr ein Block von zehn Wochen. Die Kosten für das Internat trägt der Lehrberechtigte.
===
!! Pflichten des Lehrberechtigten
Der Lehrberechtigte vermittelt dem Lehrling die Fertigkeiten und Kenntnisse des Berufsbildes, stellt Werkzeug und Arbeitskleidung kostenlos bei und gibt für den Schulbesuch und die Prüfungen die nötige Zeit frei. Die Prüfungstaxe für den ersten Antritt zur Lehrabschlussprüfung wird ersetzt.

!! Pflichten des Lehrlings
Der Lehrling bemüht sich, die Fertigkeiten und Kenntnisse des Lehrberufes zu erlernen, befolgt die Sicherheitsvorschriften, geht mit Werkzeug und Material sorgsam um und legt die Schulzeugnisse unaufgefordert vor. Im Krankheitsfall verständigt er den Betrieb am selben Tag vor 7:00 Uhr.

!! Arbeitszeit
38,5 Stunden wöchentlich. Als Jugendlicher darf der Lehrling bis zum 18. Geburtstag keine Überstunden und keine Arbeiten auf Gerüsten über 4 m Höhe leisten.

!! Urlaub
25 Arbeitstage pro Lehrjahr, vorzugsweise in den Schulferien.

!! Sonstige Vereinbarungen
Bei gutem Erfolg in der Schule (Notenschnitt bis 2,0) erhält der Lehrling eine Prämie von 150,00 EUR je Schuljahr. Nach bestandener Lehrabschlussprüfung übernimmt der Betrieb die Kosten für den Führerschein B bis höchstens 1.500,00 EUR, sofern das Dienstverhältnis danach mindestens ein Jahr fortgesetzt wird.

Oberweidach, am 28.08.2023

______________________     ______________________     ______________________
Lehrberechtigter              Lehrling                         Gesetzl. Vertreterin

Bei der Lehrlingsstelle protokolliert unter Nr. 4-2023-11872.
""", schrift="serif", nn=True, stempel="PROTOKOLLIERT|Lehrlingsstelle|19. Sep. 2023", stempel_pos=(0.6, 0.86))

# --- Kündigungsschreiben eines Mitarbeiters (Scan) --------------------------
dok(P + "doc00902.pdf", "scan", """
Stefan Wimmer
Hofmark 31
4633 Oberweidach

Lindmoser Haustechnik GmbH
Herrn Gerhard Lindmoser
Gewerbepark 14
4633 Oberweidach

>> Oberweidach, 12.08.2024

!! Kündigung meines Dienstverhältnisses

Sehr geehrter Herr Lindmoser, lieber Gerhard,

hiermit kündige ich mein seit 03.05.2016 bestehendes Dienstverhältnis als Elektroinstallateur unter Einhaltung der Kündigungsfrist zum 30.09.2024.

Die Entscheidung ist mir nicht leicht gefallen. Ich habe ein Angebot bekommen, als Betriebselektriker in einem Industriebetrieb in Wels im Schichtdienst zu arbeiten, das ich aus familiären Gründen annehmen möchte.

Laut meiner Aufzeichnung habe ich noch 11 Urlaubstage und 23,5 Gutstunden offen. Ich ersuche darum, diese möglichst in der zweiten Septemberhälfte verbrauchen zu dürfen.

Werkzeugkoffer, Messgeräte, Tablet, Tankkarte und die Schlüssel zum Montagewagen TF-355 EW gebe ich an meinem letzten Arbeitstag bei Frau Schöllhuber ab.

Ich bitte um Ausstellung eines Dienstzeugnisses und bedanke mich für die gute Zusammenarbeit in den vergangenen acht Jahren.

Mit freundlichen Grüßen

Stefan Wimmer
""", schrift="mono", pt=10.5, nn=True, stempel="Übernommen am|12.08.2024|Achleitner", stempel_pos=(0.58, 0.70))

# --- Verwarnung, Stellenausschreibung (DOCX) --------------------------------
dok(P + "Verwarnung_Entwurf.docx", "docx", "\n".join(KOPF_LH + [
    "", "Herrn", "Thomas Haidinger", "im Hause", "", ">> Oberweidach, 20.06.2024", "",
    "!! Schriftliche Verwarnung wegen wiederholten Zuspätkommens", "",
    "Sehr geehrter Herr Haidinger,", "",
    "Sie sind am 03.06., am 11.06. und zuletzt am 19.06.2024 jeweils zwischen 25 und 50 Minuten nach dem vereinbarten Arbeitsbeginn um 7:00 Uhr im Betrieb erschienen, ohne sich vorher zu melden. Am 19.06. musste deshalb der Termin beim Kunden Stockinger verschoben werden, und Ihr Kollege hat eine Dreiviertelstunde untätig gewartet.",
    "",
    "Wir haben Sie bereits am 11.06.2024 mündlich darauf hingewiesen, dass wir dieses Verhalten nicht hinnehmen. Mit diesem Schreiben verwarnen wir Sie förmlich und fordern Sie auf, die Arbeitszeit künftig pünktlich einzuhalten und Verspätungen umgehend telefonisch im Büro bekanntzugeben.",
    "",
    "Sollte sich ein solcher Vorfall wiederholen, müssen Sie mit arbeitsrechtlichen Konsequenzen bis hin zur Auflösung des Dienstverhältnisses rechnen.",
    "", "Mit freundlichen Grüßen", "Gerhard Lindmoser", "Geschäftsführer", "",
    "Zur Kenntnis genommen: ____________________ (Datum, Unterschrift)",
    "", "ENTWURF, noch nicht ausgehändigt. Bitte mit Petra abstimmen."]), kopfzeile="Lindmoser Haustechnik GmbH · Personalakt · vertraulich", autor="G. Lindmoser")

dok(P + "Neu Microsoft Word-Dokument.docx", "docx", """
# Wir suchen Verstärkung: Servicetechniker/in für Heizung und Kälte

Vollzeit, ab sofort, Dienstort Oberweidach

Wir sind ein Familienbetrieb mit 16 Leuten und betreuen rund 900 Heizungen, Wärmepumpen und Klimaanlagen zwischen Wels und Vöcklabruck. Für unseren Kundendienst suchen wir eine verlässliche Person, die gern selbstständig arbeitet.

## Ihre Aufgaben
Wartung, Störungsbehebung und Inbetriebnahme von Gasthermen, Pelletskesseln und Wärmepumpen
Kleine Reparaturen und Umbauten bei Privat- und Gewerbekunden
Dokumentation der Einsätze am Tablet
Teilnahme an der Rufbereitschaft (etwa jede sechste Woche)

## Das bringen Sie mit
Abgeschlossene Lehre als Installations- und Gebäudetechniker/in, Kälteanlagentechniker/in oder Elektriker/in
Freude am Umgang mit Kundschaft und ein gepflegtes Auftreten
Führerschein B
Kältemittel-Zertifikat von Vorteil, wir bezahlen aber auch gern den Kurs

## Das bieten wir
Monatsbrutto ab 3.400,00 EUR auf Basis Vollzeit, je nach Erfahrung deutlich mehr
Vier-Tage-Woche möglich (Montag bis Donnerstag)
Eigenes Servicefahrzeug, das auch für den Heimweg verwendet werden darf
Bezahlte Herstellerschulungen und ordentliches Werkzeug
Jause am Freitag und ein Team, das zusammenhält

Bewerbungen bitte an Petra Schöllhuber, bewerbung@lindmoser-haustechnik.example, oder einfach anrufen: 07243 555 01-15.
""", nn=True, autor="Nadine")

# --- Stundenaufstellung und Urlaubsplan (XLSX) ------------------------------
_STD = [
    ("Haidinger Thomas", [("Birkenweg Haus B", 8.5), ("Birkenweg Haus B", 8.5), ("Birkenweg Haus B", 8.5), ("Fronleichnam", 0), ("Zeitausgleich", 0)]),
    ("Reisinger Lukas", [("Kundendienst", 8.5), ("Kundendienst", 9.5), ("Zahnarztpraxis Aigner", 8.5), ("Fronleichnam", 0), ("Kundendienst", 5.5)]),
    ("Hodžić Admir", [("Zahnarztpraxis Aigner", 8.5), ("Zahnarztpraxis Aigner", 10.0), ("Zahnarztpraxis Aigner", 8.5), ("Fronleichnam", 0), ("Lager", 5.5)]),
    ("Wimmer Stefan", [("Parkplatz Kreuzmayr", 8.5), ("Parkplatz Kreuzmayr", 8.5), ("Birkenweg Haus B", 8.5), ("Fronleichnam", 0), ("Urlaub", 0)]),
    ("Kaltenböck Simon", [("Birkenweg Haus B", 8.5), ("Birkenweg Haus B", 8.5), ("Birkenweg Haus B", 9.0), ("Fronleichnam", 0), ("Birkenweg Haus B", 5.5)]),
    ("Pühringer Jonas (Lehrling)", [("Birkenweg Haus B", 8.5), ("Birkenweg Haus B", 8.5), ("Berufsschule Anmeldung", 4.0), ("Fronleichnam", 0), ("Lager", 5.5)]),
    ("Grünbacher Erwin", [("Krank", 0), ("Krank", 0), ("Krank", 0), ("Fronleichnam", 0), ("Krank", 0)]),
]
_zeilen = [["Stundenaufstellung KW 22 (27.05. bis 31.05.2024)"], [],
           ["Mitarbeiter", "Mo 27.05. Einsatz", "Std", "Di 28.05. Einsatz", "Std", "Mi 29.05. Einsatz", "Std",
            "Do 30.05. Einsatz", "Std", "Fr 31.05. Einsatz", "Std", "Summe", "davon Überstunden"]]
for name, tage in _STD:
    z = [name]
    for einsatz, std in tage:
        z += [einsatz, std]
    summe = sum(s for _, s in tage)
    z += [summe, max(0.0, round(sum(max(0.0, s - (5.5 if i == 4 else 8.5)) for i, (_, s) in enumerate(tage)), 1))]
    _zeilen.append(z)
_zeilen += [[], ["Anmerkung: Donnerstag 30.05. Feiertag. Überstunden Hodžić am Dienstag wegen Kältemittelfüllung, von M. Ebner freigegeben."]]
dok(P + "Stunden_KW22.xlsx", "xlsx", blaetter=[("KW 22", _zeilen)], autor="S. Achleitner")

dok(P + "Urlaubsplan_2024.xlsx", "xlsx", blaetter=[
    ("Urlaub 2024", [
        ["Urlaubsplan 2024, Stand 02.09.2024"],
        [],
        ["Name", "Anspruch Tage", "Übertrag 2023", "Zeitraum 1", "Zeitraum 2", "Zeitraum 3", "verbraucht/geplant", "Rest"],
        ["Lindmoser Gerhard", 25, 0, "05.02.-09.02.", "12.08.-23.08.", "", 15, 10],
        ["Achleitner Sabine", 30, 3, "25.03.-29.03.", "15.07.-02.08.", "28.10.-31.10.", 24, 9],
        ["Schöllhuber Petra", 25, 0, "19.02.-23.02.", "05.08.-16.08.", "", 15, 10],
        ["Ebner Markus", 25, 2, "02.04.-05.04.", "26.08.-06.09.", "", 14, 13],
        ["Feichtlbauer Nadine", 25, 0, "08.07.-19.07.", "", "", 10, 15],
        ["Haidinger Thomas", 25, 5, "12.02.-16.02.", "22.07.-09.08.", "", 20, 10],
        ["Reisinger Lukas", 25, 0, "13.05.-17.05.", "02.09.-13.09.", "", 15, 10],
        ["Hodžić Admir", 25, 1, "01.07.-12.07.", "07.10.-11.10.", "", 15, 11],
        ["Wimmer Stefan", 25, 4, "31.05.", "16.09.-30.09.", "", 12, 17],
        ["Kaltenböck Simon", 25, 0, "29.07.-09.08.", "", "", 10, 15],
        ["Grünbacher Erwin", 30, 0, "10.06.-21.06.", "19.08.-30.08.", "", 20, 10],
        ["Pühringer Jonas", 25, 0, "15.07.-26.07.", "19.08.-23.08.", "", 15, 10],
        [],
        ["Betriebsurlaub: 23.12.2024 bis 06.01.2025 (dafür sind 5 Urlaubstage einzuplanen, Rufbereitschaft läuft weiter)"],
        ["Urlaubssperre: 16.09. bis 11.10.2024 für alle Monteure am Birkenweg (Ausnahme Wimmer wegen Austritt)"],
        ["Fenstertage 2024: 10.05. und 31.05. sind frei gegen Einarbeiten"],
    ])], autor="S. Achleitner")

# --- Versicherungen ---------------------------------------------------------
SALZACH = absender("Salzach Allgemeine Versicherung AG", "Landesdirektion Oberösterreich", "Promenade 31, 4020 Linz",
                   "Betreuer: Christoph Leeb · Tel. 0732 555 730-41",
                   fuss="Salzach Allgemeine Versicherung AG · FN 100200 s · Sitz Salzburg · Aufsichtsbehörde: Finanzmarktaufsicht")


def polizze(titel: str, nr: str, zeilen: list[str]) -> str:
    return "\n".join(SALZACH["kopf"] + [""] + EMPF + ["", f">> Polizzennummer: {nr}", "", f"# {titel}", ""] + zeilen)


dok(VS + "Polizze_Betriebshaftpflicht.pdf", "pdf", polizze("Versicherungspolizze Betriebshaftpflicht", "BH-7730-218845", [
    "Versicherungsnehmerin: Lindmoser Haustechnik GmbH, Gewerbepark 14, 4633 Oberweidach",
    "Versichertes Risiko: Gas-, Wasser-, Heizungs- und Lüftungsinstallation, Elektrotechnik, 16 Beschäftigte, Jahresumsatz 2,9 Mio. EUR",
    "Versicherungsbeginn: 01.01.2023, 0:00 Uhr    Ablauf: 01.01.2028    Hauptfälligkeit: 01.01.",
    "",
    "## Versicherungssummen",
    "| Deckung | Summe EUR | Selbstbehalt EUR |",
    "| Personen- und Sachschäden pauschal | 5.000.000,00 | 500,00 |",
    "| Reine Vermögensschäden | 250.000,00 | 1.000,00 |",
    "| Tätigkeitsschäden an bearbeiteten Sachen | 500.000,00 | 1.000,00 |",
    "| Schäden an gemieteten Räumen | 1.000.000,00 | 500,00 |",
    "| Verlust fremder Schlüssel | 50.000,00 | 250,00 |",
    "| Umweltstörung | 1.000.000,00 | 2.500,00 |",
    "",
    "## Prämie",
    "Jahresprämie einschließlich 11 % Versicherungssteuer: 3.412,80 EUR, zahlbar jährlich im Voraus mittels Lastschrift.",
    "Die Prämie wird jährlich anhand der gemeldeten Lohnsumme abgerechnet. Die Lohnsummenmeldung ist bis 31. März des Folgejahres zu erstatten.",
    "",
    "## Besondere Vereinbarungen",
    "Mitversichert sind Schäden aus Schweiß-, Löt- und Trennarbeiten, sofern die betriebliche Arbeitsanweisung für Heißarbeiten eingehalten und eine Brandwache gestellt wurde.",
    "Mitversichert sind Folgeschäden durch austretendes Leitungswasser nach mangelhafter Installation bis zur vollen Versicherungssumme.",
    "Nicht versichert sind Schäden durch Asbest, Erfüllungsansprüche sowie die Kosten der Nachbesserung der eigenen Leistung.",
    "",
    "## Kündigung",
    "Der Vertrag verlängert sich nach Ablauf jeweils um ein Jahr, wenn er nicht drei Monate vor Ablauf schriftlich gekündigt wird. Nach jedem Schadenfall können beide Seiten innerhalb eines Monats kündigen.",
    "", "Linz, am 14.12.2022", "Salzach Allgemeine Versicherung AG"]), fusszeile=SALZACH["fuss"])

dok(VS + "doc03401.pdf", "pdf", polizze("Versicherungspolizze Kfz-Flotte", "KF-2291-004417", [
    "Versicherungsnehmerin: Lindmoser Haustechnik GmbH, Gewerbepark 14, 4633 Oberweidach",
    "Vertragsbeginn: 01.01.2022    Hauptfälligkeit: 01.01.    Zahlungsweise: vierteljährlich",
    "",
    "## Versicherte Fahrzeuge",
    "| Kennzeichen | Fahrzeug | Haftpflicht | Kasko | Jahresprämie EUR |",
    "| TF-482 KT | Kastenwagen 3,5 t, 103 kW | ja | Vollkasko | 1.684,20 |",
    "| TF-731 LM | Kastenwagen 3,0 t, 96 kW | ja | Vollkasko | 1.512,60 |",
    "| TF-219 HS | Kastenwagen 2,8 t, 81 kW | ja | Teilkasko | 1.098,40 |",
    "| TF-355 EW | Hochdachkombi, 75 kW | ja | Teilkasko | 946,80 |",
    "| TF-608 PK | Pritsche mit Ladekran, 120 kW | ja | Vollkasko | 1.497,00 |",
    "| TF-100 GL | Kombi elektrisch, 150 kW | ja | Vollkasko | 1.225,40 |",
    "",
    ">> Gesamtprämie pro Jahr inkl. Versicherungssteuer und motorbezogener Abgabe: 7.964,40 EUR",
    "",
    "## Deckungsumfang",
    "Haftpflicht: Pauschalversicherungssumme 20.000.000,00 EUR je Schadenereignis.",
    "Vollkasko: Selbstbehalt 400,00 EUR je Schadenfall, bei Lenkern unter 23 Jahren 800,00 EUR. Bei Reparatur in einer Partnerwerkstätte der Gesellschaft entfällt der Selbstbehalt bei Glasbruch.",
    "Teilkasko: Brand, Diebstahl, Naturgewalten, Glasbruch, Tierkollision; Selbstbehalt 250,00 EUR.",
    "Mitversichert sind fest verbaute Regaleinrichtungen bis 6.000,00 EUR je Fahrzeug. Mitgeführtes Werkzeug und Material sind nicht Gegenstand dieser Polizze.",
    "",
    "## Obliegenheiten",
    "Schäden sind innerhalb einer Woche zu melden, Diebstahl und Wildschaden zusätzlich sofort der nächsten Polizeidienststelle. Der Wechsel eines Fahrzeuges ist vor der Zulassung bekanntzugeben.",
    "", "Linz, am 02.01.2024 (Neuausfertigung nach Fahrzeugwechsel)", "Salzach Allgemeine Versicherung AG"]),
    fusszeile=SALZACH["fuss"], nn=True)

dok(VS + "Polizze_Lager_Inhalt.pdf", "pdf", polizze("Versicherungspolizze Betriebsinhalt", "IN-5512-730096", [
    "Versicherungsnehmerin: Lindmoser Haustechnik GmbH",
    "Risikoort: Halle 3, Gewerbepark 9, 4633 Oberweidach (gemietete Lagerhalle in Massivbauweise)",
    "Versicherungsbeginn: 01.03.2021    Ablauf: 01.03.2026    Hauptfälligkeit: 01.03.",
    "",
    "## Versicherte Sachen und Summen",
    "| Position | Versicherungssumme EUR |",
    "| Waren und Vorräte (Installationsmaterial) | 180.000,00 |",
    "| Betriebseinrichtung, Maschinen, Werkzeug, Stapler | 95.000,00 |",
    "| Bargeld in versperrtem Behältnis | 2.000,00 |",
    "",
    "## Versicherte Gefahren",
    "Feuer, Blitzschlag, Explosion; Sturm und Hagel; Leitungswasser; Einbruchdiebstahl und Vandalismus nach Einbruch.",
    "Einbruchdiebstahl gilt nur als versichert, wenn zum Zeitpunkt der Tat sämtliche Türen und das Sektionaltor versperrt waren und die Alarmanlage eingeschaltet war.",
    "",
    "## Prämie",
    "Jahresprämie einschließlich Steuern: 1.286,50 EUR. Die Versicherungssummen und die Prämie werden jährlich an den Baukostenindex angepasst.",
    "",
    "## Sicherheitsvorschriften",
    "Brennbare Flüssigkeiten sind in einem zugelassenen Sicherheitsschrank zu lagern. Rauchen und offenes Licht sind in der Halle verboten. Die Handfeuerlöscher sind alle zwei Jahre überprüfen zu lassen.",
    "Werkzeug und Material auf Baustellen und in Baucontainern sind nicht Gegenstand dieser Polizze.",
    "", "Linz, am 19.02.2021", "Salzach Allgemeine Versicherung AG"]), fusszeile=SALZACH["fuss"])

dok(VS + "scan_0044.pdf", "scan", brief(
    SALZACH, EMPF, "Linz, 08.11.2024", "Prämienvorschreibung 2025 zu Polizze KF-2291-004417",
    ["Sehr geehrte Damen und Herren,",
     "zur Hauptfälligkeit am 01.01.2025 passen wir die Prämie Ihrer Kfz-Flottenversicherung an. Grundlage sind die vertraglich vereinbarte Indexklausel sowie der Schadenverlauf der vergangenen drei Jahre (vier Kaskoschäden, Schadenquote 71 %).",
     "Bisherige Jahresprämie: 7.964,40 EUR",
     "Anpassung: + 6,8 %",
     "Neue Jahresprämie ab 01.01.2025: 8.505,98 EUR",
     "Vierteljährliche Rate: 2.126,50 EUR, erstmals fällig am 01.01.2025",
     "Aufgrund der Erhöhung steht Ihnen ein außerordentliches Kündigungsrecht zu. Sie können den Vertrag innerhalb eines Monats nach Erhalt dieses Schreibens zum Zeitpunkt des Wirksamwerdens der Anpassung kündigen.",
     "Tipp Ihres Betreuers: Mit einem Selbstbehalt von 800,00 EUR in der Vollkasko ließe sich die Anpassung nahezu ausgleichen. Herr Leeb rechnet Ihnen das gern durch."],
    "Mit freundlichen Grüßen\nSalzach Allgemeine Versicherung AG\nVertragsservice Firmenkunden"),
    fusszeile=SALZACH["fuss"], stempel="EINGELANGT|12. Nov. 2024|Lindmoser Haustechnik", nn=True)

dok(POST + "scan_20240207_0009.pdf", "scan", brief(
    SALZACH, EMPF, "Linz, 05.02.2024", "Schadennummer S-24-018823, Polizze BH-7730-218845",
    ["Sehr geehrte Damen und Herren,",
     "wir beziehen uns auf Ihre Schadenmeldung vom 22.01.2024 zum Leitungswasserschaden vom 19.01.2024 in der Zahnarztpraxis Dr. Aigner, Stadtplatz 4, Oberweidach.",
     "Nach dem Bericht unseres Sachverständigen Ing. Baumgartinger vom 30.01.2024 wurde der Schaden durch eine nicht verpresste Verbindung in der Kaltwasserzuleitung zum Sterilisationsraum verursacht. Die Haftung Ihres Unternehmens ist damit dem Grunde nach gegeben.",
     "Wir haben den Schaden wie folgt abgerechnet:",
     "Trocknung und Malerarbeiten laut Rechnung: 2.940,00 EUR",
     "Erneuerung Bodenbelag Sterilisationsraum: 1.480,00 EUR",
     "Ausfall eines Behandlungstages: 450,00 EUR",
     "Entschädigung gesamt: 4.870,00 EUR",
     "abzüglich Selbstbehalt laut Polizze: 500,00 EUR",
     "Wir haben 4.370,00 EUR direkt an den Geschädigten überwiesen. Den Selbstbehalt von 500,00 EUR wird Ihnen Herr Dr. Aigner in Rechnung stellen. Die Kosten für das Nachpressen der Verbindung sind als Nachbesserung nicht versichert.",
     "Der Schadenakt ist damit geschlossen."],
    "Mit freundlichen Grüßen\nSalzach Allgemeine Versicherung AG\nSchadenabteilung Haftpflicht, Mag. Ines Wallner"),
    fusszeile=SALZACH["fuss"], stempel="EINGELANGT|7. Feb. 2024|Lindmoser Haustechnik", nn=True)

dok("Korrespondenz/Brief1.docx", "docx", brief(
    LH, ["Salzach Allgemeine Versicherung AG", "Schadenabteilung", "Promenade 31", "4020 Linz"], "Oberweidach, 16.08.2024",
    "Schadenmeldung: Einbruch in Baustellencontainer, Polizze BG-4408-551207 (Bauwesen/Baugeräte)",
    ["Sehr geehrte Damen und Herren,",
     "in der Nacht von 14. auf 15.08.2024 wurde unser Baustellencontainer auf der Baustelle Wohnanlage Birkenweg in Oberweidach aufgebrochen. Das Vorhängeschloss wurde aufgeschnitten, der Container durchwühlt.",
     "Gestohlen wurden laut beiliegender Liste:",
     "| Gegenstand | Inventarnr. | Neuwert EUR |",
     "| Akku-Pressmaschine mit Pressbacken 15-35 mm | W-0012 | 2.890,00 |",
     "| Akku-Pressmaschine mit Pressbacken 15-35 mm | W-0013 | 2.890,00 |",
     "| Kernbohrgerät mit Bohrständer | W-0020 | 1.760,00 |",
     "| Kupferrohr 22 mm, ca. 180 m | | 1.375,00 |",
     "| Akku-Bohrhammer mit zwei Akkus | W-0027 | 725,00 |",
     "Der Gesamtschaden beträgt somit 9.640,00 EUR. Der Schaden am Container (Türe verbogen) wird vom Vermieter des Containers gesondert bekanntgegeben.",
     "Die Anzeige wurde am 15.08.2024 bei der Polizeiinspektion Oberweidach erstattet (Aktenzahl PI-OW-2024-3381). Eine Kopie der Anzeigebestätigung, Fotos und die Anschaffungsrechnungen liegen bei.",
     "Wir ersuchen um rasche Bearbeitung, da wir die Geräte für den Baufortschritt dringend ersetzen müssen."],
    "Mit freundlichen Grüßen\nSabine Achleitner\nBüroleitung"), fusszeile=FUSS_LH, nn=True, autor="S. Achleitner")

# --- Behörden ---------------------------------------------------------------
BH = absender("Bezirkshauptmannschaft Traunfeld", "Anlagenabteilung", "Schlossplatz 1, 4630 Traunfeld",
              "Bearbeiterin: Mag. Ulrike Samhaber · Tel. 07240 555 0-312")
dok("Behörden/Bescheid_Betriebsanlage.pdf", "pdf", "\n".join(BH["kopf"] + [""] + EMPF + [
    "", ">> Geschäftszahl: BHTF-2021-118204/7-Gew", ">> Traunfeld, 12.02.2021", "",
    "!! Lindmoser Haustechnik GmbH; Änderung der Betriebsanlage durch Lager und Werkstätte im Standort Gewerbepark 9, Halle 3; gewerbebehördliche Genehmigung",
    "", "# Bescheid", "",
    "## Spruch",
    "Die Bezirkshauptmannschaft Traunfeld erteilt der Lindmoser Haustechnik GmbH gemäß §§ 74, 77 und 81 Gewerbeordnung 1994 die gewerbebehördliche Genehmigung für die Änderung der bestehenden Betriebsanlage durch Errichtung und Betrieb eines Lagers mit Werkstätte in der Halle 3 auf dem Grundstück Nr. 1184/3, KG Oberweidach, nach Maßgabe der vorgelegten Projektunterlagen und unter Vorschreibung folgender Auflagen:",
    "",
    "1. Die Betriebszeiten werden mit Montag bis Freitag von 6:00 bis 19:00 Uhr und Samstag von 7:00 bis 13:00 Uhr festgelegt. An Sonn- und Feiertagen sind nur Ladetätigkeiten für Notdiensteinsätze zulässig.",
    "2. Flüssiggas darf in einer Menge von maximal sechs Flaschen zu je 11 kg ausschließlich im Freien in einem versperrbaren, durchlüfteten Gitterschrank an der Nordseite der Halle gelagert werden. Der Abstand zu Kanaleinläufen und Kelleröffnungen muss mindestens 5 m betragen.",
    "3. In der Halle sind mindestens drei tragbare Feuerlöscher mit je 6 kg Füllgewicht gut sichtbar anzubringen und alle zwei Jahre nachweislich überprüfen zu lassen.",
    "4. Schweiß- und Lötarbeiten dürfen nur am gekennzeichneten Werkstattplatz mit nicht brennbarem Boden durchgeführt werden.",
    "5. Das Sektionaltor ist bei lärmintensiven Arbeiten (Trennschleifen, Kernbohren) geschlossen zu halten.",
    "6. Die elektrische Anlage ist vor Inbetriebnahme und danach in Abständen von längstens fünf Jahren von einem befugten Fachmann überprüfen zu lassen. Die Befunde sind zur Einsicht bereitzuhalten.",
    "",
    "## Kosten",
    "Für diesen Bescheid sind eine Verwaltungsabgabe von 218,00 EUR und Kommissionsgebühren von 96,60 EUR binnen zwei Wochen zu entrichten.",
    "",
    "## Begründung",
    "Das Ermittlungsverfahren, insbesondere die mündliche Verhandlung am 26.01.2021 samt Ortsaugenschein, hat ergeben, dass bei Einhaltung der Auflagen eine Gefährdung von Personen ausgeschlossen ist und Belästigungen der Nachbarn auf ein zumutbares Maß beschränkt bleiben. Einwendungen wurden nicht erhoben.",
    "",
    "## Rechtsmittelbelehrung",
    "Gegen diesen Bescheid kann binnen vier Wochen nach Zustellung schriftlich Beschwerde an das Landesverwaltungsgericht erhoben werden. Die Beschwerde ist bei der Bezirkshauptmannschaft Traunfeld einzubringen.",
    "", "Für den Bezirkshauptmann:", "Mag. Ulrike Samhaber"]), schrift="serif", pt=10.5)

GEMEINDE = absender("Marktgemeinde Oberweidach", "Der Bürgermeister", "Marktplatz 1, 4633 Oberweidach",
                    "Tel. 07243 555 10 · gemeinde@oberweidach.example")
dok("Behörden/Bescheid_Kanalanschluss.pdf", "pdf", "\n".join(GEMEINDE["kopf"] + [""] + ["Hallenpark Oberweidach Immobilien GmbH", "Gewerbepark 1", "4633 Oberweidach", "", "in Kopie an die Mieterin Lindmoser Haustechnik GmbH"] + [
    "", ">> Zahl: 851-2/2021-Li", ">> Oberweidach, 03.06.2021", "",
    "# Bescheid über die Vorschreibung der Kanalanschlussgebühr", "",
    "## Spruch",
    "Gemäß der Kanalgebührenordnung der Marktgemeinde Oberweidach vom 11.12.2019 wird für den Anschluss des Objektes Gewerbepark 9, Halle 3, Grundstück Nr. 1184/3, KG Oberweidach, an die öffentliche Kanalisation folgende ergänzende Anschlussgebühr vorgeschrieben:",
    "",
    "| Berechnung | Wert |",
    "| Bemessungsgrundlage (bebaute Fläche Zubau Büro und Sozialraum sowie Waschplatz) | 455 m² |",
    "| Gebührensatz je m² | 9,20 EUR |",
    "| Anschlussgebühr netto | 4.186,00 EUR |",
    "| 10 % Umsatzsteuer | 418,60 EUR |",
    "| Gesamtbetrag | 4.604,60 EUR |",
    "",
    "Der Gesamtbetrag ist binnen eines Monats nach Zustellung dieses Bescheides auf das Konto der Marktgemeinde einzuzahlen.",
    "",
    "## Begründung",
    "Durch die Errichtung des Waschplatzes mit Ölabscheider und der zusätzlichen Sanitärräume hat sich die Bemessungsgrundlage gegenüber dem ursprünglichen Anschluss aus dem Jahr 2009 erhöht. Die Gebühr war daher im Ausmaß der Erweiterung neu festzusetzen.",
    "",
    "## Rechtsmittelbelehrung",
    "Gegen diesen Bescheid kann binnen zwei Wochen nach Zustellung beim Marktgemeindeamt schriftlich Berufung an den Gemeinderat erhoben werden. Die Berufung hat keine aufschiebende Wirkung.",
    "", "Der Bürgermeister:", "Leopold Hinterberger"]), pt=10.5)

dok("Scans/Handy/IMG_4471.jpg", "foto", "\n".join(BH["kopf"][:1] + [">> Strafamt", ">> Schlossplatz 1, 4630 Traunfeld"] + [""] + EMPF + [
    "", ">> GZ: BHTF-S-2024-40772", ">> Traunfeld, 21.05.2024", "",
    "# Anonymverfügung", "",
    "Der Lenker des Fahrzeuges mit dem Kennzeichen TF-731 LM hat am 06.05.2024 um 14:32 Uhr in Thalberg an der Traun, B 1 bei Strkm 201,4, Fahrtrichtung Wels, die im Ortsgebiet zulässige Höchstgeschwindigkeit von 50 km/h um 17 km/h überschritten. Die Messtoleranz wurde bereits abgezogen.",
    "",
    "Übertretung: § 20 Abs. 2 StVO",
    "",
    "!! Geldstrafe: 70,00 EUR",
    "",
    "Der Betrag ist binnen vier Wochen ab Ausstellung mit dem beiliegenden Zahlschein einzuzahlen. Bei fristgerechter Zahlung wird kein Verfahren eingeleitet und der Lenker nicht ausgeforscht. Andernfalls wird die Anonymverfügung gegenstandslos und ein Strafverfahren eingeleitet.",
    "",
    "Zahlungsreferenz: 240 407 720 006"]), nn=True, pt=12.5)
