"""Organisation, Vorlagen, Listen, Präsentationen, Lieferantenunterlagen, Textdateien."""
from .basis import FUSS_LH, LH, brief, dok

O = "Organisation/"
KOPF_AA = "Lindmoser Haustechnik GmbH · Arbeitsanweisung · gültig ab Unterweisung"

# --- Arbeitsanweisungen -----------------------------------------------------
dok(O + "Arbeitsanweisungen/Arbeitsanweisung_Heissarbeiten.docx", "docx", """
# Arbeitsanweisung AA-03: Heißarbeiten auf Baustellen

| Geltungsbereich | Löten, Schweißen, Trennschleifen, Auftauen und Arbeiten mit dem Gasbrenner außerhalb der Werkstätte |
| Verantwortlich | Obermonteur der Baustelle |
| Fassung | 3 vom 15.01.2024, ersetzt Fassung 2 |

## 1. Vor Beginn
Prüfen, ob sich die Arbeit nicht auch kalt erledigen lässt (Pressen statt Löten).
Freigabeschein beim Bauleiter oder Hausherrn einholen und unterschreiben lassen. Ohne Freigabeschein keine Heißarbeiten.
Brennbares Material im Umkreis von 10 m entfernen oder mit Löschdecken abdecken. Öffnungen, Fugen und Schächte in Wand und Boden abdichten.
Zwei Feuerlöscher (je 6 kg Pulver oder 9 l Schaum) und einen Kübel Wasser bereitstellen.
Rauchmelder im Arbeitsbereich nur nach Rücksprache mit dem Betreiber abdecken und nachher wieder freimachen.

## 2. Während der Arbeit
Eine zweite Person beobachtet die Umgebung, vor allem die Rückseite von Wänden und den Raum darunter.
Gasflaschen stehend sichern, Schläuche auf Risse prüfen, Rückschlagsicherung verwenden.
In Holzdecken, bei Dämmstoffen und in Schächten besonders vorsichtig: Hitzeschutzmatte verwenden.

## 3. Nach der Arbeit
Die Brandwache bleibt mindestens 60 Minuten nach Ende der Heißarbeiten am Arbeitsplatz und kontrolliert auch angrenzende Räume.
Eine weitere Kontrolle erfolgt nach zwei Stunden sowie vor Verlassen der Baustelle. Uhrzeit und Name am Freigabeschein eintragen.
Der ausgefüllte Freigabeschein kommt am selben Tag ins Büro zum Projektakt.

## 4. Im Brandfall
Notruf 122, Personen warnen, Löschversuch nur ohne Eigengefährdung. Danach sofort Gerhard oder Petra verständigen.

Hinweis: Unsere Haftpflichtversicherung zahlt nur, wenn diese Anweisung eingehalten wurde.
""", kopfzeile=KOPF_AA, autor="P. Schöllhuber")

dok(O + "Arbeitsanweisungen/AA_07.docx", "docx", """
# Arbeitsanweisung AA-07: Dichtheitsprüfung von Trinkwasserleitungen

| Geltungsbereich | Alle neu errichteten oder wesentlich geänderten Trinkwasserinstallationen |
| Verantwortlich | Monteur, der die Leitung errichtet hat |
| Fassung | 2 vom 04.03.2024 |

## 1. Grundsatz
Wir prüfen grundsätzlich trocken mit ölfreier Druckluft. Mit Wasser wird nur geprüft, wenn die Anlage innerhalb von 72 Stunden in Betrieb geht, sonst droht Verkeimung in der stehenden Leitung.

## 2. Dichtheitsprüfung
Prüfdruck 150 mbar. Prüfzeit mindestens 120 Minuten bei einem Leitungsvolumen bis 100 Liter; je weitere 100 Liter verlängert sich die Prüfzeit um 20 Minuten.
Während der Prüfzeit darf das Manometer (Anzeigegenauigkeit 1 mbar) keinen Druckabfall zeigen. Alle Verbindungen mit Lecksuchspray kontrollieren.
Unverpresste Verbindungen fallen bei diesem Druck auf. Deshalb vorher KEINE Sichtkontrolle als Ersatz gelten lassen.

## 3. Belastungsprüfung
Anschließend Belastungsprüfung mit 3 bar bei Nennweiten bis DN 50, mit 1 bar bei größeren Nennweiten. Prüfzeit 10 Minuten.
Schutzbrille tragen, niemand hält sich während der Belastungsprüfung im Schacht auf.

## 4. Protokoll
Das Formular F-07 wird für jeden Abschnitt ausgefüllt: Baustelle, Abschnitt, Prüfdruck, Beginn, Ende, Manometer-Nummer, Unterschrift. Bei größeren Baustellen unterschreibt die Bauaufsicht mit.
Das Protokoll ist Voraussetzung dafür, dass Schächte geschlossen und Estriche eingebracht werden dürfen.

## 5. Spülen und Inbetriebnahme
Erst unmittelbar vor der Übergabe mit filtriertem Trinkwasser füllen, jede Entnahmestelle mindestens zwei Minuten spülen, Eckventile und Perlatoren reinigen. Steht die Anlage danach länger als sieben Tage, ist alle 72 Stunden zu spülen (Spülplan beim Bauherrn hinterlegen).
""", kopfzeile=KOPF_AA, autor="P. Schöllhuber", nn=True)

