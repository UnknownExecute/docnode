"""Kundenordner und Projekte: Angebote, Protokolle, Berichte, Reklamationen."""
from .basis import FUSS_LH, KOPF_LH, LH, absender, brief, dok, rechnung
from .buchhaltung import HOLZINGER, KREUZMAYR, WIESINGER

K = "Kunden/"
PB = "Projekte/Wohnanlage_Birkenweg/"
PK = "Projekte/Kindergarten_Oberweidach/"

ANGEBOT_BEDINGUNGEN = [
    "## Bedingungen",
    "Alle Preise verstehen sich in Euro. An dieses Angebot halten wir uns 30 Tage gebunden.",
    "Nicht enthalten sind Maurer-, Maler- und Fliesenlegerarbeiten, sofern sie nicht ausdrücklich angeführt sind.",
    "Es gelten unsere Allgemeinen Geschäftsbedingungen in der Fassung 01/2024. Die Gewährleistung beträgt drei Jahre ab Übergabe.",
]

# --- Familie Wiesinger ------------------------------------------------------
dok(K + "Wiesinger/Angebot_A-2024-031_Badsanierung.pdf", "pdf", rechnung(
    LH, "A-2024-031", "29.01.2024", [
        ("Demontage und fachgerechte Entsorgung des bestehenden Bades (Wanne, WC, Waschbecken, Fliesen bis 1,20 m)", 1, "pausch.", 1280.00),
        ("Rohinstallation Wasser und Abwasser in Vorwandtechnik, inkl. Stemm- und Verputzarbeiten", 1, "pausch.", 2450.00),
        ("Sanitärobjekte laut Bemusterung vom 24.01.: zwei Wand-WC, Waschtisch 80 cm mit Unterschrank, bodenebene Dusche 120 x 90 cm mit Glasabtrennung, Armaturen", 1, "pausch.", 4380.00),
        ("Elektroinstallation: vier Steckdosen, Spiegelanschluss, Lüfter mit Nachlauf, elektrische Fußbodentemperierung 4 m²", 1, "pausch.", 1960.00),
    ], empf=WIESINGER, betreff="Angebot A-2024-031: Badsanierung Obstgartenweg 7", nummer_wort="Angebotsnummer",
    vortext="Sehr geehrte Frau Wiesinger, sehr geehrter Herr Wiesinger, vielen Dank für Ihre Anfrage und das angenehme Gespräch bei der Besichtigung. Gerne bieten wir Ihnen die Sanierung Ihres Bades im Obergeschoß wie folgt an:",
    zeilen_kopf=["Bearbeiter: Markus Ebner, Durchwahl 13"],
    schluss=["## Ausführung und Zahlung",
             "Geplanter Ausführungszeitraum: Kalenderwoche 12 bis 14, Dauer etwa drei Wochen. Während der Arbeiten steht Ihnen das WC im Erdgeschoß zur Verfügung.",
             "Zahlungsplan: 3.000,00 EUR Anzahlung bei Auftragserteilung, Rest nach Fertigstellung binnen 14 Tagen.",
             "Die Fliesenlegerarbeiten führt die Firma Fliesen Hattinger im eigenen Namen aus; das Angebot dazu liegt bei.",
             "", *ANGEBOT_BEDINGUNGEN, "",
             "Mit freundlichen Grüßen", "Markus Ebner, Projektleitung"]), fusszeile=FUSS_LH)

# --- Gasthof Kreuzmayr ------------------------------------------------------
dok(K + "Gasthof_Kreuzmayr/A-2024-058.pdf", "pdf", rechnung(
    LH, "A-2024-058", "11.03.2024", [
        ("Zu- und Abluftgerät mit Wärmerückgewinnung, Luftmenge 3.200 m³/h, Aufstellung am Dachboden", 1, "Stk", 9850.00),
        ("Küchenhaube aus Edelstahl, Länge 3,20 m, mit Fettfiltern und Beleuchtung", 1, "Stk", 3420.00),
        ("Luftkanäle verzinkt, im Küchenbereich Edelstahl, inkl. Brandschutzklappen und Schalldämpfer", 1, "pausch.", 5180.00),
        ("Montage, Kernbohrungen und elektrischer Anschluss", 1, "pausch.", 4650.00),
        ("Inbetriebnahme, Einregulierung der Luftmengen und Messprotokoll", 1, "pausch.", 1200.00),
    ], empf=KREUZMAYR, betreff="Angebot A-2024-058: Küchenlüftung", nummer_wort="Angebotsnummer",
    vortext="Sehr geehrter Herr Kreuzmayr, wie bei der Begehung am 04.03.2024 besprochen, bieten wir Ihnen die Erneuerung der Lüftung in Ihrer Gasthausküche an. Die bestehende Anlage aus dem Jahr 1998 erreicht die von der Lebensmittelaufsicht geforderten Luftwechsel nicht mehr.",
    zeilen_kopf=["Bearbeiter: Markus Ebner, Durchwahl 13"],
    schluss=["## Ausführung und Zahlung",
             "Die Montage erfolgt während Ihres Betriebsurlaubes von 03.06. bis 14.06.2024, sodass der Küchenbetrieb nicht beeinträchtigt wird.",
             "Zahlungsplan: 60 % nach Lieferung der Geräte, 40 % nach Inbetriebnahme, jeweils 14 Tage netto.",
             "Optional bieten wir einen Wartungsvertrag mit halbjährlichem Filterwechsel um 380,00 EUR netto pro Jahr an.",
             "", *ANGEBOT_BEDINGUNGEN, "",
             "Mit freundlichen Grüßen", "Markus Ebner, Projektleitung"]), fusszeile=FUSS_LH)