# --- Interne Regelungen und Protokolle --------------------------------------
dok(O + "Teambesprechung_KW38.docx", "docx", """
# Teambesprechung KW 38

| Datum | Montag, 16.09.2024, 6:45 bis 7:30 Uhr, Schauraum |
| Anwesend | alle außer Grünbacher (Kur) und Wimmer (Urlaub) |
| Protokoll | Nadine Feichtlbauer |

## 1. Zeiterfassung
Ab 01.10.2024 werden die Arbeitszeiten nicht mehr auf Papier, sondern in der App am Diensthandy erfasst: Kommen, Gehen, Pause und Baustelle antippen. Die Zettel gelten nur noch bis Ende September. Einschulung in zwei Gruppen am 25.09. um 15:30 Uhr und am 27.09. um 12:30 Uhr. Wer bis 5. des Folgemonats nicht freigibt, bekommt die Diäten erst im nächsten Monat.

## 2. Ordnung in Halle 3
Regal C ist wieder zugestellt. Restmaterial von Baustellen kommt nicht einfach vor das Regal, sondern wird beim Lagerverantwortlichen (Kaltenböck) abgegeben. Jeden letzten Freitag im Monat wird ab 11 Uhr gemeinsam aufgeräumt.

## 3. Werkzeug
Nach dem Einbruch am Birkenweg fehlen zwei Pressmaschinen. Ersatz ist bestellt und kommt in KW 40. Bis dahin Pressmaschine W-0014 aus dem Kundendienstwagen ausborgen und im Kalender eintragen. Teures Werkzeug bleibt über Nacht nicht mehr im Container.

## 4. Schulungen
Hodžić und Reisinger fahren am 08.10. zur Herstellerschulung Wärmepumpen-Regelung nach Salzburg. Erste-Hilfe-Auffrischung für alle am 22.11. von 13 bis 17 Uhr im Feuerwehrhaus.

## 5. Nachfolge Wimmer
Stefan verlässt uns Ende des Monats. Die Stelle ist ausgeschrieben, zwei Bewerbungsgespräche diese Woche. Elektroarbeiten übernimmt vorläufig Elektro Zauner als Subunternehmer.

## 6. Feiern
Weihnachtsfeier am Freitag, 13.12.2024, ab 18 Uhr im Gasthof Zur Linde in Thalberg, mit Begleitung. Anmeldung bis 29.11. bei Nadine.
""", kopfzeile="Lindmoser Haustechnik GmbH · intern", autor="Nadine")

dok(O + "Dokument2.docx", "docx", """
# Regelung Bereitschaftsdienst

Gültig ab 01.01.2024. Diese Regelung ersetzt die Fassung vom Oktober 2021.

## Wer macht Bereitschaft?
Alle Monteure und Servicetechniker mit abgeschlossener Lehre nach einem halben Jahr im Betrieb. Lehrlinge nehmen nicht teil. Derzeit sind sechs Kollegen im Rad, der Plan hängt im Aufenthaltsraum und steht im Kalender.

## Dauer
Die Bereitschaft wechselt wöchentlich und läuft jeweils von Freitag 12:00 Uhr bis zum folgenden Freitag 12:00 Uhr. Tauschen ist erlaubt, muss aber bis Mittwoch im Büro gemeldet werden.

## Erreichbarkeit
Das Bereitschaftshandy (0664 555 01 24) ist außerhalb der Bürozeiten immer eingeschaltet und am Körper. Verpasste Anrufe sind innerhalb von 30 Minuten zurückzurufen. Der Diensthabende bleibt so in der Nähe, dass er binnen einer Stunde beim Kundendienstwagen ist, und trinkt keinen Alkohol.

## Vergütung
| Leistung | Vergütung |
| Bereitschaftspauschale | 180,00 EUR brutto je Woche |
| Pauschale in Wochen mit Feiertag | 220,00 EUR brutto |
| Einsatzzeit werktags 16:00 bis 20:00 Uhr | Überstunde mit 50 % Zuschlag |
| Einsatzzeit 20:00 bis 6:00 Uhr sowie Sonn- und Feiertag | Überstunde mit 100 % Zuschlag |
| Mindestverrechnung je Ausfahrt | 1,5 Stunden |

## Was ist ein Notfall?
Heizungsausfall bei Außentemperatur unter 5 °C, Wasseraustritt, Gasgeruch (zuerst Netzbetreiber verständigen lassen!), Ausfall der Kühlung bei Gewerbekunden mit Wartungsvertrag. Tropfende Wasserhähne und Thermostatfragen werden freundlich auf den nächsten Werktag verlegt.

## Nach dem Einsatz
Einsatzbericht noch am selben Tag am Tablet ausfüllen. Nach einem Nachteinsatz, der nach 1:00 Uhr endet, beginnt der Dienst am nächsten Tag um 10:00 Uhr.
""", nn=True, autor="G. Lindmoser")

dok(O + "Fuhrpark/DWO_2024-03.docx", "docx", """
# Dienstwagenordnung

Fassung vom 01.03.2024, gilt für alle Firmenfahrzeuge der Lindmoser Haustechnik GmbH.

## 1. Nutzung
Montagefahrzeuge dürfen für betriebliche Fahrten und für den Weg zwischen Wohnung und Betrieb verwendet werden. Private Fahrten sind nicht gestattet. Ausgenommen ist der Pkw der Geschäftsführung.
Das Fahrzeug darf nur von Betriebsangehörigen mit gültiger Lenkberechtigung gelenkt werden. Die Führerscheine werden halbjährlich (Jänner und Juli) im Büro kontrolliert.

## 2. Fahrtenbuch
In jedem Fahrzeug wird ein Fahrtenbuch geführt: Datum, Kilometerstand bei Abfahrt und Ankunft, Ziel, Zweck, Name. Das Fahrtenbuch wird zum Monatsende im Büro abgegeben.

## 3. Tanken
Getankt wird ausschließlich mit der Tankkarte des jeweiligen Fahrzeuges. Der PIN wird nicht auf der Karte oder im Fahrzeug notiert. Bei jeder Betankung ist der Kilometerstand einzugeben. Waschen ist einmal pro Monat mit der Tankkarte erlaubt.

## 4. Pflege und Kontrolle
Jeden Montag vor der Abfahrt: Ölstand, Reifendruck, Beleuchtung und Ladungssicherung prüfen. Mängel sofort bei Frau Schöllhuber melden.
Im Fahrzeug gilt Rauchverbot. Der Laderaum wird jeden Freitag aufgeräumt.
Winterreifen sind von 1. November bis 15. April montiert.

## 5. Unfälle und Schäden
Jeder Unfall und jeder Schaden, auch Parkschäden und Kratzer, ist innerhalb von 24 Stunden im Büro zu melden. Bei Unfällen mit Dritten immer den Unfallbericht aus dem Handschuhfach ausfüllen und Fotos machen. Kein Schuldanerkenntnis unterschreiben.

## 6. Strafen
Verkehrsstrafen (Geschwindigkeit, Parken, Handy am Steuer) trägt der Lenker selbst. Anonymverfügungen werden anhand des Fahrtenbuches zugeordnet und vom Lohn abgezogen, sofern der Lenker zustimmt, sonst wird die Lenkerauskunft erteilt.

## 7. Werkzeug im Fahrzeug
Wertvolles Werkzeug (Pressmaschinen, Messgeräte, Wärmebildkamera) bleibt über Nacht nicht sichtbar im Fahrzeug. Das Fahrzeug wird am Firmengelände oder am Wohnort versperrt abgestellt.

Zur Kenntnis genommen (Liste mit Unterschriften liegt im Personalordner).
""", autor="P. Schöllhuber")