dok(K + "Gasthof_Kreuzmayr/Dokument1.docx", "docx", """
# Aktennotiz

| Datum | 06.08.2024, 9:40 Uhr |
| Gespräch | Telefonat S. Achleitner mit Herrn Franz Kreuzmayr |
| Betrifft | Rechnung AR-2024-0147, 2. Mahnung vom 23.07.2024 |

Herr Kreuzmayr hat nach Erhalt der 2. Mahnung zurückgerufen. Er erklärt, dass wegen des verregneten Juni und eines Ausfalls der Kühlzelle das Geld knapp sei, und ersucht um Ratenzahlung. Die Anlage selbst sei in Ordnung, daran liege es nicht.

Nach Rücksprache mit Gerhard wurde Folgendes vereinbart:

1. Der offene Betrag von 17.496,00 EUR wird in drei gleichen Raten zu je 5.832,00 EUR bezahlt, fällig am 15.08., 15.09. und 15.10.2024.
2. Auf die Mahnspesen und die bisher angefallenen Verzugszinsen wird verzichtet, sofern alle Raten pünktlich einlangen.
3. Gerät Herr Kreuzmayr mit einer Rate länger als sieben Tage in Rückstand, wird der gesamte Rest sofort fällig (Terminverlust) und die Sache geht an den Anwalt.
4. Die Inbetriebnahme und die Übergabe des Messprotokolls erfolgen nach Eingang der ersten Rate. Die Schlussrechnung über die restlichen 40 % wird erst danach gestellt.

Herr Kreuzmayr bestätigt die Vereinbarung per E-Mail. Bestätigung am 06.08. um 11:15 Uhr eingelangt und im Kundenakt abgelegt.

Wiedervorlage: 16.08.2024, Zahlungseingang erste Rate prüfen.

gez. Achleitner
""", nn=True, autor="S. Achleitner")

# --- Heimstatt Traun --------------------------------------------------------
HEIMSTATT = ["Wohnbaugenossenschaft Heimstatt Traun", "reg. Gen. m. b. H.", "z. Hd. Herrn Ing. Josef Dallinger", "Siedlerstraße 12", "4633 Oberweidach"]
dok(K + "Heimstatt_Traun/Brief_Preisanpassung.pdf", "pdf", brief(
    LH, HEIMSTATT, "Oberweidach, 04.11.2024", "Wartungsvertrag Heizzentralen: Anpassung der Pauschale ab 01.01.2025",
    ["Sehr geehrter Herr Ing. Dallinger,",
     "laut § 4 Abs. 3 unseres Wartungsvertrages vom 12.12.2022 ist die jährliche Pauschale wertgesichert. Der Verbraucherpreisindex 2020 ist seit der letzten Anpassung um 6,7 % gestiegen.",
     "Die Wartungspauschale für Ihre drei Heizzentralen erhöht sich daher mit Wirkung vom 01.01.2025 von bisher 6.480,00 EUR auf 6.912,00 EUR netto pro Jahr. Der Regiesatz für Störungseinsätze beträgt ab diesem Zeitpunkt 83,00 EUR netto je Stunde.",
     "Gleichzeitig dürfen wir Sie daran erinnern, dass die erste Vertragsperiode am 31.12.2025 endet. Wir würden uns freuen, die Zusammenarbeit fortzusetzen, und schlagen vor, bei dieser Gelegenheit die neue Heizzentrale am Birkenweg in den Vertrag aufzunehmen. Ein Angebot dafür übermitteln wir Ihnen nach der Übergabe der Anlage.",
     "Für Fragen stehe ich Ihnen gerne zur Verfügung."],
    "Mit freundlichen Grüßen\nIng. Petra Schöllhuber\nTechnische Leitung"), fusszeile=FUSS_LH)

dok(K + "Heimstatt_Traun/Wartungsbericht_Ahornstrasse_2024.docx", "docx", """
# Wartungsbericht Heizzentrale Ahornstraße 2-8

| Auftraggeberin | Wohnbaugenossenschaft Heimstatt Traun |
| Anlage | Zwei Gas-Brennwertkessel je 150 kW in Kaskade, Baujahr 2016 |
| Art der Wartung | Hauptwartung laut Wartungsvertrag |
| Datum | 10.09.2024, 7:30 bis 15:15 Uhr |
| Techniker | Thomas Haidinger, Simon Kaltenböck |

## Durchgeführte Arbeiten
Brennkammern und Wärmetauscher beider Kessel gereinigt, Zündelektroden und Dichtungen getauscht.
Kondensatabläufe und Neutralisationsbox gereinigt, Granulat nachgefüllt (5 kg).
Sicherheitsventile, Wassermangelsicherung und Not-Aus geprüft.
Regelung: Heizkurve unverändert (Steilheit 1,3), Uhrzeit korrigiert, Störspeicher ausgelesen und gelöscht.

## Messwerte der Abgasmessung
| Messgröße | Kessel 1 | Kessel 2 |
| Abgastemperatur | 58 °C | 61 °C |
| CO2 | 9,1 % | 9,0 % |
| CO | 22 ppm | 31 ppm |
| Abgasverlust | 2,4 % | 2,7 % |

## Festgestellte Mängel und Empfehlungen
1. Membran-Ausdehnungsgefäß 400 l: Vordruck nur 0,9 bar statt 1,5 bar. Wurde aufgefüllt. In einem halben Jahr bei der Zwischenkontrolle nochmals messen; sinkt er wieder ab, ist die Membran defekt.
2. Umwälzpumpe Heizkreis 2 (Stiege 6 und 8): deutliches Lagergeräusch, Stromaufnahme erhöht. Die Pumpe ist ungeregelt und 8 Jahre alt. Wir empfehlen den Tausch gegen eine Hocheffizienzpumpe noch vor der Heizperiode. Richtpreis 1.180,00 EUR netto inklusive Einbau.
3. Im Heizraum lagern Winterreifen und Kartons eines Bewohners. Brandlast, bitte entfernen lassen.

## Verbrauchtes Material
2 Zündelektroden-Sets, 2 Dichtungssätze Brennertür, 5 kg Neutralisationsgranulat.

Die Anlage wurde in einwandfreiem Betriebszustand übergeben. Nächste Zwischenkontrolle: Februar 2025.

Thomas Haidinger
""", kopfzeile="Lindmoser Haustechnik GmbH · Kundendienst", autor="T. Haidinger")

# --- Bäckerei Holzinger -----------------------------------------------------
dok(K + "Baeckerei_Holzinger/Dokument3.docx", "docx", "\n".join(KOPF_LH + [""] + HOLZINGER + [
    "", ">> Oberweidach, 22.04.2024", "",
    "# Angebot A-2024-077: Wärmerückgewinnung aus der Backofenabluft", "",
    "Sehr geehrter Herr Holzinger,", "",
    "bei unserem Termin in Ihrer Backstube haben wir die Abluft Ihres Etagenofens gemessen: Sie verlässt den Schwadenabzug mit rund 180 °C und geht derzeit ungenutzt über Dach. Mit einem Abgaswärmetauscher lässt sich damit das Warmwasser für Backstube, Spülküche und Personalduschen vorwärmen.", "",
    "| Pos. | Leistung | Betrag netto EUR |",
    "| 1 | Edelstahl-Abgaswärmetauscher 12 kW mit Bypassklappe, Einbau in den bestehenden Schwadenabzug | 2.640,00 |",
    "| 2 | Pufferspeicher 500 l mit Frischwassermodul | 1.380,00 |",
    "| 3 | Verrohrung, Pumpengruppe, Dämmung, Sicherheitsarmaturen | 620,00 |",
    "| 4 | Montage und Inbetriebnahme, Einbindung in den bestehenden Gaskessel | 550,00 |",
    "| | Summe netto | 5.190,00 |",
    "| | zuzüglich 20 % USt | 1.038,00 |",
    "| | Gesamtbetrag | 6.228,00 |",
    "",
    "## Wirtschaftlichkeit",
    "Bei sechs Backtagen pro Kalenderwoche erwarten wir eine Einsparung von etwa 14.500 kWh Erdgas, das entspricht bei Ihrem derzeitigen Tarif rund 1.450,00 EUR pro Jahr. Die Anlage hat sich damit nach ungefähr 3,6 Jahren amortisiert. Eine Förderung aus dem Programm für betriebliche Energieeffizienz von bis zu 30 % der Nettokosten ist möglich; den Antrag bereiten wir gern für Sie vor.",
    "",
    "## Ablauf",
    "Der Einbau dauert einen Tag und erfolgt an einem Montag, Ihrem Ruhetag. Lieferzeit des Wärmetauschers etwa acht Wochen ab Bestellung.",
    "",
    "Dieses Angebot gilt bis 31.05.2024. Zahlung 14 Tage nach Rechnungslegung ohne Abzug.",
    "", "Mit freundlichen Grüßen", "Ing. Petra Schöllhuber"]), nn=True, autor="P. Schöllhuber")

dok(K + "Baeckerei_Holzinger/scan_auftrag.pdf", "scan", "\n".join(KOPF_LH + [""] + HOLZINGER + [
    "", ">> Auftragsbestätigung Nr.: AB-2024-077", ">> Oberweidach, 13.05.2024", "",
    "# Auftragsbestätigung", "",
    "Sehr geehrter Herr Holzinger,", "",
    "wir danken für Ihren Auftrag vom 10.05.2024 und bestätigen diesen wie folgt:", "",
    "Gegenstand: Wärmerückgewinnung aus der Abluft des Etagenbackofens laut unserem Angebot A-2024-077 vom 22.04.2024",
    "Auftragssumme: 5.190,00 EUR netto, das sind 6.228,00 EUR inkl. 20 % USt",
    "Liefertermin Wärmetauscher: Kalenderwoche 28",
    "Montagetermin: Montag, 15.07.2024, Beginn 6:00 Uhr",
    "Zahlung: 14 Tage nach Rechnungslegung ohne Abzug",
    "",
    "Bitte sorgen Sie dafür, dass der Backofen am Sonntag davor spätestens um 12:00 Uhr abgeschaltet wird, damit der Schwadenabzug bis zum Arbeitsbeginn ausgekühlt ist. Der Förderantrag wurde am 08.05.2024 eingereicht; mit der Montage darf laut Förderstelle bereits begonnen werden.",
    "",
    "Wir ersuchen Sie, eine Ausfertigung unterschrieben an uns zurückzusenden.",
    "", "Mit freundlichen Grüßen", "Ing. Petra Schöllhuber", "", "",
    "Auftrag erteilt: Oberweidach, 14.05.2024          gez. P. Holzinger"]),
    fusszeile=FUSS_LH, stempel="Bäckerei Holzinger GmbH|Marktplatz 11|4633 Oberweidach", stempel_pos=(0.52, 0.80), nn=True)