dok(O + "Checkliste_neu.docx", "docx", """
# Checkliste: Erster Arbeitstag neuer Kolleginnen und Kollegen

Bitte von Nadine vorbereiten und vom neuen Teammitglied gegenzeichnen lassen.

## Vor dem Eintritt
Anmeldung bei der Sozialversicherung (macht die Lohnverrechnung, Daten bis drei Tage vorher schicken)
Spind beschriften, Platz im Aufenthaltsraum
Benutzerkonto und E-Mail-Adresse bei Stögmüller IT bestellen

## Ausgabe gegen Unterschrift
| Gegenstand | Menge | Anmerkung |
| Arbeitshose | 3 | Größe vorher erfragen |
| T-Shirt mit Logo | 5 | |
| Softshelljacke | 1 | |
| Sicherheitsschuhe S3 | 1 Paar | Gutschein für das Fachgeschäft bis 120,00 EUR |
| Schutzbrille, Gehörschutz, Handschuhe | je 1 | |
| Werkzeugkoffer Grundausstattung | 1 | laut Liste W-Start |
| Tablet mit Hülle und Ladegerät | 1 | nur Monteure |
| Transponder für Büro und Halle 3 | 1 | Nummer notieren |

## Unterweisungen am ersten Tag
Rundgang Büro, Halle 3, Sammelplatz, Feuerlöscher, Erste-Hilfe-Kasten
Sicherheitsunterweisung allgemein (Petra, ca. 45 Minuten) mit Unterschrift
Arbeitsanweisungen AA-01 bis AA-09 aushändigen
Dienstwagenordnung und Regelung Bereitschaftsdienst erklären
Zeiterfassung und Urlaubsantrag zeigen

## In der ersten Woche
Ein erfahrener Kollege wird als Pate zugeteilt und fährt die ersten zwei Wochen mit.
Kurzes Gespräch mit Gerhard am Freitag: Wie war die Woche?

## Nach einem Monat
Rückmeldegespräch mit Petra, Probemonat endet. Fehlendes Werkzeug nachbestellen.
""", autor="Nadine")

# --- Korrespondenz ----------------------------------------------------------
dok("Korrespondenz/Brief_Hallenpark_Tor.docx", "docx", brief(
    LH, ["Hallenpark Oberweidach Immobilien GmbH", "z. Hd. Herrn Ing. Walter Praschl", "Gewerbepark 1", "4633 Oberweidach"],
    "Oberweidach, 05.09.2024", "Halle 3: defektes Sektionaltor, Aufforderung zur Reparatur",
    ["Sehr geehrter Herr Ing. Praschl,",
     "wie Ihrem Hausmeister bereits am 02.09.2024 telefonisch gemeldet, ist der Antrieb des Sektionaltores unserer Halle 3 ausgefallen. Das Tor lässt sich seither nur mit der Notkette bewegen und rastet in geschlossener Stellung nicht mehr ein, kann also von außen aufgeschoben werden.",
     "Das ist für uns aus zwei Gründen untragbar: Zum einen lagert in der Halle Material im Wert von weit über 100.000 EUR, zum anderen verlangt unsere Inhaltsversicherung ausdrücklich, dass das Tor außerhalb der Betriebszeiten versperrt ist. Wir sichern das Tor derzeit behelfsmäßig mit einem quer gestellten Stapler.",
     "Nach dem Mietvertrag fällt die Erhaltung des Tores samt Antrieb in Ihre Zuständigkeit. Wir ersuchen Sie daher, die Reparatur umgehend zu veranlassen, und setzen dafür eine Frist bis Montag, 16.09.2024.",
     "Sollte das Tor bis dahin nicht funktionieren, werden wir die Firma Torbau Schachinger auf Ihre Kosten mit der Instandsetzung beauftragen und uns für die Zeit des Mangels eine Minderung des Mietzinses vorbehalten.",
     "Für die Terminabstimmung erreichen Sie Herrn Kaltenböck unter 0664 555 01 31."],
    "Mit freundlichen Grüßen\nGerhard Lindmoser\nGeschäftsführer"), fusszeile=FUSS_LH, autor="S. Achleitner")