# --- Zahnarztpraxis Dr. Aigner ----------------------------------------------
AIGNER = ["Zahnarztpraxis", "Dr. med. dent. Bernhard Aigner", "Stadtplatz 4", "4633 Oberweidach"]
dok(K + "Zahnarztpraxis_Aigner/Angebot_Klima.docx", "docx", "\n".join(KOPF_LH + [""] + AIGNER + [
    "", ">> Oberweidach, 08.04.2024", "",
    "# Angebot A-2024-066: Klimaanlage für Ihre Ordination", "",
    "Sehr geehrter Herr Dr. Aigner,", "",
    "für die Kühlung Ihrer drei Behandlungsräume und des Wartebereichs bieten wir eine Multisplit-Klimaanlage mit einem Außengerät im Innenhof an:", "",
    "| Pos. | Leistung | Menge | Betrag netto EUR |",
    "| 1 | Multisplit-Außengerät 10 kW Kühlleistung, Kältemittel R32, Schallpegel 48 dB(A) | 1 | 3.480,00 |",
    "| 2 | Deckenkassetten-Innengerät 2,5 kW für Behandlungsräume | 3 | 2.970,00 |",
    "| 3 | Wandgerät 3,5 kW für den Wartebereich | 1 | 760,00 |",
    "| 4 | Kältemittelleitungen, Kondensatpumpen, Kabelkanäle | 1 | 1.240,00 |",
    "| 5 | Montage, Dichtheitsprüfung, Inbetriebnahme und Einschulung | 1 | 1.420,00 |",
    "| | Summe netto | | 9.870,00 |",
    "| | zuzüglich 20 % USt | | 1.974,00 |",
    "| | Gesamtbetrag | | 11.844,00 |",
    "",
    "Die Montage erfolgt an zwei Tagen, an denen die Ordination geschlossen ist (Freitagnachmittag und Samstag). Die Geräte können im Winter auch heizen.",
    "Für den Außenteil im Innenhof ist die Zustimmung der Hauseigentümergemeinschaft erforderlich; bitte holen Sie diese vor Auftragserteilung ein.",
    "Angebot gültig bis 31.05.2024. Gewährleistung drei Jahre, bei Abschluss eines Wartungsvertrages (jährlich 189,00 EUR netto) fünf Jahre auf den Verdichter.",
    "", "Mit freundlichen Grüßen", "Markus Ebner"]), autor="M. Ebner")

dok(K + "Zahnarztpraxis_Aigner/doc01127.pdf", "scan", """
Dr. med. dent. Bernhard Aigner
Facharzt für Zahn-, Mund- und Kieferheilkunde
Stadtplatz 4, 4633 Oberweidach

Lindmoser Haustechnik GmbH
z. Hd. Herrn Ebner
Gewerbepark 14
4633 Oberweidach

>> Oberweidach, 02.07.2024

!! Reklamation zur Klimaanlage, Ihre Rechnung folgt offenbar demnächst

Sehr geehrter Herr Ebner,

die von Ihnen am 14. und 15. Juni montierte Anlage ist leider alles andere als zufriedenstellend, und ich muss das nun schriftlich festhalten, nachdem zwei Anrufe in Ihrem Büro ohne Ergebnis geblieben sind.

Erstens: Aus dem Deckengerät im Behandlungsraum 2 tritt seit Donnerstag voriger Woche Kondenswasser aus. Es rinnt an der Verkleidung entlang und fällt genau dort herunter, wo der Behandlungsstuhl steht. Wir haben einen Kübel aufgestellt, was in einer Ordination ein unhaltbarer Zustand ist.

Zweitens: Das Gerät im Wartebereich gibt im Kühlbetrieb ein lautes Brummen von sich, das sich auf die Wand zum Nachbarn überträgt. Die Nachbarin hat sich bereits bei mir gemeldet.

Ich fordere Sie auf, beide Mängel bis längstens 9. Juli 2024 zu beheben, und zwar außerhalb meiner Ordinationszeiten (Montag bis Donnerstag 8 bis 17 Uhr). Sollte das nicht geschehen, werde ich vom Rechnungsbetrag zehn Prozent zurückbehalten und mir weitere Schritte vorbehalten.

Nach dem Wasserschaden vom Jänner ist das bereits der zweite Vorfall mit Ihrem Unternehmen. Ich erwarte mir diesmal eine rasche Erledigung.

Mit freundlichen Grüßen

Dr. Bernhard Aigner
""", schrift="serif", stempel="EINGELANGT|3. Juli 2024|Lindmoser Haustechnik", stempel_pos=(0.55, 0.84), nn=True)

# --- Projekt Wohnanlage Birkenweg -------------------------------------------
dok(PB + "Baubesprechung_07_Protokoll.pdf", "pdf", """
>> Hörtenhuber Bau GmbH
>> Generalunternehmer
>> Baumeisterweg 2, 4600 Wels

# Protokoll der 7. Baubesprechung

| Bauvorhaben | Wohnanlage Birkenweg 1-5, Oberweidach, 36 Wohnungen in drei Häusern |
| Bauherrin | Wohnbaugenossenschaft Heimstatt Traun |
| Datum und Ort | 18.06.2024, 8:00 bis 9:20 Uhr, Baubüro Container |
| Protokoll | Bmst. DI Kerstin Auinger, örtliche Bauaufsicht |

## Teilnehmer
Ing. Josef Dallinger (Heimstatt Traun), Bmst. DI Kerstin Auinger (Hörtenhuber Bau), Markus Ebner (Lindmoser Haustechnik, HKLS), Roland Zauner (Elektro Zauner), Arch. DI Veronika Mitterlehner (Planung)

## 1. Terminstand
Haus A: Der Estrich konnte wegen der Lieferprobleme beim Dämmstoff nicht wie geplant eingebracht werden. Verzug zwei Wochen, neuer Termin Estrich ab 01.07.2024. Der Fertigstellungstermin 28.02.2025 bleibt aufrecht, der Puffer ist damit aufgebraucht.
Haus B: Rohbau abgeschlossen, Fenster zu 80 % versetzt.
Haus C: Decke über 2. Obergeschoß wird am 21.06. betoniert.

## 2. Haustechnik (Lindmoser)
Steigleitungen Heizung und Sanitär in Haus B sind fertig montiert. Die Druckprobe der Trinkwasserleitungen Haus B findet am Donnerstag, 27.06.2024, um 7:30 Uhr statt; die Bauaufsicht nimmt teil und erhält das Protokoll.
Fußbodenheizung Haus A: Verlegung beginnt nach Freigabe der Rohdecken am 24.06., Dauer acht Arbeitstage.
Lindmoser meldet Bedenken an: In Haus C sind sechs Deckendurchbrüche für die Lüftung nicht laut Plan ausgespart. Nachträgliche Kernbohrungen gehen zu Lasten des Verursachers; Klärung zwischen Hörtenhuber und Planung bis zur nächsten Besprechung.

## 3. Elektro (Zauner)
Leerverrohrung Haus B abgeschlossen. Der Zählerverteiler für die Heizzentrale wird in Kalenderwoche 28 geliefert.

## 4. Heizzentrale und Pelletslager
Die Brandschutztür T30 zum Pelletslager fehlt noch, Liefertermin laut Schlosser 12.07. Vorher darf nicht befüllt werden. Die Einbringöffnung für den Pufferspeicher (Durchmesser 1,60 m) bleibt bis 05.07. offen.

## 5. Allgemeines
Die Baustraße ist nach Regen kaum befahrbar; Hörtenhuber lässt bis 21.06. nachschottern.
Rauchverbot in allen Gebäuden. Verstöße werden mit 50,00 EUR je Fall dem jeweiligen Unternehmen angelastet.

Nächste Baubesprechung: Dienstag, 02.07.2024, 8:00 Uhr, Baubüro.

Einwände gegen dieses Protokoll sind binnen fünf Werktagen schriftlich einzubringen.
""", pt=10)

dok(PB + "Besprechungsprotokoll_2024-05-14.docx", "docx", """
# Interne Projektbesprechung Birkenweg

| Datum | 14.05.2024, 16:15 bis 17:30 Uhr |
| Anwesend | Gerhard Lindmoser, Petra Schöllhuber, Markus Ebner, Thomas Haidinger, Sabine Achleitner |
| Protokoll | Sabine Achleitner |

## 1. Personaleinsatz
Ab KW 21 arbeiten Haidinger, Kaltenböck und Lehrling Pühringer fix am Birkenweg. Wimmer kommt für die Erdungs- und Potentialausgleichsarbeiten tageweise dazu. Der Kundendienst bleibt bei Reisinger; Hodžić springt ein, sobald die Zahnarztpraxis fertig ist.

## 2. Material
Die Edelstahlrohre für die Technikzentrale sind geliefert und liegen in Halle 3, Regal C. Heizkörper Haus B lagern bereits auf der Baustelle im versperrten Container. Markus bestellt die Wohnungsstationen (36 Stück) bis Ende Mai, Lieferzeit zehn Wochen.
Sabine weist darauf hin, dass die Rechnung des Rohrlieferanten vom April noch nicht freigegeben ist, weil der Lieferschein fehlt. Thomas sucht ihn im Baustellenordner.

## 3. Nachtragsangebote
NA-01 (zusätzliche Gartenwasseranschlüsse, 1.940,00 EUR netto): von der Genossenschaft beauftragt.
NA-02 (geänderte Leitungsführung Tiefgarage, 3.280,00 EUR netto): in Prüfung bei der Bauaufsicht.
NA-03 (zentrale Enthärtungsanlage für alle drei Häuser, 7.850,00 EUR netto): Die Genossenschaft wünscht sie nachträglich wegen der Wasserhärte von 19 °dH. Markus schickt das Angebot bis 17.05. hinaus.

## 4. Bauzeitplan
Druckproben Haus B Ende Juni, Fußbodenheizung Haus A ab Ende Juni, Heizzentrale ab August. Der Pelletskessel wird in KW 33 geliefert; für die Einbringung ist ein Autokran nötig (Markus holt zwei Angebote ein).

## 5. Sonstiges
Gerhard erinnert daran, dass auf dieser Baustelle Regieberichte am selben Tag von der Bauaufsicht zu unterschreiben sind, sonst werden sie nicht anerkannt.
Nächste interne Besprechung: 11.06.2024.
""", kopfzeile="Lindmoser Haustechnik GmbH · Projekt 2024-007 Birkenweg · intern", autor="S. Achleitner")