# --- Listen (XLSX) ----------------------------------------------------------
dok("Kalkulation/Preisliste_2024.xlsx", "xlsx", blaetter=[
    ("Regiesätze", [
        ["Preisliste 2024: Regiesätze und Pauschalen (netto, gültig ab 01.02.2024)"],
        [],
        ["Leistung", "Einheit", "Preis netto EUR", "Anmerkung"],
        ["Monteur", "h", 78.00, ""],
        ["Obermonteur", "h", 86.00, ""],
        ["Servicetechniker Kundendienst", "h", 92.00, "inkl. Messgeräte"],
        ["Elektriker", "h", 84.00, ""],
        ["Techniker / Planung", "h", 98.00, ""],
        ["Lehrling ab 2. Lehrjahr", "h", 42.00, "1. Lehrjahr wird nicht verrechnet"],
        ["Fahrtpauschale Zone 1 (bis 15 km)", "Fahrt", 28.00, ""],
        ["Fahrtpauschale Zone 2 (15 bis 40 km)", "Fahrt", 45.00, ""],
        ["Fahrtpauschale Zone 3 (über 40 km)", "km", 0.95, "je gefahrenem km"],
        ["Zuschlag Notdienst 16-20 Uhr", "%", 50, ""],
        ["Zuschlag Notdienst Nacht, Sonn- und Feiertag", "%", 100, ""],
        ["Kleinmaterialpauschale", "Einsatz", 9.50, "Dichtmaterial, Schrauben, Dübel"],
    ]),
    ("Wartungspauschalen", [
        ["Wartungspauschalen Privatkunden 2024 (netto, inkl. Anfahrt Zone 1)"],
        [],
        ["Gerät", "Intervall", "Preis netto EUR", "enthalten"],
        ["Gastherme / Gas-Brennwertgerät", "jährlich", 149.00, "Reinigung, Abgasmessung, Dichtungssatz"],
        ["Ölkessel mit Brenner", "jährlich", 189.00, "Düse, Filter, Abgasmessung"],
        ["Pelletskessel bis 25 kW", "jährlich", 219.00, "Reinigung, Verschleißkontrolle"],
        ["Wärmepumpe Luft/Wasser", "jährlich", 229.00, "Kältekreis-Dichtheitskontrolle, Filter, Protokoll"],
        ["Klimagerät Split, je Innengerät", "jährlich", 89.00, "Filter, Desinfektion, Kondensatablauf"],
        ["Enthärtungsanlage", "jährlich", 119.00, "ohne Salz"],
        ["Wohnraumlüftung", "jährlich", 139.00, "Filterwechsel G4/F7 inklusive"],
        ["Solaranlage thermisch", "alle 2 Jahre", 129.00, "Frostschutzprüfung"],
    ]),
], autor="P. Schöllhuber")

dok(O + "Inventar_Werkzeug.xlsx", "xlsx", blaetter=[
    ("Inventar", [
        ["Inventarliste Werkzeug und Geräte, Stand 30.09.2024"],
        [],
        ["Inventarnr.", "Gerät", "Fabrikat", "Seriennummer", "Standort", "Anschaffung", "Neuwert EUR", "nächste Prüfung", "Anmerkung"],
        ["W-0011", "Akku-Pressmaschine 15-54 mm", "Presstec P54", "PT-2209-4471", "Fahrzeug TF-482 KT", "03/2021", 3150.00, "03/2025", ""],
        ["W-0012", "Akku-Pressmaschine 15-35 mm", "Presstec P35", "PT-2301-0932", "gestohlen 15.08.2024", "01/2023", 2890.00, "", "Versicherungsfall"],
        ["W-0013", "Akku-Pressmaschine 15-35 mm", "Presstec P35", "PT-2301-0933", "gestohlen 15.08.2024", "01/2023", 2890.00, "", "Versicherungsfall"],
        ["W-0014", "Akku-Pressmaschine 15-35 mm", "Presstec P35", "PT-2306-1208", "Fahrzeug TF-219 HS", "06/2023", 2890.00, "06/2025", ""],
        ["W-0020", "Kernbohrgerät mit Bohrständer", "Diamak KB 200", "DK-88123", "gestohlen 15.08.2024", "05/2020", 1760.00, "", "Versicherungsfall"],
        ["W-0021", "Rohrreinigungsmaschine Trommel", "Rotaflex R80", "RF-55017", "Halle 3, Regal A", "09/2019", 1420.00, "09/2025", ""],
        ["W-0024", "Kältemittel-Absaugstation", "Frigotool AS-2", "FT-A2-3391", "Fahrzeug TF-731 LM", "04/2022", 1980.00, "04/2025", ""],
        ["W-0025", "Vakuumpumpe zweistufig", "Frigotool VP-6", "FT-V6-1170", "Fahrzeug TF-731 LM", "04/2022", 640.00, "", ""],
        ["W-0027", "Akku-Bohrhammer", "Hammerwerk BH 28", "HW-660318", "gestohlen 15.08.2024", "11/2022", 725.00, "", "Versicherungsfall"],
        ["W-0031", "Wärmebildkamera", "Thermoscan T3", "TS-300-08145", "Fahrzeug TF-219 HS", "02/2024", 2380.00, "", "Kundendienst, nur im Koffer transportieren"],
        ["W-0033", "Abgasmessgerät", "Analytix A500", "AX-5-20331", "Fahrzeug TF-219 HS", "10/2021", 1890.00, "10/2024", "jährliche Kalibrierung fällig!"],
        ["W-0034", "Abgasmessgerät", "Analytix A500", "AX-5-20498", "Fahrzeug TF-482 KT", "10/2021", 1890.00, "11/2024", ""],
        ["W-0038", "Rohrgefriergerät", "Frostline 54", "FL-2291", "Halle 3, Regal A", "03/2018", 1150.00, "", ""],
        ["W-0040", "Schweißgerät autogen, Flaschenwagen", "Flammtec", "ohne", "Halle 3, Werkstatt", "06/2015", 890.00, "06/2025", "Schläuche 2023 getauscht"],
        ["W-0044", "Druckprüfpumpe elektrisch mit Manometer", "Rotaflex DP 60", "RF-D-9012", "Fahrzeug TF-482 KT", "07/2022", 780.00, "07/2025", "Manometer Nr. 7"],
        ["W-0051", "Leiter Alu 3-teilig 3x10", "Steigfix", "ohne", "Fahrzeug TF-608 PK", "04/2023", 310.00, "04/2025", "Leiterprüfung jährlich"],
        ["W-0055", "Elektro-Gabelstapler 1,6 t", "EFG 316", "91 044 357", "Halle 3", "05/2019", 21500.00, "04/2025", "Wartungsvertrag"],
        ["W-0060", "Schraubenkompressor 7,5 kW", "Aichinger SK 8", "AI-22-70931", "Halle 3, Werkstatt", "11/2022", 5400.00, "11/2025", "Druckbehälterprüfung"],
    ])], autor="S. Kaltenböck")