dok(PB + "scan_20240716_0003.pdf", "scan", """
LINDMOSER HAUSTECHNIK GMBH                     REGIEBERICHT Nr. 0412

Baustelle:    Wohnanlage Birkenweg, Haus C
Auftraggeber: Hörtenhuber Bau GmbH
Datum:        Dienstag, 16.07.2024
Wetter:       sonnig, 29 Grad

Angeordnet durch: Bmst. Auinger (mündlich am 15.07.)

AUSGEFÜHRTE ARBEITEN
Nachträgliche Kernbohrungen für die Lüftungsleitungen, weil die
Aussparungen in den Decken nicht laut Plan hergestellt wurden.
6 Stück Kernbohrung Durchmesser 125 mm durch Stahlbetondecke,
Deckenstärke 25 cm, in den Wohnungen Top 25, 26, 29, 30, 33 und 34.
Bohrkerne entsorgt, Bohrwasser abgesaugt.

ARBEITSZEIT
| Name | von | bis | Stunden |
| Haidinger Thomas | 7:00 | 13:00 | 5,5 |
| Kaltenböck Simon | 7:00 | 13:00 | 5,5 |

GERÄTE UND MATERIAL
| Bezeichnung | Menge |
| Kernbohrgerät mit Ständer, Einsatz | 1 Tag |
| Diamantbohrkrone 125 mm, Verschleiß | 1 Stk |
| Brandschutzmanschette DN 125 | 6 Stk |

BEMERKUNG
Bei Top 30 wurde ein Bewehrungseisen durchtrennt. Statiker wurde
von der Bauaufsicht verständigt.

Für den Auftragnehmer:          Für den Auftraggeber:
gez. Haidinger                  gez. Auinger, 16.07.2024
""", schrift="mono", pt=10.5, nn=True, stempel="ANERKANNT|örtl. Bauaufsicht", stempel_pos=(0.55, 0.86))

dok(PB + "Projektvorstellung.pptx", "pptx", folien=[
    ("Wohnanlage Birkenweg", ["Haustechnik für 36 Wohnungen", "Projektvorstellung für das Team, April 2024", "Markus Ebner"]),
    ("Das Projekt", ["Bauherrin: Wohnbaugenossenschaft Heimstatt Traun", "Generalunternehmer: Hörtenhuber Bau GmbH, Wels",
                     "Drei Häuser, 36 Wohnungen, Tiefgarage mit 40 Stellplätzen", "Baubeginn März 2024, Übergabe 28.02.2025",
                     "Unser Auftrag: Heizung, Lüftung, Sanitär (HKLS)"]),
    ("Unser Auftrag in Zahlen", ["Auftragssumme 612.000 EUR netto", "Kalkulierte Montagestunden: 4.850", "36 Wohnungsstationen, 142 Heizkörper in Haus B und C, Fußbodenheizung in Haus A",
                                 "Rund 3.900 m Rohrleitungen", "Bisher größter Einzelauftrag der Firmengeschichte"]),
    ("Technisches Konzept", ["Pelletskessel 200 kW mit Pufferspeicher 5.000 l", "Thermische Solaranlage 60 m² am Dach von Haus B",
                             "Warmwasser dezentral über Wohnungsstationen (keine Zirkulation, kein Legionellenrisiko)",
                             "Kontrollierte Wohnraumlüftung mit Wärmerückgewinnung je Wohnung", "Trinkwasserleitungen in Edelstahl, Heizung in C-Stahl"]),
    ("Zeitplan", ["April bis Juni: Rohinstallation Haus B", "Juni bis August: Rohinstallation Haus A und C", "August bis Oktober: Heizzentrale und Pelletslager",
                  "November bis Jänner: Komplettierung und Wohnungsstationen", "Februar 2025: Inbetriebnahme, Einregulierung, Abnahme"]),
    ("Team und Zuständigkeiten", ["Projektleitung: Markus Ebner", "Obermonteur: Thomas Haidinger", "Monteure: Simon Kaltenböck, Lehrling Jonas Pühringer",
                                  "Elektro und Regelung: Stefan Wimmer", "Abrechnung und Nachträge: Sabine Achleitner"]),
    ("Worauf wir achten", ["Regieberichte täglich unterschreiben lassen", "Druckproben lückenlos protokollieren", "Material nur im versperrten Container lagern",
                           "Planänderungen sofort an Markus melden, nichts auf Zuruf bauen"]),
], autor="M. Ebner")

# --- Projekt Kindergarten ---------------------------------------------------
dok(PK + "Abnahmeprotokoll.pdf", "pdf", "\n".join(KOPF_LH + [
    "", "# Abnahmeprotokoll", "",
    "| Bauvorhaben | Heizungstausch Kindergarten Oberweidach, Schulgasse 6 |",
    "| Auftraggeberin | Marktgemeinde Oberweidach |",
    "| Auftrag vom | 28.03.2024 |",
    "| Leistung | Demontage des Ölkessels und des Tanks, Einbau einer Luft/Wasser-Wärmepumpe 12 kW mit Pufferspeicher, Anpassung der Verteilung |",
    "| Tag der Abnahme | 30.08.2024 |",
    "",
    "## Anwesend",
    "Für die Auftraggeberin: Amtsleiter Mag. Dietmar Wenzl, Bauhofleiter Hubert Starlinger, Kindergartenleiterin Elisabeth Neuhofer. Für die Auftragnehmerin: Ing. Petra Schöllhuber, Lukas Reisinger.",
    "",
    "## Feststellungen",
    "Die Anlage wurde besichtigt und im Heiz- und Abtaubetrieb vorgeführt. Die Leistung wurde vertragsgemäß und termingerecht am 21.08.2024 fertiggestellt. Die Inbetriebnahme durch den Werkskundendienst erfolgte am 22.08.2024. Das Bedienpersonal wurde eingeschult; Bedienungsanleitung, Hydraulikschema und Inbetriebnahmeprotokoll wurden übergeben.",
    "",
    "## Mängel",
    "| Nr. | Mangel | Behebung bis |",
    "| 1 | Dämmung der Vorlaufleitung im Technikraum auf ca. 3 m unvollständig | 13.09.2024 |",
    "| 2 | Beschriftung der Absperrarmaturen und Stränge fehlt | 13.09.2024 |",
    "| 3 | Schallschutzhaube des Außengerätes wurde beim Transport zerkratzt, Tausch | 30.09.2024 |",
    "",
    "Die Mängel sind unwesentlich und hindern die Übernahme nicht.",
    "",
    "## Übernahme und Fristen",
    "Die Auftraggeberin übernimmt die Leistung mit dem heutigen Tag. Die Gewährleistungsfrist beträgt drei Jahre und endet am 30.08.2027. Für den Verdichter der Wärmepumpe gilt die fünfjährige Werksgarantie bei jährlicher Wartung.",
    "Vom Schlussrechnungsbetrag wird ein Haftrücklass von 3 % einbehalten, der durch eine Bankgarantie abgelöst werden kann.",
    "Eine Pönale ist nicht angefallen.",
    "", "Oberweidach, am 30.08.2024", "",
    "______________________________          ______________________________",
    "Marktgemeinde Oberweidach                    Lindmoser Haustechnik GmbH"]), fusszeile=FUSS_LH, pt=10)

GEMEINDE = absender("Marktgemeinde Oberweidach", "Bauamt", "Marktplatz 1, 4633 Oberweidach",
                    "Tel. 07243 555 10 · bauamt@oberweidach.example")
dok(PK + "Auftragsschreiben_Gemeinde.pdf", "scan", "\n".join(GEMEINDE["kopf"] + ["", "Lindmoser Haustechnik GmbH", "Gewerbepark 14", "4633 Oberweidach",
    "", ">> Zahl: 240-3/2024-We", ">> Oberweidach, 28.03.2024", "",
    "!! Kindergarten Schulgasse 6, Erneuerung der Wärmeerzeugung; Auftragserteilung", "",
    "Sehr geehrter Herr Lindmoser,", "",
    "der Gemeinderat der Marktgemeinde Oberweidach hat in seiner Sitzung am 21.03.2024 beschlossen, Ihrem Unternehmen als Bestbieter den Zuschlag für das oben genannte Vorhaben zu erteilen. Grundlage sind Ihr Angebot vom 19.02.2024 und die Ausschreibungsunterlagen des Ingenieurbüros Gföllner vom Jänner 2024.", "",
    "!! 1. Auftragssumme",
    "Pauschalpreis 57.000,00 EUR netto, das sind 68.400,00 EUR einschließlich 20 % Umsatzsteuer. Der Preis ist ein Festpreis bis zur Fertigstellung.", "",
    "!! 2. Ausführungsfristen",
    "Die Arbeiten sind während der Sommerschließung des Kindergartens auszuführen. Baubeginn frühestens Montag, 15.07.2024. Die betriebsfertige Übergabe hat bis spätestens Freitag, 23.08.2024, zu erfolgen, da der Kindergarten am 02.09.2024 wieder öffnet.", "",
    "!! 3. Pönale",
    "Bei Überschreitung des Fertigstellungstermines wird eine Pönale von 250,00 EUR je Kalendertag vereinbart, höchstens jedoch 5 % der Auftragssumme.",
    "===",
    "!! 4. Rechnungslegung",
    "Eine Abschlagsrechnung über 40 % nach Lieferung der Wärmepumpe, Schlussrechnung nach mängelfreier Übernahme. Zahlungsfrist 30 Tage. Vom Schlussrechnungsbetrag wird ein Haftrücklass von 3 % für die Dauer der Gewährleistung einbehalten.", "",
    "!! 5. Besondere Bedingungen",
    "Der alte Öltank (6.000 l, Stahl, im Keller) ist durch ein befugtes Unternehmen zu reinigen, zu zerlegen und nachweislich zu entsorgen. Der Entsorgungsnachweis ist der Schlussrechnung beizulegen.",
    "Das Außengerät ist an der Ostseite neben dem Müllplatz aufzustellen, nicht an der Gartenseite. Der Schallpegel an der Grundgrenze darf nachts 35 dB(A) nicht überschreiten.",
    "Lärmintensive Arbeiten sind mit der Kindergartenleitung abzustimmen, solange die Sommerbetreuung im Nebengebäude läuft (bis 26.07.).", "",
    "!! 6. Ansprechpersonen",
    "Amtsleiter Mag. Dietmar Wenzl (Vertrag, Rechnungen), Bauhofleiter Hubert Starlinger (Schlüssel, Zutritt).", "",
    "Wir ersuchen Sie, die beiliegende Gleichschrift zum Zeichen Ihres Einverständnisses firmenmäßig zu unterfertigen und bis 08.04.2024 zurückzusenden.", "",
    "Mit freundlichen Grüßen", "Der Bürgermeister:", "Leopold Hinterberger"]),
    schrift="serif", stempel="EINGELANGT|2. April 2024|Lindmoser Haustechnik", stempel_pos=(0.55, 0.02))