dok(O + "Fuhrpark/Mappe1.xlsx", "xlsx", blaetter=[
    ("Tabelle1", [
        ["Fuhrpark Übersicht 2024"],
        [],
        ["Kennzeichen", "Fahrzeug", "Erstzulassung", "Lenker", "km-Stand 30.09.", "§ 57a nächste Begutachtung", "Service nächstes", "Finanzierung", "Tankkarte Nr."],
        ["TF-482 KT", "Kastenwagen 3,5 t", "08/2023", "Haidinger", 64810, "08/2025", "bei 90.000 km", "Leasing bis 08/2027", "7001"],
        ["TF-731 LM", "Kastenwagen 3,0 t", "05/2021", "Hodžić", 88420, "05/2025", "11/2024", "Eigentum", "7002"],
        ["TF-219 HS", "Kastenwagen 2,8 t, Kundendienst", "03/2020", "Reisinger", 121300, "03/2025", "12/2024", "Eigentum", "7003"],
        ["TF-355 EW", "Hochdachkombi", "10/2019", "Wimmer (bis 30.09.)", 97150, "10/2024", "10/2024", "Eigentum", "7004"],
        ["TF-608 PK", "Pritsche mit Ladekran", "06/2017", "Kaltenböck / Lager", 143900, "06/2025", "01/2025", "Eigentum", "7005"],
        ["TF-100 GL", "Kombi elektrisch", "03/2023", "G. Lindmoser", 41200, "03/2026", "03/2025", "Leasing bis 03/2026", "Ladekarte 12"],
        [],
        ["Anhänger O2 gebremst, TF-844 AN", "Tieflader 2,7 t", "04/2016", "", "", "04/2025", "", "Eigentum", ""],
        [],
        ["Notizen: TF-355 EW nach Austritt Wimmer verkaufen oder für Lehrling behalten? Reifen hinten TF-482 KT vor Winter tauschen."],
    ])], autor="P. Schöllhuber", nn=True)

dok("Lager/Tabelle_neu.xlsx", "xlsx", blaetter=[
    ("Bestand", [
        ["Lagerbestand Halle 3, Zählung vom 27.09.2024"],
        [],
        ["Artikelnr.", "Bezeichnung", "Lagerplatz", "Einheit", "Bestand", "Mindestbestand", "nachbestellen"],
        ["10-2210", "Kupferrohr 15 x 1,0 mm, Stange 5 m", "A-01", "Stg", 64, 40, "nein"],
        ["10-2215", "Kupferrohr 18 x 1,0 mm, Stange 5 m", "A-02", "Stg", 22, 40, "ja"],
        ["10-2222", "Kupferrohr 22 x 1,0 mm, Stange 5 m", "A-03", "Stg", 8, 30, "ja"],
        ["12-3516", "Mehrschichtverbundrohr 16 x 2 mm, Rolle 200 m", "B-01", "Rolle", 9, 4, "nein"],
        ["12-3520", "Mehrschichtverbundrohr 20 x 2 mm, Rolle 100 m", "B-02", "Rolle", 3, 4, "ja"],
        ["14-1535", "Edelstahlrohr 35 x 1,5 mm, Stange 6 m", "C-04", "Stg", 11, 0, "Rest Birkenweg"],
        ["20-0422", "Pressfitting Kupfer Bogen 90° 22 mm", "D-11", "Stk", 310, 150, "nein"],
        ["20-0428", "Pressfitting Kupfer T-Stück 28 mm", "D-14", "Stk", 35, 60, "ja"],
        ["20-0516", "Pressfitting Verbundrohr Kupplung 16 mm", "D-20", "Stk", 480, 200, "nein"],
        ["30-1101", "Eckventil 1/2 Zoll verchromt", "E-02", "Stk", 96, 50, "nein"],
        ["30-1140", "Thermostatventil-Set Eckform 1/2 Zoll", "E-05", "Set", 14, 20, "ja"],
        ["30-2200", "Kugelhahn 1 Zoll mit Entleerung", "E-09", "Stk", 41, 20, "nein"],
        ["40-0600", "Rohrisolierung 22 mm, Dämmstärke 20 mm, Karton 60 m", "F-01", "Kart.", 7, 5, "nein"],
        ["40-0610", "Rohrisolierung 28 mm, Dämmstärke 30 mm, Karton 40 m", "F-02", "Kart.", 2, 5, "ja"],
        ["50-7001", "Umwälzpumpe Hocheffizienz 25-60, Baulänge 180 mm", "G-03", "Stk", 6, 4, "Rückruf Hersteller prüfen!"],
        ["50-7010", "Membran-Ausdehnungsgefäß 25 l", "G-07", "Stk", 5, 3, "nein"],
        ["60-0150", "Hanf, Dichtpaste, Teflonband (Sortiment)", "H-01", "Set", 18, 10, "nein"],
        ["70-0033", "Kältemittel R32, Flasche 9 kg", "Gitterbox außen", "Fl.", 3, 2, "nein"],
        ["70-0040", "Flüssiggas Propan, Flasche 11 kg", "Gitterschrank Nord", "Fl.", 5, 3, "nein"],
    ])], autor="S. Kaltenböck", nn=True)

# --- Präsentationen ---------------------------------------------------------
dok("Marketing/Firmenpraesentation_2024.pptx", "pptx", folien=[
    ("Lindmoser Haustechnik", ["Heizung · Sanitär · Lüftung · Elektro", "Ihr Installateur in Oberweidach"]),
    ("Wer wir sind", ["1994 von Josef Lindmoser als Ein-Mann-Installationsbetrieb in einer Garage gegründet",
                      "Seit 2011 in zweiter Generation geführt von Gerhard Lindmoser", "2018 Umwandlung in eine GmbH und Übersiedlung in den Gewerbepark",
                      "Heute 16 Beschäftigte, davon zwei Lehrlinge", "Jahresumsatz 2023: 2,9 Mio. EUR"]),
    ("Was wir machen", ["Heizungstausch: Wärmepumpen, Pellets, Fernwärme", "Badsanierung aus einer Hand", "Lüftungs- und Klimaanlagen für Gewerbe und Gastronomie",
                        "Elektroinstallation, Photovoltaik-Anbindung, Ladestationen", "Kundendienst und Wartung mit 24-Stunden-Bereitschaft"]),
    ("Für wen wir arbeiten", ["Rund 1.400 Privatkunden im Umkreis von 30 km", "Wohnbaugenossenschaften und Hausverwaltungen", "Gemeinden: Kindergärten, Schulen, Amtsgebäude",
                              "Gewerbe: Gasthäuser, Bäckereien, Ordinationen"]),
    ("Referenzen 2023/2024", ["Wohnanlage Birkenweg, 36 Wohnungen: Pelletsheizung, Lüftung, Sanitär", "Kindergarten Oberweidach: Umstieg von Öl auf Wärmepumpe in sechs Wochen",
                              "Gasthof Zur Linde: neue Küchenlüftung mit Wärmerückgewinnung", "Über 60 Badsanierungen in Einfamilienhäusern"]),
    ("Qualität und Ausbildung", ["Meisterbetrieb, zertifizierter Wärmepumpen-Installateur", "Vier Techniker mit Kältemittel-Zertifikat Kategorie I",
                                 "Seit 1996 insgesamt 23 Lehrlinge ausgebildet", "Ausgezeichnet als Vorbildlicher Lehrbetrieb des Bezirks Traunfeld 2022"]),
    ("Kontakt", ["Gewerbepark 14, 4633 Oberweidach", "Tel. 07243 555 01-0", "Schauraum: Montag bis Donnerstag 8-12 und 13-17 Uhr, Freitag 8-12 Uhr"]),
], autor="G. Lindmoser")

dok(O + "Schulung_Arbeitssicherheit.pptx", "pptx", folien=[
    ("Jährliche Unterweisung Arbeitssicherheit", ["Lindmoser Haustechnik GmbH", "Jänner 2024, Ing. Petra Schöllhuber"]),
    ("Warum wir das machen", ["2023: drei meldepflichtige Arbeitsunfälle, 41 Ausfalltage", "Zwei davon Stürze von Leitern", "Ziel 2024: kein Unfall mit Ausfall",
                              "Unterweisung ist gesetzliche Pflicht und wird mit Unterschrift bestätigt"]),
    ("Persönliche Schutzausrüstung", ["Sicherheitsschuhe S3 immer, auch im Kundendienst", "Schutzbrille bei Stemm-, Bohr-, Schleif- und Lötarbeiten",
                                      "Gehörschutz ab 85 dB(A): Kernbohren, Stemmen, Trennschleifen", "Helm auf jeder Baustelle mit Kranbetrieb oder Arbeiten über Kopf",
                                      "Schnittschutzhandschuhe beim Blechkanalbau"]),
    ("Leitern und Absturzsicherung", ["Leitern sind Verkehrswege, keine Arbeitsplätze: höchstens kurze, leichte Arbeiten", "Stehleiter: oberste zwei Sprossen nicht betreten",
                                      "Anlegeleiter: Anstellwinkel etwa 70 Grad, einen Meter über die Austrittsstelle hinaus", "Ab 2,00 m Absturzhöhe Gerüst oder Absturzsicherung verwenden",
                                      "Am Dach nur mit Auffanggurt und geprüftem Anschlagpunkt", "Beschädigte Leitern sofort aussondern und im Büro melden"]),
    ("Gefahrstoffe", ["Kältemittel: nie in geschlossenen Räumen ohne Lüftung ablassen", "Flussmittel, Kleber, Reiniger: Sicherheitsdatenblätter liegen im Büro und am Tablet",
                      "Asbestverdacht bei alten Dichtungen, Flanschen und Rohrummantelungen: nicht bearbeiten, Petra anrufen", "Gasflaschen im Fahrzeug nur mit Lüftungsgitter und gesichert transportieren"]),
    ("Elektrische Gefahren", ["Fünf Sicherheitsregeln: freischalten, sichern, Spannungsfreiheit feststellen, erden, abdecken", "Arbeiten an Verteilern nur durch Elektrofachkräfte",
                              "Baustromverteiler mit FI 30 mA, Kabel vor Gebrauch auf Schäden prüfen"]),
    ("Wenn doch etwas passiert", ["Erste Hilfe leisten, Notruf 144, Unfallstelle sichern", "Ersthelfer im Betrieb: Achleitner, Haidinger, Reisinger",
                                  "Jeden Unfall und Beinaheunfall am selben Tag im Büro melden", "Verbandsbuch im Fahrzeug ausfüllen, auch bei kleinen Verletzungen"]),
], autor="P. Schöllhuber")