dok(PK + "Kalkulation_2024-011.xlsx", "xlsx", blaetter=[
    ("Kostenplan", [
        ["Kostenplan Projekt 2024-011: Heizungstausch Kindergarten Oberweidach"],
        ["Stand: 02.04.2024, erstellt von P. Schöllhuber"],
        [],
        ["Kostenart", "Beschreibung", "Menge", "Einheit", "Einzelkosten EUR", "Gesamt EUR"],
        ["Material", "Wärmepumpe AeroTherm 12 samt Hydraulikmodul, Regelung, Fracht (Thermovent)", 1, "pausch.", 12573.00, 12573.00],
        ["Material", "Rohre, Armaturen, Dämmung, Kleinmaterial", 1, "pausch.", 4850.00, 4850.00],
        ["Material", "Elektromaterial, Zählerplatz, Zuleitung 5x10 mm²", 1, "pausch.", 2380.00, 2380.00],
        ["Lohn", "Monteurstunden Demontage und Montage", 210, "h", 46.00, 9660.00],
        ["Lohn", "Elektriker", 38, "h", 48.00, 1824.00],
        ["Lohn", "Projektleitung und Dokumentation", 30, "h", 62.00, 1860.00],
        ["Fremdleistung", "Tankreinigung und Entsorgung Öltank 6.000 l", 1, "pausch.", 3900.00, 3900.00],
        ["Fremdleistung", "Betonsockel und Kernbohrungen (Baumeister)", 1, "pausch.", 2650.00, 2650.00],
        ["Fremdleistung", "Autokran für Außengerät", 4, "h", 165.00, 660.00],
        ["Fremdleistung", "Inbetriebnahme durch Werkskundendienst", 1, "pausch.", 480.00, 480.00],
        ["Sonstiges", "Fahrtkosten, Kleingeräte, Entsorgung Altmetall", 1, "pausch.", 933.00, 933.00],
        ["Risiko", "Unvorhergesehenes 7 %", 1, "pausch.", 3100.00, 3100.00],
        [],
        ["", "Summe Selbstkosten", "", "", "", 44870.00],
        ["", "Auftragssumme netto", "", "", "", 57000.00],
        ["", "Deckungsbeitrag", "", "", "", 12130.00],
        ["", "Deckungsbeitrag in % der Auftragssumme", "", "", "", 21.3],
    ])], autor="P. Schöllhuber")

# --- Handyfotos von der Baustelle -------------------------------------------
dok("Scans/Handy/IMG_4502.jpg", "foto", """
>> Rohrwerk Steyrtal GmbH
>> Werkstraße 3, 4594 Grünburg

# Lieferschein LS-88213

Datum: 09.07.2024          Kundennummer: 2207
Empfänger: Lindmoser Haustechnik GmbH
Lieferadresse: Baustelle Birkenweg, 4633 Oberweidach, Kranentladung
Bestellt von: Hr. Haidinger

| Pos. | Artikel | Menge |
| 1 | C-Stahlrohr 42 x 1,5 mm, Stange 6 m | 30 Stg |
| 2 | C-Stahlrohr 54 x 1,5 mm, Stange 6 m | 12 Stg |
| 3 | Pressfitting C-Stahl Bogen 90°, 42 mm | 50 Stk |
| 4 | Rohrschelle 54 mm, schallgedämmt | 40 Stk |

Ware in einwandfreiem Zustand übernommen:

Vermerk des Empfängers: 2 Stangen 54 mm verbogen, Annahme unter Vorbehalt. Fahrer hat Fotos gemacht. Haidinger, 9.7.
""", nn=True, pt=12.5)

dok("Scans/Handy/WhatsApp Image 2024-06-03.jpeg", "foto", """
AUFMASS HEIZKÖRPERTAUSCH

Objekt:  Lindenplatz 3, Top 7 (Fr. Mairhofer)
Datum:   03.06.2024, aufgenommen von L. Reisinger

| Raum | Bestand | Neu (Typ, H x L) |
| Wohnzimmer | Gussradiator 14 Glieder | Typ 22, 600 x 1600 |
| Küche | Gussradiator 6 Glieder | Typ 21, 600 x 800 |
| Schlafzimmer | Gussradiator 10 Glieder | Typ 22, 600 x 1200 |
| Kinderzimmer | Gussradiator 8 Glieder | Typ 22, 600 x 1000 |
| Bad | Rohrregister | Handtuchwärmer 1800 x 600 |
| Vorraum | kein Heizkörper | bleibt so |

Nabenabstand alt 500 mm, Anschlüsse seitlich,
neue Ventile mit Voreinstellung nötig.
Steigstrang im Bad sichtbar verrostet, bitte
Hausverwaltung Pöchtrager informieren.
Parkett im Wohnzimmer: Abdeckvlies mitnehmen!
Wunschtermin Mieterin: nicht vor 9 Uhr, nicht am Mittwoch.
""", schrift="mono", nn=True, pt=12)