dok("Marketing/Präsentation1.pptx", "pptx", folien=[
    ("Raus aus Öl und Gas", ["Informationsabend für Hausbesitzer", "Donnerstag, 17.10.2024, 19 Uhr, Pfarrsaal Oberweidach", "Lindmoser Haustechnik"]),
    ("Warum jetzt tauschen?", ["Ölkessel über 20 Jahre: Wirkungsgrad oft unter 80 %", "CO2-Bepreisung macht fossile Brennstoffe jedes Jahr teurer",
                               "Ersatzteile für alte Brenner werden knapp", "Förderungen sind derzeit so hoch wie nie"]),
    ("Welche Heizung passt zu meinem Haus?", ["Wärmepumpe: ideal bei Fußbodenheizung oder großen Heizkörpern, Vorlauf bis 55 °C", "Pellets: für Altbauten mit hohem Wärmebedarf und vorhandenem Tankraum",
                                             "Fernwärme: wo das Netz der Gemeinde liegt (Ortskern, Schulgasse, Siedlerstraße)", "Wir messen vor jedem Angebot die Heizlast, nicht nur die Kesselleistung"]),
    ("Förderung 2024", ["Bund: bis zu 75 % der Kosten, höchstens 18.000 EUR bei Wärmepumpe Luft/Wasser", "Land: zusätzlich 2.900 EUR Pauschale",
                        "Gemeinde Oberweidach: 500 EUR Umweltbonus", "Einkommensschwache Haushalte: bis 100 % der Kosten",
                        "Wichtig: zuerst registrieren, dann beauftragen", "Wir erledigen den Antrag für Sie"]),
    ("Rechenbeispiel Einfamilienhaus", ["Baujahr 1985, 160 m², bisher 2.800 l Heizöl pro Jahr", "Wärmepumpe 10 kW samt Demontage Ölkessel und Tank: 31.400 EUR brutto",
                                        "Förderung Bund 18.000 EUR, Land 2.900 EUR, Gemeinde 500 EUR", "Eigenanteil 10.000 EUR",
                                        "Heizkosten vorher ca. 3.300 EUR, nachher ca. 1.350 EUR pro Jahr"]),
    ("So läuft es ab", ["1. Kostenlose Besichtigung und Heizlastberechnung", "2. Angebot und Förderregistrierung", "3. Einbau in fünf bis sieben Arbeitstagen, zwei Tage ohne Heizung",
                        "4. Inbetriebnahme, Einschulung, Förderabrechnung", "Lieferzeit derzeit acht bis zehn Wochen"]),
    ("Fragen?", ["Petra Schöllhuber und Markus Ebner stehen beim Buffet für Sie bereit", "Termin für die Besichtigung gleich heute eintragen"]),
], autor="M. Ebner", nn=True)

# --- Lieferantenunterlagen (englisch) ---------------------------------------
dok("Lieferanten/Thermovent/Commissioning_Training.pptx", "pptx", folien=[
    ("AeroTherm Commissioning Training", ["Thermovent partner academy", "Module 3: first start-up of AeroTherm 8 / 12 / 16 air-to-water heat pumps"]),
    ("Before you switch on", ["Outdoor unit on a level base, minimum 300 mm clearance to the wall", "Condensate drain frost-protected and tested with two litres of water",
                              "Strainer installed in the return line, arrow in flow direction", "Electrical supply: 3 x 400 V, 16 A type C breaker, separate RCD type B"]),
    ("Hydraulics checklist", ["System pressure cold: 1.5 bar", "Expansion vessel pre-charge: 1.0 bar", "Purge air from the plate heat exchanger using the manual vent",
                              "Minimum flow rate AeroTherm 12: 1,400 litres per hour", "Buffer tank of at least 100 litres required for defrost"]),
    ("Controller settings", ["Run the installer wizard on the ClimaControl Touch", "Select heating circuit type: underfloor (35 °C) or radiators (50 °C)",
                             "Set bivalence point, default minus 7 °C", "Enable screed drying programme only on request", "Register the unit in the partner portal within 30 days"]),
    ("Common error codes", ["E07: flow rate too low. Check strainer, pump speed and air in the system", "E12: high pressure fault. Check water temperature and flow",
                            "E21: outdoor sensor open circuit", "E33: communication lost between indoor and outdoor unit, check bus cable polarity", "Never reset a fault more than three times without finding the cause"]),
    ("Handover to the customer", ["Explain the display, holiday mode and hot water boost", "Hand over the commissioning report and warranty card",
                                  "Recommend annual maintenance", "Leave your service hotline sticker on the indoor unit"]),
], autor="Thermovent Academy")

dok("Lieferanten/Thermovent/Warranty_Terms_AeroTherm.docx", "docx", """
# Thermovent Warranty Terms for AeroTherm Heat Pumps

Edition 2024/01, applicable to appliances installed in Austria and Germany

## 1. Warranty periods
| Component | Period |
| Complete appliance, parts | 2 years |
| Compressor | 5 years |
| Stainless steel hot water cylinder | 5 years against corrosion |
| Controller and electronic boards | 2 years |

The periods start on the date of commissioning, but no later than six months after delivery from our warehouse.

## 2. Conditions
The appliance must be installed and commissioned by an authorised Thermovent partner. The commissioning report must be uploaded to the partner portal within 30 days; otherwise the periods start on the delivery date.

The extended compressor warranty of 5 years applies only if maintenance is carried out once every calendar year by an authorised partner and recorded in the service log. If a yearly maintenance is missed, the compressor warranty ends at the standard 2 years.

Water quality must comply with the installation manual (hardness, conductivity, pH). Damage caused by scale or sludge is excluded.

## 3. What is covered
Thermovent supplies replacement parts free of charge. Labour is reimbursed to the partner at a flat rate of EUR 65.00 per hour, up to the standard repair time listed in the service manual. Travel is reimbursed at a flat rate of EUR 40.00 per call-out during the first 2 years.

## 4. What is not covered
Wear parts such as filters, strainers and anodes. Refrigerant losses caused by third-party work. Damage from frost, lightning, flooding or incorrect electrical supply. Consequential losses, for example the cost of temporary heating.

## 5. How to claim
Claims are submitted by the partner through the portal, stating the serial number, the error code and a short description. Defective parts must be returned within 14 days with the RMA label, otherwise they are invoiced.

Thermovent Heiztechnik GmbH, Salzburg
""", autor="Thermovent")

# --- Textdateien ------------------------------------------------------------
dok(O + "notizen.txt", "txt", """
NOTIZEN SABINE (laufend)

- Feuerlöscherprüfung Büro + Halle 3 fällig im November, Fa. Brandschutz Kienesberger anrufen (letzte Prüfung 11/2022, 9 Löscher)
- Schlüssel Nr. 14 (Hintereingang Halle) fehlt seit Juli, lt. Simon hat ihn evtl. noch der Stefan -> vor seinem letzten Tag fragen!!
- Code Alarmanlage Halle wurde am 03.09. geändert, neue Zettel im Tresor, NICHT per Mail verschicken
- Kaffeemaschine entkalken (Service-Licht leuchtet seit zwei Wochen)
- Getränkelieferung: jeden zweiten Dienstag, Leergut am Vortag zum Hintereingang stellen
- Fr. Mairhofer Lindenplatz 3 Top 7 wegen Heizkörpertausch zurückrufen, NICHT am Mittwoch, nicht vor 9
- Steuerberater will Inventurliste bis Ende April -> Simon erinnern
- Gerhard: Blumen für 20-jähriges Dienstjubiläum Erwin am 2.12. bestellen, Gutschein Therme
- Parkplatzmarkierung im Hof verblasst, Vermieterin fragen ob sie das im Zuge der Fassade mitmacht
- Stromanbieter: Vertragsbindung endet 31.03.2025, Vergleichsangebot einholen (Verbrauch ca. 38.500 kWh)
- Jahresvignette digital für alle sechs Autos im Dezember verlängern
- Drucker im 1. Büro: Trommel bald leer, Meldung kommt schon
""", nn=True)

dok("Lieferanten/Nordfjord/mail_export.txt", "txt", """
From: Ingrid Solheim <ingrid.solheim@nordfjord-pumps.example>
To: Markus Ebner <m.ebner@lindmoser-haustechnik.example>
Cc: orders@nordfjord-pumps.example
Date: Tue, 17 Sep 2024 10:42:13 +0200
Subject: RE: PO-2024-0915 / 40 x NF-Circ 25-60 / delivery date

Dear Markus,

Thank you for your message and apologies for not getting back to you yesterday.

I am afraid I have to confirm what our forwarder told you: the 40 circulators on your purchase order PO-2024-0915 will not leave Bergen this week as planned. The dock workers at the container terminal have been on strike since 9 September, and our export containers have been stuck on the quay ever since. The dispute was settled last night, but the terminal expects it will take about two weeks to clear the backlog.

Our revised schedule is as follows:

  Original delivery to Oberweidach:   23 September 2024
  New confirmed delivery:             14 October 2024

That is a delay of three weeks. I understand this is tight for your housing project. If it helps, we can send 10 units by air freight from our Hamburg stock at our own expense; these could be with you by 26 September. Please let me know by Thursday whether you want this partial delivery.

All units on this order come from production week 30 or later and are therefore not affected by the safety notice concerning the control boards.

As a gesture of goodwill we will apply a 4 % discount to the invoice for this order.

Best regards,
Ingrid Solheim
Sales Support Central Europe
Nordfjord Pumps AS, Bergen

-----Original Message-----
From: Markus Ebner
Sent: Monday, 16 September 2024 08:05
Subject: PO-2024-0915 / delivery date

Dear Ingrid,
your forwarder called to say our pumps are not coming next week. We need them for the 36 apartment stations at Birkenweg, installation starts in November but we want to pre-assemble in October. Can you please confirm a firm date?
Regards, Markus
""", nn=True)

dok("IT/LIESMICH_Datensicherung.txt", "txt", """
DATENSICHERUNG LINDMOSER HAUSTECHNIK
====================================
Stand: 12.02.2024, eingerichtet von Stögmüller IT (Clemens, 0664 555 77 40)

1) WAS WIRD GESICHERT
   - Server SRV01: Laufwerk F: (Firmendaten, Projekte, Scans), Datenbank der Branchensoftware
   - Postfächer (liegen in der Cloud, werden zusätzlich täglich abgezogen)
   - NICHT gesichert: lokale Desktops und Downloads auf den PCs! Nichts Wichtiges lokal speichern.

2) WIE OFT
   - Täglich 22:30 Uhr: Sicherung auf das NAS im Serverschrank (30 Tage Aufbewahrung)
   - Täglich 02:00 Uhr: verschlüsselte Kopie ins Rechenzentrum (90 Tage)
   - Jeden Freitag: zusätzlich auf eine der beiden USB-Platten (beschriftet A und B)

3) PLATTENWECHSEL (Aufgabe Büro, derzeit Sabine, Vertretung Nadine)
   - Jeden Montag in der Früh die Platte am Server abstecken (erst "Auswerfen" am Bildschirm!)
   - Die andere Platte anstecken
   - Die abgesteckte Platte kommt NICHT in den Schreibtisch, sondern Sabine nimmt sie mit
     und verwahrt sie zu Hause im Schließfach. Es ist also immer eine Platte außer Haus.
   - Wechsel in der Liste an der Schranktür eintragen

4) KONTROLLE
   - Jeden Morgen kommt ein Mail "Sicherung OK" oder "Sicherung FEHLER" an office@
   - Bei FEHLER oder wenn kein Mail kommt: Clemens anrufen, nicht selber herumprobieren
   - Einmal im Quartal macht Clemens eine Probe-Rücksicherung und schickt ein Protokoll

5) WENN DER SERVER AUSFÄLLT
   - Ruhe bewahren, nichts aus- und einschalten
   - Clemens anrufen (Reaktion laut Vertrag binnen 2 Arbeitsstunden)
   - Notbetrieb: Angebote und Rechnungen können am Notebook von Petra offline geschrieben werden
""")
