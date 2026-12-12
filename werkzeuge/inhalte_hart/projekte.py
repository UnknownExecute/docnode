"""Projektordner der Achleitner Metallbau GmbH: Angebote, Aufträge, Baubesprechungen,
Aufmaße, Statik, Abnahmen, Mängellisten, Nachträge und Bautagesberichte.

Je Projekt aus der Tabelle im Auftrag ein Unterordner unter ``Projekte/``.
Alles ist frei erfunden.
"""
from .basis import AM, EMPF, FUSS_AM, KOPF_AM, absender, brief, dok, eur, rechnung

P = "Projekte/"
PS = P + "P-2023-041_Steg_Forstbach/"
PW = P + "P-2024-007_Wohnanlage_Sonnleiten/"
PH = P + "P-2024-015_Kernstock_Lagerhalle/"
PL = P + "P-2024-022_Landesklinikum_Fluchtstiege/"
PG = P + "P-2024-033_Weingut_Tschermonegg/"
PA = P + "P-2025-004_Autohaus_Pichlmaier/"


def summe(pos: list[tuple]) -> float:
    """Nettosumme einer Positionsliste (Bezeichnung, Menge, Einheit, Einzelpreis)."""
    return round(sum(round(m * p, 2) for _, m, _, p in pos), 2)


ANGEBOT_SCHLUSS = [
    "## Bedingungen",
    "Alle Preise verstehen sich in Euro ohne Umsatzsteuer. An dieses Angebot halten wir uns drei Monate gebunden.",
    "Grundlage sind die ÖNORM B 2110 und die ÖNORM B 2225 (Schlosser- und Stahlbauarbeiten) in der geltenden Fassung. Die Ausführung erfolgt nach EN 1090-2 in der Ausführungsklasse EXC2.",
    "Nicht enthalten sind Baumeister-, Erd- und Elektroarbeiten sowie behördliche Gebühren, sofern sie nicht ausdrücklich angeführt sind.",
]

# ===========================================================================
# P-2023-041  Gemeinde Sankt Veit am Forst: Fußgängersteg über den Forstbach
# ===========================================================================
GEMEINDE = ["Gemeinde Sankt Veit am Forst", "Bauamt, z. Hd. Herrn Herbert Maierhofer", "Hauptplatz 1", "8472 Sankt Veit am Forst"]
ABS_GEMEINDE = absender("Gemeinde Sankt Veit am Forst", "Der Bürgermeister", "Hauptplatz 1, 8472 Sankt Veit am Forst",
                        "Tel. 03453 555 20 · gemeinde@sankt-veit-forst.example")

POS_STEG = [
    ("Werkstatt- und Montageplanung, Schweißfolgeplan, Übersichtszeichnung zur Freigabe", 1, "pausch.", 9800.00),
    ("Stahltragwerk Steg, zwei Fachwerkhauptträger aus Rechteckhohlprofilen S355J2, Querträger und Windverband, rund 18,4 t, gefertigt in zwei Schüssen", 1, "pausch.", 92500.00),
    ("Feuerverzinkung nach EN ISO 1461 und Deckbeschichtung (Duplex) im Farbton DB 703", 1, "pausch.", 21300.00),
    ("Füllstabgeländer Höhe 1,20 m mit Handlauf aus Edelstahl, beidseitig", 49.2, "m", 385.00),
    ("Gehbelag aus GFK-Gitterrosten mit geschlossener, besandeter Oberfläche", 61.5, "m²", 310.00),
    ("Transport mit Sondergenehmigung, Autokran und Einhub in einem Stück", 1, "pausch.", 14800.00),
    ("Elastomerlager, Ankerplatten und Vergussarbeiten an den Widerlagern", 1, "pausch.", 6400.00),
]
NETTO_STEG = summe(POS_STEG)

dok(PS + "Angebot_AN-2023-118_Steg.pdf", "pdf", rechnung(
    AM, "AN-2023-118", "14.09.2023", POS_STEG, empf=GEMEINDE, nummer_wort="Angebotsnummer",
    betreff="Angebot AN-2023-118: Fußgängersteg über den Forstbach",
    zeilen_kopf=["Bearbeiterin: Dipl.-Ing. Katrin Lesjak, Durchwahl 24", "Ihre Anfrage vom 21.08.2023"],
    vortext="Sehr geehrter Herr Maierhofer, wir danken für die Einladung zur Angebotslegung und die Begehung am 29.08.2023. Auf Grundlage des Entwurfs des Ziviltechnikerbüros Harrer (Plan Nr. 23-087-E02) bieten wir den Steg zwischen Mühlgasse und Sportplatzweg wie folgt an:",
    schluss=["## Ausführung und Termine",
             "Stützweite 24,60 m, lichte Breite zwischen den Handläufen 2,50 m. Die Widerlager und die Zuwegung errichtet die Gemeinde durch den Baumeister bauseits.",
             "Fertigung im Werk Industriestraße von Jänner bis März 2024, Einhub im April 2024 nach Abstimmung mit dem Kranunternehmen. Für den Einhub ist die Landesstraße L 304 einen halben Tag zu sperren; den Antrag stellt die Gemeinde.",
             "Zahlungsplan: 30 % bei Auftragserteilung, 40 % bei Fertigstellung im Werk, 30 % nach Abnahme, jeweils 30 Tage netto.",
             "Als Option bieten wir eine LED-Handlaufbeleuchtung um 11.900,00 EUR netto an. Sie ist in der Summe nicht enthalten.",
             "", *ANGEBOT_SCHLUSS, "",
             "Mit freundlichen Grüßen", "Dipl.-Ing. Katrin Lesjak, Projektleitung Stahlbau"]), fusszeile=FUSS_AM)

dok(PS + "Auftragsschreiben_Gemeinde_2023-10-23.pdf", "scan", brief(
    ABS_GEMEINDE, EMPF, "Sankt Veit am Forst, 23.10.2023",
    "Auftragsschreiben: Fußgängersteg über den Forstbach, GZ 612-3/2023",
    ["Sehr geehrte Frau Dipl.-Ing. Lesjak,",
     "der Gemeinderat hat in seiner Sitzung vom 19.10.2023 unter Tagesordnungspunkt 7 einstimmig beschlossen, die Stahlbauarbeiten für den Fußgängersteg über den Forstbach an Ihr Unternehmen zu vergeben. Auf Grundlage dieses Gemeinderatsbeschlusses und Ihres Angebotes AN-2023-118 vom 14.09.2023 erteilen wir Ihnen hiermit den Auftrag.",
     f"Die Auftragssumme beträgt {eur(NETTO_STEG)} EUR netto, das sind {eur(NETTO_STEG * 1.2)} EUR einschließlich 20 % Umsatzsteuer. Die angebotene Handlaufbeleuchtung wird nicht beauftragt; die Leerverrohrung dafür ist jedoch vorzusehen, damit eine spätere Nachrüstung möglich bleibt.",
     "Das Vorhaben wird aus Mitteln des Landes für den Ausbau der Geh- und Radwege mit 40 % der anerkannten Kosten gefördert. Wir ersuchen daher, auf allen Rechnungen die Geschäftszahl 612-3/2023 und die Bezeichnung des Vorhabens anzuführen, da die Abrechnung sonst von der Förderstelle zurückgewiesen wird.",
     "Als Fertigstellungstermin wird der 30.04.2024 vereinbart. Die Widerlager stellt die Firma Grabner Bau GmbH bis spätestens 15.03.2024 her. Ansprechpartner für die Abwicklung ist unser Bauamtsleiter Herbert Maierhofer, Durchwahl 14.",
     "Wir ersuchen um Gegenzeichnung der beiliegenden Zweitschrift und freuen uns auf die Zusammenarbeit."],
    "Mit freundlichen Grüßen\nFür die Gemeinde\nIng. Franz Köberl, Bürgermeister"),
    stempel="EINGELANGT|25. Okt. 2023|Achleitner Metallbau", schrift="serif")

# --- Statische Berechnung (lang, sechs Seiten) -------------------------------
dok(PS + "Statik_Steg_Forstbach_23-087.pdf", "pdf", """
>> Ziviltechnikerbüro Dipl.-Ing. Wolfgang Harrer
>> Ingenieurkonsulent für Bauwesen
>> Schillerplatz 9, 8010 Graz · Tel. 0316 555 718

# Statische Berechnung

| Bauvorhaben | Geh- und Radwegsteg über den Forstbach, Sankt Veit am Forst |
| Bauherr | Gemeinde Sankt Veit am Forst, Hauptplatz 1 |
| Ausführung Stahlbau | Achleitner Metallbau GmbH, Industriestraße 8 |
| Projektnummer | 23-087 |
| Stand | 12.12.2023, Index B |
| Umfang | 6 Seiten Zusammenfassung, Anhang A bis D (EDV-Ausdrucke, 84 Seiten, nicht beigeheftet) |

## 1 Allgemeines
Diese Berechnung behandelt das Tragwerk des Steges vom Widerlager Mühlgasse (Achse 10) bis zum Widerlager Sportplatzweg (Achse 20). Die Widerlager selbst, ihre Gründung und die Flügelmauern sind Gegenstand der Berechnung 23-087-M des Massivbaus und hier nur mit ihren Lagerlasten erfasst.
Index B ersetzt Index A vom 20.11.2023. Geändert wurden die Obergurte (Wanddicke 10 statt 8 mm) und der Abschnitt über das Schwingungsverhalten, nachdem die Gemeinde den schwereren Gehbelag aus GFK-Rosten gewählt hat.

## 2 Grundlagen
EN 1990 und ÖNORM B 1990-1 (Grundlagen der Tragwerksplanung), EN 1991-2 und ÖNORM B 1991-2 (Verkehrslasten auf Fußgängerstegen), EN 1991-1-3 (Schnee), EN 1991-1-4 (Wind), EN 1991-1-5 (Temperatur), EN 1993-1-1, EN 1993-1-8 und EN 1993-2 (Bemessung von Stahlbauten), EN 1090-2 (Ausführung).
Entwurfsplan 23-087-E02 vom 18.08.2023, Vermessung des Geometers vom 03.07.2023, Bodengutachten vom 11.05.2023, Hochwasseranschlaglinie HQ100 laut Wasserrechtsbescheid.

## 3 System
Einfeldträger mit einer Stützweite von 24,60 m. Zwei parallelgurtige Fachwerkträger im Achsabstand von 2,90 m bilden zusammen mit den Querträgern einen Trogquerschnitt; die Obergurte dienen zugleich als Träger des Handlaufs. Systemhöhe der Fachwerke 1,35 m, zwölf Felder zu je 2,05 m, fallende Diagonalen zur Mitte.
Der Steg erhält eine Überhöhung von 85 mm in Feldmitte. Die Konstruktionsunterkante liegt 0,62 m über der Anschlaglinie HQ100 und erfüllt damit das im Bescheid geforderte Freibord von 0,50 m.
===
## 4 Baustoffe und Querschnitte
Baustahl S355J2H für Hohlprofile nach EN 10210, S355J2 für Bleche nach EN 10025-2. Schrauben der Festigkeitsklasse 10.9, planmäßig vorgespannt im Montagestoß. Ausführungsklasse EXC2, Korrosionsschutz durch Feuerverzinkung und Deckbeschichtung, Korrosivitätskategorie C4.

| Bauteil | Querschnitt | Werkstoff |
| Obergurt | RHS 200 x 120 x 10 | S355J2H |
| Untergurt | RHS 200 x 120 x 8 | S355J2H |
| Diagonalen Endfelder | RHS 120 x 80 x 8 | S355J2H |
| Diagonalen übrige Felder | RHS 100 x 60 x 5 | S355J2H |
| Pfosten | RHS 100 x 60 x 5 | S355J2H |
| Querträger | IPE 200 | S355J2 |
| Windverband unten | Rundstahl 20 mm mit Spannschloss | S355J2 |

## 5 Einwirkungen
Eigengewicht der Stahlkonstruktion laut Stückliste 184 kN, entspricht im Mittel 7,5 kN/m. Gehbelag aus GFK-Rosten samt Unterkonstruktion 0,45 kN/m², Geländerfüllung und Handlauf 0,35 kN/m je Seite, Leerverrohrung 0,05 kN/m.

| Einwirkung | Wert | Grundlage |
| Menschengedränge, gleichmäßig verteilt | 5,0 kN/m² | EN 1991-2, 5.3.2.1 |
| Dienstfahrzeug für Räumung und Erhaltung | 2 Achsen, 40 und 20 kN | ÖNORM B 1991-2 |
| Holmlast am Geländer | 1,0 kN/m waagrecht | EN 1991-2, 4.8 |
| Schnee, Seehöhe 342 m, Zone 2 | 1,45 kN/m² | EN 1991-1-3 |
| Wind quer, Geländekategorie II | 1,10 kN/m² auf die Ansichtsfläche | EN 1991-1-4 |
| Temperatur, gleichmäßig | plus 37 K, minus 42 K | EN 1991-1-5 |
| Anprall von Treibgut bei Hochwasser | nicht maßgebend, Freibord vorhanden | Bescheid |

Schnee und Menschengedränge werden nicht überlagert. Das Dienstfahrzeug ist auf ein Gesamtgewicht von 6 t beschränkt; an beiden Zugängen sind Poller vorzusehen, die nur der Bauhof öffnen kann.
===
## 6 Schnittgrößen und Nachweise im Grenzzustand der Tragfähigkeit
Die Schnittgrößen wurden am räumlichen Stabwerk ermittelt (Anhang A). Maßgebend ist die Kombination aus Eigengewicht und Menschengedränge mit Wind als Begleiteinwirkung.

| Bauteil | maßgebende Schnittgröße | Ausnutzung |
| Obergurt Feldmitte | Druck 742 kN, Biegung 9,6 kNm | 0,86 |
| Untergurt Feldmitte | Zug 731 kN | 0,47 |
| Diagonale Endfeld | Druck 318 kN | 0,79 |
| Diagonale drittes Feld | Zug 171 kN | 0,36 |
| Pfosten | Druck 96 kN | 0,41 |
| Querträger IPE 200 | Biegung 31,4 kNm | 0,52 |
| Windverband | Zug 44 kN | 0,39 |

Der Obergurt ist seitlich nur durch die Halbrahmen aus Pfosten und Querträger gehalten. Der Nachweis gegen Ausweichen aus der Trägerebene wurde nach EN 1993-2, Anhang D, mit einer Federsteifigkeit der Halbrahmen von 1.150 kN/m geführt. Mit der ursprünglichen Wanddicke von 8 mm lag die Ausnutzung bei 1,04; deshalb die Erhöhung auf 10 mm in Index B.

## 7 Anschlüsse
Sämtliche Fachwerkknoten sind als unversteifte Hohlprofilknoten mit umlaufenden Kehlnähten a = 5 mm bzw. in den Endfeldern mit HV-Nähten ausgeführt. Die Knotentragfähigkeit nach EN 1993-1-8, Abschnitt 7, ist in Anhang B für jeden Knotentyp nachgewiesen; die höchste Ausnutzung beträgt 0,91 am Knoten K2 (Enddiagonale an Untergurt).
Der Montagestoß in Feldmitte wird als Stirnplattenstoß mit je acht Schrauben M24-10.9 an Ober- und Untergurt ausgebildet. Auf Wunsch des Stahlbauers darf der Steg auch in einem Stück gefertigt und transportiert werden; der Stoß entfällt dann ersatzlos, die Stumpfnähte der Gurte sind in diesem Fall zu 100 % mit Ultraschall zu prüfen.
===
## 8 Grenzzustand der Gebrauchstauglichkeit: Verformungen
Durchbiegung in Feldmitte aus ständigen Lasten 61 mm, aus Menschengedränge 38 mm. Die Überhöhung von 85 mm gleicht die ständigen Lasten und ein Viertel der Verkehrslast aus. Die Durchbiegung aus Verkehr entspricht l/647 und liegt unter dem vereinbarten Grenzwert von l/400.
Waagrechte Verformung des Obergurtes unter Holmlast 9 mm, zulässig h/100 = 12 mm.

## 9 Schwingungsverhalten
Fußgänger regen ein Tragwerk mit einer Schrittfrequenz zwischen 1,6 und 2,4 Hz an. Liegt eine Eigenfrequenz in diesem Band, sind die Beschleunigungen nachzuweisen.

| Eigenform | Frequenz mit leichtem Belag (Index A) | Frequenz mit GFK-Belag (Index B) |
| 1. lotrechte Biegung | 2,61 Hz | 2,18 Hz |
| 1. Torsion | 4,90 Hz | 4,35 Hz |
| 1. waagrechte Biegung | 3,72 Hz | 3,40 Hz |

Mit dem schwereren Belag fällt die erste lotrechte Eigenfrequenz in das kritische Band. Die rechnerische Beschleunigung bei einem Fußgängerstrom von 0,5 Personen je m² beträgt ohne Zusatzmaßnahmen 1,36 m/s² und überschreitet den Komfortwert von 0,70 m/s² (Komfortklasse CL2) deutlich.
!! Es ist daher in Feldmitte ein Schwingungstilger mit einer schwingenden Masse von 450 kg vorzusehen, abgestimmt auf 2,10 Hz.
Der Tilger wird zwischen den Querträgern Q6 und Q7 unter dem Belag eingehängt und ist über eine verschraubte Klappe im Belag zugänglich. Mit Tilger sinkt die rechnerische Beschleunigung auf 0,48 m/s². Die Abstimmung erfolgt nach der Montage durch eine Messung am fertigen Tragwerk; die Kosten des Tilgers samt Messung (Richtwert 8.600,00 EUR netto) sind im Angebot des Stahlbauers nicht enthalten und von der Gemeinde gesondert zu beauftragen.
Waagrechte Anregung (Lock-in): Die waagrechte Eigenfrequenz von 3,40 Hz liegt weit über dem kritischen Wert von 1,2 Hz, ein Nachweis entfällt.
===
## 10 Lager und Lasten auf die Widerlager
Festes Lager am Widerlager Mühlgasse (Achse 10), längsbewegliches Lager am Widerlager Sportplatzweg (Achse 20). Bewehrte Elastomerlager 200 x 250 x 41 mm, je Hauptträger eines, am festen Lager mit Festhaltekonstruktion aus Knaggen.

| Lastfall | Achse 10 je Lager | Achse 20 je Lager |
| ständige Lasten, lotrecht | 78 kN | 78 kN |
| Verkehr, lotrecht | 89 kN | 89 kN |
| Wind, waagrecht quer | 17 kN | 17 kN |
| Bremsen und Temperatur, waagrecht längs | 31 kN | 4 kN (Lagerreibung) |
| abhebend (Wind von unten, Hochwasser) | keine | keine |

Dehnweg am beweglichen Lager aus Temperatur plus 11 mm und minus 13 mm. Die Fuge am Widerlager Sportplatzweg ist mit 40 mm bei plus 10 °C einzustellen. Der Übergang erhält ein Schleppblech aus Tränenblech 8 mm.
Die Ankerplatten werden in Aussparungen 300 x 350 x 150 mm gesetzt und mit schwindfreiem Vergussmörtel der Festigkeitsklasse C50/60 untergossen. Belastung der Lager frühestens drei Tage nach dem Verguss.

## 11 Geländer
Pfosten aus Flachstahl 60 x 12 mm im Abstand von höchstens 1,37 m, an die Obergurte geschweißt. Füllstäbe Rundstahl 14 mm, lichter Abstand 110 mm. Holmlast 1,0 kN/m in 1,20 m Höhe: Biegespannung im Pfostenfuß 214 N/mm², Ausnutzung 0,66. Der Handlauf aus Edelstahlrohr 48,3 x 2,6 mm ist nicht tragend angesetzt.
===
## 12 Transport- und Montagezustand
Bei Fertigung in einem Stück beträgt das Einhubgewicht samt Geländer, jedoch ohne Belag, 19,6 t. Anschlagpunkte an den Obergurtknoten der Felder 3 und 10, Gehänge mit vier Strängen und Traverse, Neigungswinkel der Stränge höchstens 30 Grad zur Lotrechten. Für diesen Zustand sind die Obergurte mit einer Ausnutzung von 0,58 nachgewiesen.
Während des Transports ist der Steg an den späteren Lagerpunkten und zusätzlich in den Drittelspunkten zu unterstützen. Die Rundstäbe des Windverbandes sind vor dem Transport handfest zu spannen und nach dem Absetzen auf die Lager nachzuspannen.

## 13 Auflagen für die Ausführung
1. Schweißarbeiten nur durch Schweißer mit gültiger Prüfung nach EN ISO 9606-1, Schweißaufsicht nach EN 1090-2.
2. Stumpfnähte der Gurte: Ultraschallprüfung im Umfang von 100 %, Kehlnähte der Knoten: Sichtprüfung 100 % und Magnetpulverprüfung an 10 % der Nahtlänge.
3. Entlüftungs- und Ablaufbohrungen für die Verzinkung laut Detail D7, nach dem Verzinken nicht verschließen.
4. Vor dem Einhub sind die Höhen der Lagersockel einzumessen und dem Unterzeichneten mitzuteilen. Abweichungen über 10 mm sind durch Futterbleche auszugleichen.
5. Der Schwingungstilger laut Abschnitt 9 ist vor der Verkehrsfreigabe einzubauen und abzustimmen.

## 14 Zusammenfassung
Die Tragsicherheit und die Gebrauchstauglichkeit des Steges sind unter den genannten Auflagen nachgewiesen. Die Werkstattzeichnungen sind dem Unterzeichneten vor Fertigungsbeginn zur Durchsicht vorzulegen.

Graz, am 12.12.2023
Dipl.-Ing. Wolfgang Harrer
staatlich befugter und beeideter Ziviltechniker
""", fusszeile="ZT Harrer · Projekt 23-087 · Statische Berechnung Steg Forstbach · Index B", titel="Statische Berechnung 23-087")

dok(PS + "scan_0412.pdf", "scan", """
>> Werkstoffprüfung Steirerland GmbH
>> Akkreditierte Prüfstelle für zerstörungsfreie Prüfung
>> Hüttenweg 14, 8700 Hinterstuben · Tel. 03842 555 61

# Prüfbericht ZfP-24-0196

| Auftraggeber | Achleitner Metallbau GmbH, Ing. Thomas Wurzinger |
| Prüfgegenstand | Fußgängersteg Forstbach, Hauptträger HT1 und HT2 |
| Prüfort | Werk Industriestraße 8, Halle 2 |
| Prüfdatum | 14.02.2024 |
| Prüfer | Ing. Rudolf Seebacher, UT 2 und MT 2 nach EN ISO 9712 |
| Prüfumfang | Ultraschallprüfung der Stumpfnähte an Ober- und Untergurt zu 100 %, Magnetpulverprüfung der Knotennähte zu 10 % |

## Ultraschallprüfung der Stumpfnähte
Prüfung nach EN ISO 17640, Prüfklasse B, Bewertung nach EN ISO 11666, Zulässigkeitsgrenze 2. Gerät USM 36, Winkelprüfköpfe 60 und 70 Grad, 4 MHz. Oberfläche metallisch blank geschliffen.

| Naht | Lage | Ergebnis |
| S1 | Obergurt HT1, Feld 6/7 | ohne Befund |
| S2 | Untergurt HT1, Feld 6/7 | Anzeige 14 mm lang in 5 mm Tiefe, nicht zulässig |
| S3 | Obergurt HT2, Feld 6/7 | ohne Befund |
| S4 | Untergurt HT2, Feld 6/7 | Anzeige 9 mm lang, Wurzelbereich, nicht zulässig |
| S5 bis S8 | Gurte an den Endfeldern | ohne Befund |

Die Nähte S2 und S4 am Untergurt wurden am 15.02.2024 ausgefugt, neu geschweißt (Schweißer Nr. 07, Verfahren 135) und am 16.02.2024 nachgeprüft. Die Nachprüfung ergab an beiden Nähten keinen Befund.

## Magnetpulverprüfung der Knotennähte
Prüfung nach EN ISO 17638, Bewertung nach EN ISO 23278, Zulässigkeitsgrenze 2X. Geprüft wurden die Knoten K1, K2, K7 und K12 an beiden Hauptträgern, zusammen 11,4 m Nahtlänge. Keine linearen Anzeigen.

## Beurteilung
Nach der Ausbesserung entsprechen alle geprüften Nähte der Bewertungsgruppe B nach EN ISO 5817. Die Bauteile sind zur Verzinkung freigegeben.

Hinterstuben, 16.02.2024
Ing. Rudolf Seebacher
""", stempel="GEPRÜFT|Schweißaufsicht|Wurzinger 19.02.24", nn=True)

dok(PS + "Montageanweisung_Einhub.docx", "docx", """
# Montageanweisung für den Einhub

| Projekt | P-2023-041, Steg über den Forstbach |
| Verfasserin | Dipl.-Ing. Katrin Lesjak |
| Stand | 08.04.2024 |
| Verteiler | A. Gschier, E. Hodžić, Th. Wurzinger, Kranverleih Hödl, Bauamt, Polizeiinspektion |

## Termin
Dienstag, 16.04.2024. Ausweichtermin bei Wind über 9 m/s oder Gewitter: Donnerstag, 18.04.2024. Die Entscheidung fällt am Vortag um 15 Uhr nach dem Wetterbericht, Katrin Lesjak verständigt alle Beteiligten telefonisch.

## Ablauf
| Uhrzeit | Tätigkeit | Verantwortlich |
| 04:30 | Abfahrt des Sondertransportes im Werk mit Begleitfahrzeug, Route über die Umfahrung und die L 304 | Spedition, A. Gschier |
| 05:15 | Autokran 200 t trifft ein und rüstet am Parkplatz Sportplatzweg auf, Ballast 60 t | Kranverleih Hödl |
| 06:00 | Beginn der Sperre der L 304 zwischen Mühlgasse und Abzweigung Sportplatz, Umleitung über die Gemeindestraße Auwinkel | Bauhof, Polizei |
| 06:30 | Tieflader steht in der gesperrten Fahrbahn, Anschlagen an den vier Punkten laut Statik | A. Gschier |
| 07:15 | Einhub, Ausladung 18 m, Last am Haken 19,6 t zuzüglich 1,1 t Gehänge und Traverse | Kranführer, Einweiser |
| 08:00 | Absetzen auf die Elastomerlager, Kontrolle der Fuge am Lager Sportplatzweg (Sollmaß 40 mm) | K. Lesjak |
| 09:30 | Ausrichten, Futterbleche, Knaggen am festen Lager heften | Monteure |
| 11:00 | Tieflader und Begleitfahrzeug räumen die Fahrbahn | Spedition |
| 12:00 | Ende der Sperre, Abbau der Umleitungstafeln | Bauhof |

## Mannschaft
Anton Gschier (Montageleiter und Einweiser), Kevin Draxler, Matthias Ornig, Lukas Ferstl. Schweißarbeiten an den Knaggen: Kevin Draxler. Alle tragen Helm, Warnweste und Sicherheitsschuhe, am Bachufer zusätzlich Rettungsweste.

## Besonderes
Die Freileitung der Energie Murfeld auf der Seite Mühlgasse wird am 16.04. von 05:30 bis 12:00 Uhr abgeschaltet; die Bestätigung liegt vor. Der Kran darf trotzdem nicht über die Leitungstrasse schwenken.
Der Vergussmörtel wird erst am 17.04. eingebracht. Bis zum 20.04. darf niemand den Steg betreten; die Zugänge bleiben mit Bauzaun verschlossen.
Der Gehbelag und der Schwingungstilger folgen in der KW 17.

## Telefonnummern
Katrin Lesjak 0664 555 2401, Anton Gschier 0664 555 2417, Disposition Kranverleih Hödl 03453 555 733, Bauhof 03453 555 26.
""", autor="K. Lesjak", kopfzeile="Achleitner Metallbau GmbH · Projekt P-2023-041")

dok(PS + "Abnahmeprotokoll_Steg_2024-05-07.pdf", "scan", "\n".join(KOPF_AM + [
    "", "# Niederschrift über die förmliche Übernahme", "",
    "| Bauvorhaben | Fußgängersteg über den Forstbach, GZ 612-3/2023 |",
    "| Auftraggeberin | Gemeinde Sankt Veit am Forst |",
    "| Auftragnehmerin | Achleitner Metallbau GmbH, P-2023-041 |",
    "| Tag der Übernahme | 07.05.2024, 9:00 bis 10:40 Uhr |",
    "| Anwesend | Bgm. Ing. Franz Köberl, Herbert Maierhofer (Bauamt), Dipl.-Ing. Wolfgang Harrer (Statik), Dipl.-Ing. Katrin Lesjak, Anton Gschier |",
    "",
    "## Feststellungen",
    "Die Leistung wurde gemeinsam begangen. Sie entspricht dem Auftrag vom 23.10.2023. Die Messung des Schwingungsverhaltens durch das Büro Harrer am 02.05.2024 ergab nach Abstimmung des Tilgers eine Beschleunigung von 0,44 m/s² und liegt damit unter dem Komfortwert.",
    "Die Schichtdickenmessung der Beschichtung (48 Messpunkte) ergab im Mittel 212 µm, kleinster Einzelwert 171 µm, gefordert 160 µm.",
    "",
    "## Mängel und Restleistungen",
    "| Nr. | Mangel | Frist |",
    "| 1 | Beschichtung am Obergurt flussabwärts auf etwa 30 cm durch das Gehänge beschädigt, auszubessern | 24.05.2024 |",
    "| 2 | Zwei Befestigungsklammern der GFK-Roste beim Widerlager Mühlgasse fehlen | 24.05.2024 |",
    "| 3 | Schleppblech am Lager Sportplatzweg klappert beim Befahren mit dem Rad, Gummiauflage nachrüsten | 24.05.2024 |",
    "| 4 | Typenschild mit Baujahr und Tragkraft (Dienstfahrzeug 6 t) noch nicht montiert | 24.05.2024 |",
    "",
    "Die Mängel sind geringfügig und hindern den Gebrauch nicht. Die Leistung gilt mit heutigem Tag als übernommen. Die Gewährleistungsfrist beträgt fünf Jahre und endet am 07.05.2029. Vom Schlussrechnungsbetrag wird ein Haftrücklass von 3 % einbehalten.",
    "Der Steg wird am 08.05.2024 für den Verkehr freigegeben.",
    "",
    "Für die Auftraggeberin: Köberl e.h., Maierhofer e.h.",
    "Für die Auftragnehmerin: Lesjak e.h.",
]), stempel="Gemeinde|Sankt Veit am Forst|Bauamt", stempel_pos=(0.55, 0.86))

dok(PS + "mail_koeberl_eroeffnung.txt", "txt", """
Von: Franz Köberl <buergermeister@sankt-veit-forst.example>
An: Katrin Lesjak <k.lesjak@achleitner-metallbau.example>
Cc: Gerhard Achleitner; Herbert Maierhofer
Gesendet: Montag, 13. Mai 2024 08:12
Betreff: Eröffnung Steg am Pfingstsamstag

Liebe Frau Lesjak,

nochmals herzlichen Dank für die saubere Arbeit, die Leute gehen schon fleißig drüber und ich
höre nur Gutes. Sogar der Altbürgermeister, der immer gegen das Projekt war, hat mir am Sonntag
nach der Messe gratuliert.

Die offizielle Eröffnung mit Segnung durch Pfarrer Lackenbauer haben wir jetzt fixiert:
Samstag, 18. Mai 2024, 10:30 Uhr, Treffpunkt auf der Seite Sportplatzweg. Die Marktmusik
spielt, der Landesrat hat zugesagt, und der Kindergarten singt ein Lied. Das Band schneiden
wir gemeinsam durch, also bitte Herrn Achleitner unbedingt mitbringen.

Um die Getränke und die Brötchen kümmert sich die Freiwillige Feuerwehr, die stellt auch die
Bierbänke auf. Der Sportverein macht die Würstel. Sie brauchen also nichts mitzunehmen außer
guter Laune. Wenn Ihre Monteure kommen wollen, sind sie herzlich eingeladen, ich würde sie
gern namentlich erwähnen. Schicken Sie mir bitte bis Mittwoch die Namen.

Eine Bitte hätte ich noch: Könnten Sie mir für die Ansprache drei, vier Zahlen
zusammenschreiben? Gewicht, Länge, wie viele Stunden in der Werkstatt, solche Sachen.
Das mögen die Leute.

Bei Schlechtwetter gehen wir danach in den Turnsaal der Volksschule.

Schöne Grüße
Franz Köberl
""")

dok(PS + "IMG_2188.jpg", "foto", """
!! Steg Forstbach - Lagersockel eingemessen 11.4.
!! A. Gschier

| Lager | Soll (m ü. A.) | Ist | Abw. |
| Achse 10 links | 341,820 | 341,814 | - 6 mm |
| Achse 10 rechts | 341,820 | 341,823 | + 3 mm |
| Achse 20 links | 341,905 | 341,889 | - 16 mm |
| Achse 20 rechts | 341,905 | 341,902 | - 3 mm |

Achse 20 links zu tief!
Futterblech 15 mm mitnehmen (verzinkt, 220 x 270).
Harrer angerufen 11.4. 14:20 - passt so, schriftlich kommt nach.
Aussparungen sauber, bei A10 rechts steht Wasser drin -> Baumeister soll auspumpen vor Verguss.
Spannweite Sockelmitte bis Sockelmitte nachgemessen: 24,596 m, ok.
""", nn=True, pt=13.0)

dok(PS + "Tabelle1.xlsx", "xlsx", blaetter=[("Nachkalkulation", [
    ["Nachkalkulation P-2023-041 Steg Forstbach", None, None, None],
    ["Stand 28.06.2024, P. Kaltenegger / K. Lesjak", None, None, None],
    [],
    ["Kostenart", "Kalkuliert EUR", "Ist EUR", "Abweichung EUR"],
    ["Material Stahl (Stahlhandel Murtal)", 31200.00, 33480.00, 2280.00],
    ["Verzinkung und Beschichtung (Verzinkerei Obersteier)", 17900.00, 17460.00, -440.00],
    ["GFK-Roste", 12300.00, 12300.00, 0.00],
    ["Edelstahl Handlauf", 3900.00, 4150.00, 250.00],
    ["Lager, Mörtel, Kleinmaterial", 3800.00, 3615.00, -185.00],
    ["Fertigungsstunden Werkstatt (kalk. 980 h, Ist 1.064 h zu 58,00)", 56840.00, 61712.00, 4872.00],
    ["Montagestunden (kalk. 210 h, Ist 196 h zu 64,00)", 13440.00, 12544.00, -896.00],
    ["Planung und Arbeitsvorbereitung", 8200.00, 8900.00, 700.00],
    ["Transport und Kran (Kranverleih Hödl, Spedition)", 12600.00, 12950.00, 350.00],
    ["Prüfungen (Ultraschall, Schichtdicke)", 1400.00, 2260.00, 860.00],
    ["Summe Herstellkosten", 161580.00, 169371.00, 7791.00],
    [],
    ["Erlös laut Auftrag netto", NETTO_STEG, NETTO_STEG, 0.00],
    ["Erlös Zusatzauftrag Tilger", 0.00, 8600.00, 8600.00],
    ["Ergebnis vor Verwaltungsgemeinkosten", round(NETTO_STEG - 161580.00, 2), round(NETTO_STEG + 8600.00 - 169371.00, 2), None],
    [],
    ["Anmerkung", "Mehrstunden Werkstatt: Nacharbeit zweier Nähte und Umbau der Vorrichtung. Beim nächsten Fachwerk Vorrichtung gleich für die volle Länge bauen."],
])], nn=True, autor="P. Kaltenegger")

dok(PS + "Zusatzauftrag_Schwingungstilger.pdf", "pdf", rechnung(
    AM, "AN-2024-012", "19.01.2024", [
        ("Schwingungstilger, schwingende Masse 450 kg, mit Federpaket und Dämpferelement, feuerverzinktes Gehäuse", 1, "Stk", 5900.00),
        ("Aufhängung zwischen den Querträgern Q6 und Q7, Revisionsklappe im Belag", 1, "pausch.", 1500.00),
        ("Abstimmung am fertigen Tragwerk und Messbericht durch das Ziviltechnikerbüro", 1, "pausch.", 1200.00),
    ], empf=GEMEINDE, nummer_wort="Angebotsnummer", betreff="Zusatzangebot AN-2024-012 zum Auftrag GZ 612-3/2023",
    vortext="Sehr geehrter Herr Maierhofer, wie am 16.01.2024 telefonisch besprochen, verlangt die Statik in der Fassung Index B wegen des gewählten Gehbelages eine Zusatzmaßnahme, die in unserem Hauptangebot nicht enthalten war. Wir bieten sie wie folgt an:",
    schluss=["Der Einbau erfolgt gemeinsam mit dem Gehbelag und verlängert die Bauzeit nicht.",
             "Wir ersuchen um schriftliche Beauftragung bis 02.02.2024, da die Lieferzeit des Herstellers zehn Wochen beträgt.",
             "", "Mit freundlichen Grüßen", "Dipl.-Ing. Katrin Lesjak"]), fusszeile=FUSS_AM)

# ===========================================================================
# P-2024-007  Raiffbau Wohnen GmbH: Wohnanlage Sonnleiten
# ===========================================================================
RAIFFBAU = ["Raiffbau Wohnen GmbH", "z. Hd. Herrn Ing. Robert Schantl", "Keplerstraße 112", "8020 Graz"]
ABS_RAIFFBAU = absender("Raiffbau Wohnen GmbH", "Gemeinnütziger Wohnbau · Projektentwicklung", "Keplerstraße 112, 8020 Graz",
                        "Tel. 0316 555 9100 · technik@raiffbau-wohnen.example",
                        fuss="Raiffbau Wohnen GmbH · FN 934455 w · UID ATU93445566")

POS_SONN = [
    ("Balkongeländer als Rahmenkonstruktion aus Flachstahl, feuerverzinkt und pulverbeschichtet, Höhe 1,05 m, Füllung laut Bemusterung, stirnseitig an der Balkonplatte befestigt; 48 Balkone", 301.2, "m", 298.00),
    ("Stiegengeländer als Stabgeländer mit Handlauf aus Stahlrohr, feuerverzinkt und pulverbeschichtet, vier Stiegenhäuser je drei Geschoße", 86.0, "m", 265.00),
    ("Wandhandlauf Stahlrohr 42,4 mm auf Konsolen, feuerverzinkt und pulverbeschichtet", 86.0, "m", 78.00),
    ("Absturzsicherung vor bodentiefen Fenstern (französische Fenster), Haus D, Breite 1,10 m", 8, "Stk", 340.00),
    ("Werkplanung, Musterelement für die Bemusterung, Dokumentation nach EN 1090", 1, "pausch.", 4800.00),
    ("Montage einschließlich Befestigungsmittel mit Zulassung, Bohrungen und Abdichtung der Dübel", 1, "pausch.", 19600.00),
]
NETTO_SONN = summe(POS_SONN)

dok(PW + "Angebot_AN-2024-019_Sonnleiten.pdf", "pdf", rechnung(
    AM, "AN-2024-019", "05.02.2024", POS_SONN, empf=RAIFFBAU, nummer_wort="Angebotsnummer",
    betreff="Angebot AN-2024-019: Wohnanlage Sonnleiten, Schlosserarbeiten",
    zeilen_kopf=["Bearbeiter: Markus Prettenthaler, Durchwahl 27", "Ihre Ausschreibung vom 15.01.2024, Gewerk 14"],
    vortext="Sehr geehrter Herr Ing. Schantl, wir danken für die Übermittlung der Ausschreibungsunterlagen zum Gewerk 14 (Schlosser) für die vier Häuser A bis D der Wohnanlage Sonnleiten in Sankt Veit am Forst, Sonnleitenweg 2 bis 8, und bieten wie folgt an:",
    schluss=["## Ausführung und Termine",
             "Die Massen sind dem Leistungsverzeichnis entnommen; abgerechnet wird nach Aufmaß je Haus. Das Fassadengerüst wird für die Montage der Balkongeländer bauseits vorgehalten.",
             "Planfreigabe bis Ende März vorausgesetzt, beginnen wir mit der Montage in der KW 20 und stellen je Haus in zwei Wochen fertig.",
             "Zahlungsplan: Abschlagsrechnungen je fertiggestelltem Haus, Schlussrechnung nach Übernahme. Bei Zahlung binnen 14 Tagen gewähren wir 3 % Skonto.",
             "Alternativ bieten wir die Füllung der Balkongeländer aus Verbundsicherheitsglas mit matter Folie an; der Mehrpreis beträgt 96,00 EUR je Laufmeter.",
             "", *ANGEBOT_SCHLUSS, "",
             "Mit freundlichen Grüßen", "Markus Prettenthaler, Projektleitung Geländer und Fassaden"]), fusszeile=FUSS_AM)

dok(PW + "Auftragsbestaetigung_AB-2024-007.pdf", "pdf", brief(
    AM, RAIFFBAU, "Sankt Veit am Forst, 26.02.2024",
    "Auftragsbestätigung AB-2024-007: Wohnanlage Sonnleiten, Gewerk 14 Schlosser",
    ["Sehr geehrter Herr Ing. Schantl,",
     "wir bedanken uns für Ihr Auftragsschreiben vom 21.02.2024, Bestellnummer RW-SO-14/2024, und bestätigen den Auftrag auf Grundlage unseres Angebotes AN-2024-019 vom 05.02.2024 und des Vergabegespräches vom 16.02.2024.",
     f"Die Auftragssumme beträgt nach Abzug des vereinbarten Nachlasses von 2,5 % nunmehr {eur(round(NETTO_SONN * 0.975, 2))} EUR netto (Angebotssumme {eur(NETTO_SONN)} EUR). Die Einheitspreise sind Festpreise bis zum 31.12.2024.",
     "Wir halten folgende Punkte aus dem Vergabegespräch fest, die vom Angebot abweichen: Erstens wird die Füllung der Balkongeländer erst bei der Bemusterung festgelegt; der Mehrpreis für Glas bleibt wie angeboten. Zweitens stellen Sie uns bei Haus D eine abschließbare Lagerfläche von rund 40 m² zur Verfügung. Drittens bleibt das Fassadengerüst je Haus bis zum Abschluss unserer Montage stehen; Stehzeiten des Gerüstes, die wir nicht zu vertreten haben, gehen nicht zu unseren Lasten.",
     "Montageleiter auf der Baustelle ist unser Obermonteur Anton Gschier, sein Vertreter Kevin Draxler. Die Werkpläne für Haus A und B übermitteln wir bis 15.03.2024 zur Freigabe, jene für Haus C und D bis 22.03.2024.",
     "Die Besonderen Vertragsbedingungen Ihres Hauses haben wir zur Kenntnis genommen. Zu Punkt 9.3 (pauschale Beteiligung an den Kosten der Bauendreinigung) ersuchen wir um Abrechnung nach tatsächlichem Aufwand, wie am 16.02. zugesagt."],
    "Mit freundlichen Grüßen\nMarkus Prettenthaler\nProjektleitung\n\nMag. Sabine Achleitner-Roth\nProkuristin"), fusszeile=FUSS_AM)

# --- Auftragsschreiben mit Besonderen Vertragsbedingungen (lang) --------------
dok(PW + "Auftragsschreiben_RW-SO-14-2024.pdf", "pdf", "\n".join(ABS_RAIFFBAU["kopf"] + [""] + EMPF + [
    "", ">> Graz, 21.02.2024", ">> Bestellnummer: RW-SO-14/2024", ">> Kostenstelle: 2231 Sonnleiten",
    "", "# Auftragsschreiben Gewerk 14: Schlosserarbeiten", "",
    "Sehr geehrte Damen und Herren,",
    "auf Grundlage Ihres Angebotes AN-2024-019 vom 05.02.2024 und der Niederschrift über das Vergabegespräch vom 16.02.2024 beauftragen wir Sie mit den Schlosserarbeiten für unser Bauvorhaben Wohnanlage Sonnleiten, Sonnleitenweg 2 bis 8, 8472 Sankt Veit am Forst, Häuser A bis D mit zusammen 48 Wohnungen.",
    "",
    "## 1 Vertragsgrundlagen",
    "Als Vertragsbestandteile gelten in der nachstehenden Reihenfolge:",
    "a) dieses Auftragsschreiben mit den Besonderen Vertragsbedingungen der Raiffbau Wohnen GmbH (BVB, Fassung 2023),",
    "b) die Niederschrift über das Vergabegespräch vom 16.02.2024,",
    "c) das Leistungsverzeichnis Gewerk 14 mit den Plänen des Architekturbüros Weixelbaum, Stand 08.01.2024,",
    "d) die Baubewilligung samt Auflagen, die Auflagen der Wohnbauförderung des Landes,",
    "e) die ÖNORM B 2110 und die einschlägigen technischen Normen, jeweils in der am Tag der Angebotslegung geltenden Fassung,",
    "f) Ihr Angebot, soweit es den vorgenannten Unterlagen nicht widerspricht.",
    "Allgemeine Geschäftsbedingungen des Auftragnehmers (AN) werden nicht Vertragsinhalt, auch wenn ihnen der Auftraggeber (AG) nicht ausdrücklich widerspricht.",
    "",
    "## 2 Vertreter der Vertragspartner",
    "Der AG wird auf der Baustelle durch die Örtliche Bauaufsicht (ÖBA), Baumanagement Pusterhofer, Herrn Bmstr. Karl Pusterhofer, vertreten. Die ÖBA ist nicht befugt, Zusatzleistungen zu beauftragen, deren Wert im Einzelfall 2.000,00 EUR netto übersteigt; solche Aufträge erteilt ausschließlich die technische Abteilung des AG schriftlich.",
    "Der AN nennt vor Arbeitsbeginn einen bevollmächtigten Vertreter, der der deutschen Sprache mächtig und während der Arbeiten auf der Baustelle erreichbar ist.",
    "===",
    "## 3 Preise",
    "Die Einheitspreise sind Festpreise bis zum 31.12.2024. Sie enthalten sämtliche Nebenleistungen, insbesondere Werk- und Montageplanung, Bemusterung, An- und Abfahrten, Hebezeuge, Kleingerüste bis 3,50 m Arbeitshöhe, das Einmessen, den Schutz der eigenen Leistung bis zur Übernahme sowie die Dokumentation.",
    "Auf sämtliche Einheitspreise wird der im Vergabegespräch vereinbarte Nachlass von 2,5 % gewährt. Der Nachlass gilt auch für Zusatzleistungen und Regiearbeiten.",
    "Regiearbeiten werden nur vergütet, wenn sie von der ÖBA vor Beginn angeordnet und die Regiescheine binnen drei Werktagen zur Bestätigung vorgelegt wurden. Regiestundensatz Facharbeiter 62,00 EUR, Helfer 48,00 EUR, jeweils netto vor Nachlass.",
    "",
    "## 4 Termine",
    "| Leistung | Termin |",
    "| Vorlage der Werkpläne Haus A und B | 15.03.2024 |",
    "| Vorlage der Werkpläne Haus C und D | 22.03.2024 |",
    "| Bemusterung mit Musterelement | bis 22.03.2024 |",
    "| Montagebeginn | KW 20/2024 |",
    "| Fertigstellung Haus A und B | 05.07.2024 |",
    "| Fertigstellung Haus C und D (Gesamtfertigstellung) | 26.07.2024 |",
    "Die Termine für die Fertigstellung sind pönalisierte Vertragstermine. Bei Überschreitung beträgt die Vertragsstrafe 0,2 % der Auftragssumme je Werktag, höchstens jedoch 5 % der Auftragssumme. Ein darüber hinausgehender Schaden ist bei grobem Verschulden zu ersetzen.",
    "Behinderungen sind der ÖBA unverzüglich schriftlich anzuzeigen. Unterbleibt die Anzeige, verliert der AN den Anspruch auf Verlängerung der Leistungsfrist, soweit die Behinderung dem AG nicht offenkundig war.",
    "",
    "## 5 Ausführung",
    "Der AN hat die Maße am Bau zu nehmen; Maße aus den Architektenplänen sind nicht verbindlich. Vor Beginn der Fertigung ist je Geländertyp ein Musterelement am Bau zu montieren und von AG, Architekt und ÖBA freigeben zu lassen.",
    "Befestigungen in den Balkonplatten dürfen die thermische Trennung und die Abdichtung nicht beschädigen. Bohrungen sind mit dem Statiker des AG abzustimmen; der Randabstand der Dübel ist nachzuweisen.",
    "Der AN nimmt an den Baubesprechungen teil, die jeden zweiten Dienstag um 9:00 Uhr im Baubüro stattfinden. Die Niederschriften der ÖBA gelten als anerkannt, wenn ihnen nicht binnen fünf Werktagen nach Zugang schriftlich widersprochen wird.",
    "===",
    "## 6 Baustelle",
    "Baustrom und Bauwasser stehen an den Verteilern je Haus unentgeltlich zur Verfügung. Die Benützung des Baukrans ist nach Anmeldung beim Polier der Baumeisterfirma möglich und wird mit 85,00 EUR je angefangener Stunde verrechnet.",
    "Der AN hält seine Arbeitsplätze täglich sauber und entsorgt Verpackungen und Abfälle auf eigene Kosten. Kommt er dem trotz Aufforderung nicht nach, lässt die ÖBA auf seine Kosten räumen.",
    "Arbeitszeit auf der Baustelle Montag bis Freitag 7:00 bis 18:00 Uhr. Arbeiten an Samstagen sind zwei Tage vorher bei der ÖBA anzumelden.",
    "Sämtliche Arbeitnehmer des AN und seiner Subunternehmer müssen vor dem ersten Betreten der Baustelle beim Baustellenkoordinator angemeldet und unterwiesen sein. Subunternehmer bedürfen der schriftlichen Zustimmung des AG.",
    "",
    "## 7 Rechnungslegung und Zahlung",
    "Abschlagsrechnungen können je fertiggestelltem Haus gelegt werden. Jeder Rechnung ist ein von der ÖBA bestätigtes Aufmaß beizulegen. Rechnungen sind ausschließlich elektronisch an rechnung@raiffbau-wohnen.example zu senden und müssen Bestellnummer und Kostenstelle tragen.",
    "Prüffrist für Abschlagsrechnungen 14 Tage, für die Schlussrechnung 30 Tage ab Eingang. Zahlung binnen 30 Tagen nach Ablauf der Prüffrist netto oder binnen 14 Tagen nach Ablauf der Prüffrist abzüglich 3 % Skonto. Der Skontoabzug ist für jede Zahlung gesondert zulässig.",
    "Die Schlussrechnung ist spätestens zwei Monate nach der Übernahme zu legen. Mit der Annahme der Schlusszahlung sind Nachforderungen ausgeschlossen, sofern nicht binnen drei Monaten ein begründeter Vorbehalt erhoben wird.",
    "===",
    "## 8 Sicherstellungen",
    "8.1 Deckungsrücklass: Von jeder Abschlagsrechnung werden 7 % des Rechnungsbetrages einbehalten. Der Deckungsrücklass wird mit der Schlussrechnung abgerechnet.",
    "8.2 Haftrücklass: Vom Betrag der Schlussrechnung einschließlich Umsatzsteuer werden 5 % als Haftrücklass für die Dauer der Gewährleistungsfrist zuzüglich 30 Tagen einbehalten. Der Haftrücklass wird nicht verzinst.",
    "8.3 Der AN ist berechtigt, den Haftrücklass durch eine abstrakte, unwiderrufliche Bankgarantie eines österreichischen Kreditinstitutes abzulösen. Die Garantie muss auf erstes Anfordern zahlbar sein und eine Laufzeit bis 30 Tage nach Ende der Gewährleistungsfrist haben. Der Text ist vorab mit der kaufmännischen Abteilung des AG abzustimmen; Garantien von Versicherungen werden nicht angenommen.",
    "8.4 Eine Erfüllungsgarantie wird bei diesem Auftrag nicht verlangt.",
    "",
    "## 9 Gewährleistung",
    "9.1 Die Gewährleistungsfrist beträgt drei Jahre ab förmlicher Übernahme der Gesamtleistung, für den Korrosionsschutz fünf Jahre.",
    "9.2 Für Mängel, die innerhalb der Frist gerügt werden, verlängert sich die Frist für den betroffenen Teil um die Dauer der Behebung.",
    "9.3 An den Kosten der Bauendreinigung beteiligt sich der AN pauschal mit 0,3 % der Schlussrechnungssumme. (Handschriftlicher Vermerk laut Vergabegespräch: Abrechnung nach Aufwand, höchstens 0,3 %.)",
    "9.4 Der AN übergibt bei der Übernahme eine Pflege- und Wartungsanleitung für Geländer und Handläufe in vierfacher Ausfertigung, die Leistungserklärung nach der Bauproduktenverordnung sowie die Prüfzeugnisse der Befestigungsmittel.",
    "===",
    "## 10 Haftung und Versicherung",
    "10.1 Der AN weist vor Arbeitsbeginn eine Betriebshaftpflichtversicherung mit einer Deckungssumme von mindestens 3 Mio. EUR für Personen- und Sachschäden nach.",
    "10.2 Der AG hat für das Bauvorhaben eine Bauwesenversicherung abgeschlossen. Der AN beteiligt sich an der Prämie mit 0,25 % der Schlussrechnungssumme. Der Selbstbehalt je Schadensfall beträgt 2.500,00 EUR und ist vom Verursacher zu tragen.",
    "10.3 Für Schäden, deren Verursacher nicht festgestellt werden kann (allgemeine Bauschäden), wird von allen auf der Baustelle tätigen Unternehmen ein Anteil im Verhältnis ihrer Auftragssummen einbehalten, höchstens jedoch 0,8 % der jeweiligen Schlussrechnungssumme. Die ÖBA führt darüber eine Liste, in die der AN Einsicht nehmen kann.",
    "",
    "## 11 Übernahme",
    "Die Übernahme erfolgt förmlich und für die Gesamtleistung. Teilübernahmen je Haus finden nur statt, wenn der AG die Wohnungen eines Hauses schon vor der Gesamtfertigstellung an die Mieter übergibt. Die Benützung der Geländer durch andere Gewerke gilt nicht als Übernahme.",
    "",
    "## 12 Schlussbestimmungen",
    "Änderungen dieses Vertrages bedürfen der Schriftform. Gerichtsstand ist Graz. Es gilt österreichisches Recht unter Ausschluss der Verweisungsnormen.",
    "Wir ersuchen, die beiliegende Zweitschrift binnen acht Tagen firmenmäßig gezeichnet an uns zu retournieren.",
    "",
    "Mit freundlichen Grüßen",
    "Raiffbau Wohnen GmbH",
    "Ing. Robert Schantl, Technik · Mag. Doris Kienreich, Geschäftsführung",
]), fusszeile="Raiffbau Wohnen GmbH · Bestellung RW-SO-14/2024 · Wohnanlage Sonnleiten", schrift="serif")

# --- Baubesprechungen Nr. 1 bis 8 (Serie) --------------------------------------
_TEILN_STAMM = "Bmstr. Karl Pusterhofer (ÖBA), Ing. Robert Schantl (Raiffbau), Markus Prettenthaler (Achleitner)"
BESPRECHUNGEN = [
    (1, "12.03.2024", "pdf", {}, _TEILN_STAMM + ", Arch. Dipl.-Ing. Eva Weixelbaum, Anton Gschier (Achleitner)", [
        ("1.1", "Vorstellung der Beteiligten. Achleitner Metallbau hat das Gewerk 14 (Schlosser) erhalten. Ansprechpartner für Technik ist Herr Prettenthaler, auf der Baustelle Herr Gschier.", "alle", "erledigt"),
        ("1.2", "Die Werkpläne für Haus A und B werden bis 15.03. vorgelegt, für Haus C und D bis 22.03. Die Architektin gibt binnen fünf Werktagen frei.", "Achleitner, Arch.", "15.03. / 22.03."),
        ("1.3", "Die Bemusterung der Balkongeländer findet am 21.03. um 14:00 Uhr bei Haus B statt. Achleitner bringt ein Musterelement mit drei Füllungen mit.", "Achleitner", "21.03."),
        ("1.4", "Das Fassadengerüst bleibt je Haus stehen, bis die Balkongeländer montiert sind. Der Gerüstbauer erhält den Terminplan des Schlossers.", "ÖBA", "laufend"),
        ("1.5", "Die Geländer werden stirnseitig an den Balkonplatten befestigt. Der Statiker des Bauherrn übermittelt die Lage der Bewehrungsanschlüsse, damit die Dübel nicht in die thermische Trennung treffen.", "ÖBA, Statiker", "22.03."),
        ("1.6", "Baustrom: Verteiler je Haus im Erdgeschoß. Lagerfläche für den Schlosser bei Haus D, die ÖBA lässt sie bis Ende April einzäunen.", "ÖBA", "30.04."),
    ]),
    (2, "26.03.2024", "pdf", {}, _TEILN_STAMM + ", Arch. Dipl.-Ing. Eva Weixelbaum", [
        ("2.1", "Ergebnis der Bemusterung vom 21.03.: Der Bauherr wählt für die Balkone die Füllung aus Aluminium-Lochblech, Farbton wie Rahmen. Die Glasvariante entfällt aus Kostengründen. Einzelheiten im Bemusterungsprotokoll des Schlossers.", "Raiffbau", "erledigt"),
        ("2.2", "Stiegenhäuser: Der Bauherr entscheidet, dass der Handlauf der Stiegengeländer und der Wandhandlauf aus geschliffenem Edelstahl statt aus beschichtetem Stahlrohr ausgeführt werden, weil die Beschichtung an den Handläufen der Anlage Birkenhof nach zwei Jahren abgegriffen war. Mehrpreis laut Achleitner 14,00 EUR je Laufmeter, vom Bauherrn in der Besprechung angenommen.", "Raiffbau, Achleitner", "erledigt"),
        ("2.3", "Werkpläne Haus A und B sind am 14.03. eingelangt und mit zwei Anmerkungen freigegeben (Höhe der Pfosten an den Eckbalkonen, Entwässerungsschlitz im Fußprofil).", "Arch.", "erledigt"),
        ("2.4", "Die Angaben des Statikers zur Bewehrung liegen vor. Der Randabstand der Dübel muss mindestens 90 mm betragen. Achleitner passt die Konsolen an und legt den Nachweis des Dübelherstellers vor.", "Achleitner", "09.04."),
        ("2.5", "Der Estrichleger meldet, dass in Haus A im zweiten Obergeschoß noch geheizt wird; die Stiegenhäuser sind bis 12.04. nicht begehbar.", "ÖBA", "12.04."),
    ]),
    (3, "09.04.2024", "docx", {}, _TEILN_STAMM + ", Polier Josef Krenn (Grabner Bau)", [
        ("3.1", "Bei Haus A ist die Abdichtung der Balkonplatten an mehreren Stellen undicht (Wasserprobe vom 04.04.). Der Schwarzdecker muss neu abdichten, Dauer etwa drei Wochen.", "ÖBA, Schwarzdecker", "03.05."),
        ("3.2", "Wegen Punkt 3.1 wird die Reihenfolge der Montage geändert: Die Balkongeländer werden zuerst bei Haus B montiert, danach bei Haus A, dann C und D. Montagebeginn Haus B am 13.05. Der vertragliche Fertigstellungstermin für Haus A und B bleibt aufrecht.", "Achleitner, ÖBA", "13.05."),
        ("3.3", "Der Dübelnachweis liegt vor und wurde dem Statiker weitergeleitet. Keine Einwände.", "Achleitner", "erledigt"),
        ("3.4", "Werkpläne Haus C und D freigegeben. Bei Haus D sind die Absturzsicherungen vor den bodentiefen Fenstern um 5 cm höher zu setzen, weil der Fensterbauer den Stock tiefer eingebaut hat.", "Arch., Achleitner", "erledigt"),
        ("3.5", "Polier Krenn ersucht, die Anlieferungen beim Baukran mindestens einen Tag vorher anzumelden. Die Zufahrt über den Sonnleitenweg ist bis 26.04. wegen der Kanalarbeiten nur einspurig.", "alle", "laufend"),
    ]),
    (4, "23.04.2024", "scan", {"stempel": "ÖBA Pusterhofer|Verteiler: alle Gewerke"}, _TEILN_STAMM + ", Anton Gschier (Achleitner)", [
        ("4.1", "Achleitner meldet, dass der Lieferant der Lochbleche den zugesagten Termin um zwei Wochen überschreitet (neuer Liefertermin 10.05.). Die Rahmen für Haus B sind fertig und gehen am 26.04. in die Verzinkerei. Der Montagebeginn 13.05. wird gehalten, die Füllungen werden notfalls am Bau eingesetzt.", "Achleitner", "10.05."),
        ("4.2", "Die ÖBA weist darauf hin, dass ein Lieferverzug des Vorlieferanten den Schlosser nicht von den Vertragsterminen entbindet. Herr Prettenthaler nimmt das zur Kenntnis und verweist auf die geänderte Reihenfolge.", "ÖBA", "Kenntnis"),
        ("4.3", "Die Lagerfläche bei Haus D ist eingezäunt und wird am 29.04. übergeben. Zwei Schlüssel an Herrn Gschier.", "ÖBA", "29.04."),
        ("4.4", "Der Elektriker benötigt in den Stiegenhäusern die Lage der Geländerpfosten, damit die Bodenauslässe der Fluchtwegbeleuchtung nicht verdeckt werden. Achleitner schickt die Werkpläne direkt.", "Achleitner", "26.04."),
        ("4.5", "Unterweisung der Monteure des Schlossers durch den Baustellenkoordinator am 13.05. um 6:45 Uhr im Baubüro.", "Koordinator", "13.05."),
    ]),
    (5, "07.05.2024", "pdf", {}, _TEILN_STAMM + ", Arch. Dipl.-Ing. Eva Weixelbaum, Anton Gschier (Achleitner)", [
        ("5.1", "Das Mustergeländer am Balkon B Top 3 wurde besichtigt und freigegeben. Auflage der Architektin: Der Abstand zwischen der Unterkante des Rahmens und dem fertigen Belag darf höchstens 4 cm betragen (am Muster 6 cm). Achleitner setzt die Konsolen entsprechend tiefer.", "Arch., Achleitner", "13.05."),
        ("5.2", "Die Abdichtung bei Haus A ist erneuert, die zweite Wasserprobe am 06.05. war dicht. Die Plattenleger beginnen am 13.05. mit dem Belag.", "ÖBA", "erledigt"),
        ("5.3", "Lochbleche: Laut Achleitner ist die Lieferung für den 10.05. bestätigt.", "Achleitner", "10.05."),
        ("5.4", "Die Fugen zwischen den Geländerfeldern an den Eckbalkonen sollen einheitlich 20 mm betragen. Die Architektin wünscht, dass die Füllungen im Lochbild durchlaufen; Achleitner prüft das mit dem Lieferanten.", "Achleitner", "21.05."),
        ("5.5", "Der Maler ersucht, die Balkonuntersichten bei Haus B erst nach der Geländermontage zu streichen, um Bohrstaub auf dem frischen Anstrich zu vermeiden. Einverstanden.", "Maler", "Kenntnis"),
    ]),
    (6, "21.05.2024", "docx", {}, _TEILN_STAMM + ", Polier Josef Krenn (Grabner Bau)", [
        ("6.1", "Haus B: Die Balkongeländer im ersten und zweiten Obergeschoß sind montiert, das Erdgeschoß folgt bis 24.05. Die Lochbleche sind vollständig geliefert.", "Achleitner", "24.05."),
        ("6.2", "Haus C: Der Fassadenputz an der Südseite musste wegen Rissen im Unterputz abgeschlagen und erneuert werden. Der Gerüstabbau bei Haus C wird deshalb vom 03.06. auf den 17.06. verschoben. Die Geländermontage bei Haus C kann erst in der KW 26 beginnen. Die ÖBA bestätigt, dass diese Verschiebung nicht dem Schlosser anzulasten ist; der Fertigstellungstermin für Haus C und D verlängert sich um zwei Wochen auf den 09.08.", "ÖBA", "17.06."),
        ("6.3", "Ein Monteur des Schlossers hat in Haus B, Top 7, beim Einbringen eines Geländerfeldes die Fensterbank aus Aluminium zerkratzt. Achleitner meldet den Schaden der eigenen Haftpflichtversicherung; der Fensterbauer legt ein Angebot für den Tausch.", "Achleitner", "04.06."),
        ("6.4", "Durchlaufendes Lochbild an den Eckbalkonen ist laut Lieferant nur mit Sonderzuschnitt möglich, Mehrkosten etwa 1.900,00 EUR für alle Häuser. Der Bauherr verzichtet.", "Raiffbau", "erledigt"),
        ("6.5", "Die Stiegengeländer für Haus B sind in der Fertigung. Montage ab 10.06.", "Achleitner", "10.06."),
    ]),
    (7, "04.06.2024", "scan", {"guete": "schlecht"}, _TEILN_STAMM + ", Anton Gschier (Achleitner)", [
        ("7.1", "In der Nacht von 31.05. auf 01.06. wurden aus der Lagerfläche bei Haus D sechs fertig beschichtete Geländerelemente für Haus A gestohlen; der Bauzaun wurde aufgezwickt. Herr Gschier hat am 01.06. Anzeige bei der Polizeiinspektion erstattet. Achleitner fertigt die Elemente nach, Lieferung in drei Wochen. Die Kostentragung klärt der Bauherr mit der Bauwesenversicherung.", "Achleitner, Raiffbau", "25.06."),
        ("7.2", "Die ÖBA lässt die Lagerfläche ab sofort nachts durch den Wachdienst der Baumeisterfirma mitkontrollieren und einen Bewegungsmelder mit Scheinwerfer anbringen.", "ÖBA", "07.06."),
        ("7.3", "Stiegenhaus Haus B: Der Belag aus Feinsteinzeug auf den Stufen wird erst Ende Juni verlegt. Die Stiegengeländer werden daher auf die Rohstufe montiert, die Pfosten erhalten Distanzhülsen von 15 mm. Die Rosetten werden nach dem Verlegen gesetzt.", "Achleitner, Fliesenleger", "10.06."),
        ("7.4", "Haus A: Die Balkongeländer im Erdgeschoß und im ersten Obergeschoß sind montiert. Das zweite Obergeschoß kann wegen Punkt 7.1 erst nach der Nachlieferung fertiggestellt werden.", "Achleitner", "28.06."),
        ("7.5", "Fensterbank B Top 7: Der Tausch kostet 310,00 EUR netto und wird dem Schlosser von der nächsten Abschlagsrechnung abgezogen. Einverstanden.", "ÖBA", "erledigt"),
    ]),
    (8, "18.06.2024", "pdf", {}, _TEILN_STAMM + ", Arch. Dipl.-Ing. Eva Weixelbaum, Hausverwalterin Ingrid Ofner (Raiffbau)", [
        ("8.1", "Termine für die Übernahme: Haus A und B am 12.07., Haus C und D am 09.08., jeweils 8:00 Uhr, Treffpunkt Baubüro. Die Hausverwaltung nimmt teil.", "alle", "12.07. / 09.08."),
        ("8.2", "Der Bauherr beauftragt das Nachtragsangebot des Schlossers über die Sichtschutzwände zwischen den Doppelbalkonen. Die Elemente werden gemeinsam mit den Geländern von Haus C und D montiert.", "Raiffbau", "erledigt"),
        ("8.3", "Achleitner übergibt bis zur Übernahme die Pflege- und Wartungsanleitung vierfach, die Leistungserklärung und die Prüfzeugnisse der Dübel. Frau Ofner ersucht zusätzlich um eine Liste der verwendeten Farbtöne mit Bezugsquelle für Ausbesserungen.", "Achleitner", "05.07."),
        ("8.4", "Der Gerüstabbau bei Haus C ist am 17.06. erfolgt. Montagebeginn der Balkongeländer am 24.06.", "Achleitner", "24.06."),
        ("8.5", "Die Baubesprechungen finden ab Juli nur mehr nach Bedarf statt. Der Schlosser wird gesondert eingeladen.", "ÖBA", "Kenntnis"),
    ]),
]

_NAECHSTE = {1: "26.03.2024", 2: "09.04.2024", 3: "23.04.2024", 4: "07.05.2024", 5: "21.05.2024",
             6: "04.06.2024", 7: "18.06.2024", 8: "nach Bedarf, gesonderte Einladung"}

for _nr, _datum, _art, _opt, _teiln, _punkte in BESPRECHUNGEN:
    _z = [
        ">> Baumanagement Pusterhofer · Örtliche Bauaufsicht",
        ">> Grazer Straße 40, 8472 Sankt Veit am Forst · Tel. 03453 555 318",
        "",
        f"# Baubesprechung Nr. {_nr}",
        "",
        "| Bauvorhaben | Wohnanlage Sonnleiten, Häuser A bis D, Raiffbau Wohnen GmbH |",
        "| Gewerk | 14 Schlosser (Achleitner Metallbau GmbH, P-2024-007) |",
        f"| Datum, Ort | {_datum}, 9:00 Uhr, Baubüro Sonnleitenweg |",
        f"| Teilnehmer | {_teiln} |",
        "| Verfasser | Bmstr. Karl Pusterhofer |",
        "",
        "Die Niederschrift gilt als anerkannt, wenn ihr nicht binnen fünf Werktagen schriftlich widersprochen wird. Die Punkte sind fortlaufend nummeriert; erledigte Punkte werden in der nächsten Niederschrift nicht mehr angeführt.",
        "",
        "| Pkt. | Inhalt | Zuständig | Termin |",
    ]
    _z += [f"| {n} | {t} | {zu} | {te} |" for n, t, zu, te in _punkte]
    _z += ["", f"Nächste Baubesprechung: {_NAECHSTE[_nr]}" + (", 9:00 Uhr, Baubüro." if _nr < 8 else "."),
           "", "Verteiler: Teilnehmer, Raiffbau Wohnen GmbH (Technik), Architekturbüro Weixelbaum, Baustellenkoordinator.",
           "Pusterhofer e.h."]
    _endung = "docx" if _art == "docx" else "pdf"
    dok(PW + f"Baubesprechung_{_nr:02d}_{_datum[6:]}-{_datum[3:5]}-{_datum[:2]}.{_endung}", _art, "\n".join(_z),
        fusszeile=f"ÖBA Pusterhofer · Wohnanlage Sonnleiten · Baubesprechung Nr. {_nr} vom {_datum}", **_opt)

# --- Bemusterung ---------------------------------------------------------------
dok(PW + "Dokument4.docx", "docx", """
# Protokoll der Bemusterung

| Projekt | P-2024-007, Wohnanlage Sonnleiten |
| Datum, Ort | 21.03.2024, 14:00 bis 15:10 Uhr, Haus B, Balkon Top 3 |
| Anwesend | Ing. Robert Schantl (Raiffbau), Arch. Dipl.-Ing. Eva Weixelbaum, Bmstr. Karl Pusterhofer (ÖBA), Markus Prettenthaler, Elvir Hodžić |
| Verfasser | Markus Prettenthaler |

## Gezeigte Muster
Musterelement 1,50 m breit, Rahmen Flachstahl 50 x 10 mm, feuerverzinkt und pulverbeschichtet, mit drei austauschbaren Füllungen:

| Variante | Balkonfüllung | Mehrpreis je Laufmeter |
| A | Aluminium-Lochblech 3 mm, Lochung Rv 5-8 (Rundloch 5 mm, versetzt, Teilung 8 mm), beschichtet wie Rahmen | im Einheitspreis enthalten |
| B | Aluminium-Lochblech 3 mm, Lochung Qg 10-15 (Quadratloch, gerade Reihen) | 6,50 EUR |
| C | Verbundsicherheitsglas 2 x 6 mm mit matter Folie, in Klemmprofilen | 96,00 EUR |

## Entscheidungen
1. Der Bauherr wählt Variante A. Die Lochung Rv 5-8 hat einen freien Querschnitt von rund 35 % und bietet nach Ansicht aller Anwesenden den besten Sichtschutz im Sitzen bei ausreichender Durchlüftung. Variante C scheidet wegen des Mehrpreises und des Reinigungsaufwandes für die Mieter aus.
2. Farbton für Rahmen und Füllung: RAL 7016 Anthrazitgrau, Feinstruktur matt. Die Architektin wollte ursprünglich DB 703; der Bauherr bleibt beim Farbton der Fenster.
3. Der Handlauf der Balkongeländer bleibt als Flachstahl 50 x 10 mm in Rahmenfarbe. Kein aufgesetzter Handlauf.
4. Die Füllung wird mit verdeckten Edelstahlnieten von der Balkonseite befestigt. Sichtbare Schraubenköpfe an der Straßenseite sind nicht erwünscht.
5. Die Architektin ersucht, die Blechstöße an den Eckbalkonen auf Gehrung zu schneiden. Wird geprüft; Antwort in der nächsten Baubesprechung.

## Offene Punkte
Für die Stiegenhäuser wünscht Herr Ing. Schantl ein Angebot für Handläufe aus Edelstahl. Markus Prettenthaler nennt den Mehrpreis bis zur nächsten Besprechung.
Das Musterelement bleibt bis zur Freigabe des ersten montierten Geländers am Balkon Top 3.

Sankt Veit am Forst, 22.03.2024
M. Prettenthaler
""", nn=True, autor="M. Prettenthaler", kopfzeile="Achleitner Metallbau GmbH")

# --- Aufmaß je Haus (Serie, xlsx) ---------------------------------------------------
AUFMASS = {
    "A": dict(datum="02.07.2024", balkone=[6.38, 6.42, 5.86, 5.84, 6.40, 6.41, 5.85, 5.86, 6.39, 6.40, 5.84, 5.85],
              stiege=21.45, wand=21.60, fenster=0, anm="Sechs Elemente im 2. OG nachgefertigt (Diebstahl), kein Mehraufmaß."),
    "B": dict(datum="02.07.2024", balkone=[6.40, 6.40, 5.85, 5.85, 6.41, 6.39, 5.86, 5.84, 6.40, 6.42, 5.85, 5.86],
              stiege=21.50, wand=21.55, fenster=0, anm="Stiegengeländer auf Rohstufe mit Distanzhülsen 15 mm, Rosetten nachträglich gesetzt."),
    "C": dict(datum="30.07.2024", balkone=[6.95, 6.94, 6.12, 6.10, 6.96, 6.95, 6.11, 6.12, 6.94, 6.96, 6.10, 6.11],
              stiege=22.10, wand=22.25, fenster=0, anm="Haus C hat laut Ausführungsplan breitere Balkone an der Südseite (Achse 1 und 2)."),
    "D": dict(datum="30.07.2024", balkone=[6.40, 6.41, 5.85, 5.85, 6.39, 6.40, 5.86, 5.85, 6.41, 6.40, 5.84, 5.86],
              stiege=21.40, wand=21.50, fenster=8, anm="Absturzsicherungen vor den französischen Fenstern um 5 cm höher gesetzt, siehe Baubesprechung."),
}
for _haus, _a in AUFMASS.items():
    _zeilen = [
        [f"Aufmaß Haus {_haus}, Wohnanlage Sonnleiten, Gewerk 14 Schlosser", None, None, None, None],
        [f"Aufgenommen am {_a['datum']} von A. Gschier (Achleitner) und K. Pusterhofer (ÖBA)", None, None, None, None],
        [],
        ["Pos.", "Bauteil", "Lage", "Menge", "Einheit"],
    ]
    for _i, _l in enumerate(_a["balkone"]):
        _geschoss = ["Erdgeschoß", "1. Obergeschoß", "2. Obergeschoß"][_i // 4]
        _zeilen.append([1, "Balkongeländer mit Lochblechfüllung", f"Top {_haus}{_i + 1:02d}, {_geschoss}", _l, "m"])
    _zeilen.append([None, f"Summe Balkongeländer Haus {_haus}", None, round(sum(_a["balkone"]), 2), "m"])
    _zeilen.append([2, "Stiegengeländer, Handlauf Edelstahl", "Stiegenhaus EG bis 2. OG", _a["stiege"], "m"])
    _zeilen.append([3, "Wandhandlauf Edelstahl", "Stiegenhaus EG bis 2. OG", _a["wand"], "m"])
    if _a["fenster"]:
        _zeilen.append([4, "Absturzsicherung französisches Fenster, Breite 1,10 m", "Giebelseite Ost, 1. und 2. Obergeschoß", _a["fenster"], "Stk"])
    _zeilen += [[], ["Anmerkung", _a["anm"]], ["Bestätigt", "Pusterhofer e.h., Gschier e.h."]]
    dok(PW + f"Aufmass_Haus_{_haus}.xlsx", "xlsx", blaetter=[(f"Haus {_haus}", _zeilen)], autor="A. Gschier")

dok(PW + "Nachtragsangebot_Sichtschutz.pdf", "pdf", rechnung(
    AM, "NA-2024-007-01", "06.06.2024", [
        ("Sichtschutzwand zwischen Doppelbalkonen, Rahmen Flachstahl 50 x 10 mm, Höhe 1,90 m, Tiefe 1,60 m, Füllung Aluminium-Lochblech wie Geländer, feuerverzinkt und pulverbeschichtet", 24, "Stk", 615.00),
        ("Befestigung an Decke und Balkonplatte mit je zwei Konsolen, einschließlich Dübel und Abdichtung", 24, "Stk", 88.00),
        ("Werkplanung und statischer Nachweis der Windlast", 1, "pausch.", 650.00),
    ], empf=RAIFFBAU, nummer_wort="Nachtragsnummer", betreff="Nachtragsangebot NA-2024-007-01: Sichtschutzwände",
    zeilen_kopf=["Zum Auftrag RW-SO-14/2024", "Bearbeiter: Markus Prettenthaler"],
    vortext="Sehr geehrter Herr Ing. Schantl, die Hausverwaltung hat in der Begehung am 28.05.2024 angeregt, die nebeneinander liegenden Balkone der Häuser A bis D durch Trennwände abzuschirmen, da die Mieter erfahrungsgemäß sonst selbst Schilfmatten anbringen. Diese Leistung ist im Hauptauftrag nicht enthalten. Wir bieten sie als Nachtrag an:",
    schluss=["Der vereinbarte Nachlass von 2,5 % ist in den Preisen noch nicht berücksichtigt und wird in der Abrechnung abgezogen.",
             "Bei Beauftragung bis 21.06.2024 montieren wir die Trennwände gemeinsam mit den Geländern der Häuser C und D; bei den Häusern A und B folgt die Montage in der KW 31 von der Hubarbeitsbühne aus, die im Preis enthalten ist.",
             "", "Mit freundlichen Grüßen", "Markus Prettenthaler"]), fusszeile=FUSS_AM)

dok(PW + "scan_0101.pdf", "scan", brief(
    absender("Raiffbau Wohnen GmbH · Hausverwaltung", "Keplerstraße 112, 8020 Graz", "Fax 0316 555 9199"),
    EMPF, "Graz, 13.01.2025", "Mängelrüge Wohnanlage Sonnleiten, Balkongeländer Haus B und Haus C",
    ["Sehr geehrter Herr Prettenthaler,",
     "bei der Winterbegehung am 09.01.2025 haben unser Hausbetreuer und ich an den Balkongeländern Folgendes festgestellt: An den Tops B05, B06, B09 und C02 treten an den unteren Befestigungskonsolen Rostfahnen aus, die bereits über die Stirnseite der Balkonplatten auf den weißen Fassadenputz laufen. Bei Top C02 ist die Verfärbung an der Fassade rund 40 cm lang.",
     "Nach unserer Einschätzung kommt der Rost nicht aus den Geländern selbst, sondern aus den Schraubenköpfen oder den Beilagscheiben an den Konsolen. Bei Top B09 lässt sich eine Mutter mit der Hand drehen.",
     "Die Geländer wurden im Juli bzw. August 2024 übernommen und befinden sich in der Gewährleistung. Wir rügen den Mangel hiermit ausdrücklich und fordern Sie auf, die Ursache festzustellen und den Mangel an allen betroffenen Balkonen bis spätestens 28.02.2025 zu beheben. Die Reinigung bzw. Ausbesserung des Fassadenputzes ist ebenfalls von Ihnen zu veranlassen.",
     "Wir ersuchen um einen Terminvorschlag für eine gemeinsame Besichtigung bis 24.01.2025. Die Mieter sind von uns zu verständigen, bitte geben Sie uns mindestens fünf Werktage Vorlauf.",
     "Vier Lichtbilder folgen per E-Mail."],
    "Mit freundlichen Grüßen\nIngrid Ofner\nHausverwaltung, Objekt 2231"), guete="fax", nn=True)

dok(PW + "Terminplan_Montage.xlsx", "xlsx", blaetter=[("Terminplan", [
    ["Terminplan Schlosser, Wohnanlage Sonnleiten, Stand 22.05.2024 (Index C)", None, None, None, None],
    ["M. Prettenthaler; Änderungen gegenüber Index B gelb", None, None, None, None],
    [],
    ["Haus", "Leistung", "Beginn", "Ende", "Mannschaft"],
    ["B", "Balkongeländer Montage", "KW 20", "KW 21", "Gschier, Draxler, Ornig"],
    ["B", "Stiegengeländer und Wandhandlauf", "KW 24", "KW 24", "Draxler, Ferstl"],
    ["A", "Balkongeländer Montage", "KW 22", "KW 23", "Gschier, Ornig, Leihkraft"],
    ["A", "Stiegengeländer und Wandhandlauf", "KW 25", "KW 25", "Draxler, Ferstl"],
    ["C", "Balkongeländer Montage", "KW 26", "KW 27", "Gschier, Draxler, Ornig"],
    ["C", "Stiegengeländer und Wandhandlauf", "KW 29", "KW 29", "Draxler, Ferstl"],
    ["D", "Balkongeländer Montage und Absturzsicherungen", "KW 28", "KW 29", "Gschier, Ornig, Leihkraft"],
    ["D", "Stiegengeländer und Wandhandlauf", "KW 30", "KW 30", "Draxler, Ferstl"],
    ["A bis D", "Restarbeiten, Rosetten, Ausbesserungen", "KW 31", "KW 31", "Draxler"],
    [],
    ["Fertigung Werk", "Rahmen Haus C in die Verzinkerei", "KW 22", None, "Hodžić"],
    ["Fertigung Werk", "Rahmen Haus D in die Verzinkerei", "KW 24", None, "Hodžić"],
    ["Fertigung Werk", "Pulverbeschichtung Bahnhofstraße, Haus C", "KW 24", "KW 25", "Beschichtung"],
    ["Fertigung Werk", "Pulverbeschichtung Bahnhofstraße, Haus D", "KW 26", "KW 27", "Beschichtung"],
    [],
    ["Hinweis", "Haus C um zwei KW nach hinten gerückt, weil das Gerüst dort erst am 17.06. fällt. Betriebsurlaub der Verzinkerei in KW 32 und 33 beachten."],
])], autor="M. Prettenthaler")

dok(PW + "Bemusterung_Gelaender_Varianten.pptx", "pptx", folien=[
    ("Wohnanlage Sonnleiten: Geländervarianten", ["Unterlage für die Bemusterung am 21.03.2024", "Achleitner Metallbau GmbH, Markus Prettenthaler"]),
    ("Ausgangslage", ["48 Balkone in vier Häusern, Geländerhöhe 1,05 m", "Befestigung stirnseitig, damit die Balkonfläche frei bleibt",
                      "Rahmen aus Flachstahl, feuerverzinkt und pulverbeschichtet", "Offen: Art der Füllung und Farbton"]),
    ("Variante A: Lochblech mit Rundlochung", ["Aluminium 3 mm, Rundloch 5 mm, versetzte Reihen", "Wirkt aus der Entfernung wie eine geschlossene Fläche",
                                             "Unempfindlich, keine Reinigung nötig", "Im angebotenen Einheitspreis enthalten"]),
    ("Variante B: Lochblech mit Quadratlochung", ["Aluminium 3 mm, Quadratloch 10 mm in geraden Reihen", "Mehr Durchsicht, strengeres Bild",
                                                "Mehrpreis 6,50 EUR je Laufmeter, zusammen rund 1.960 EUR"]),
    ("Variante C: Glas", ["Verbundsicherheitsglas 2 x 6 mm mit matter Folie", "Hochwertigste Anmutung, aber Fingerabdrücke und Kalkflecken",
                          "Mehrpreis 96,00 EUR je Laufmeter, zusammen rund 28.900 EUR", "Lieferzeit Glas sechs Wochen ab Naturmaß"]),
    ("Farbtöne zur Auswahl", ["RAL 7016 Anthrazitgrau, wie die Fenster", "DB 703 Eisenglimmer, Vorschlag der Architektin", "RAL 9006 Weißaluminium",
                              "Alle in Feinstruktur matt, Fassadenqualität"]),
    ("Unsere Empfehlung", ["Variante A in RAL 7016", "Bewährt bei den Anlagen Birkenhof und Am Mühlgang", "Entscheidung bitte bis 29.03., damit die Bleche rechtzeitig bestellt werden können"]),
], autor="M. Prettenthaler")

# --- Übernahme mit Mängelliste (lang, Scan, fünf Seiten) ----------------------------------
dok(PW + "Uebernahme_Maengelliste_2024.pdf", "scan", "\n".join([
    ">> Baumanagement Pusterhofer · Örtliche Bauaufsicht",
    ">> Grazer Straße 40, 8472 Sankt Veit am Forst",
    "",
    "# Niederschrift über die Übernahme, Gewerk 14 Schlosser",
    "",
    "| Bauvorhaben | Wohnanlage Sonnleiten, Häuser A bis D |",
    "| Auftraggeber | Raiffbau Wohnen GmbH, Bestellung RW-SO-14/2024 |",
    "| Auftragnehmer | Achleitner Metallbau GmbH |",
    "| Termine | Haus A und B: 12.07.2024, Haus C und D: 09.08.2024 |",
    "| Anwesend | Ing. Robert Schantl, Ingrid Ofner (Hausverwaltung), Bmstr. Karl Pusterhofer, Arch. Dipl.-Ing. Eva Weixelbaum, Markus Prettenthaler, Anton Gschier; am 09.08. zusätzlich Hausbetreuer Mirko Jovanović |",
    "",
    "## Allgemeine Feststellungen",
    "Die Leistung wurde an beiden Terminen wohnungsweise begangen. Alle Balkone waren zugänglich. Die Stiegenhäuser waren gereinigt, die Beläge fertig.",
    "Übergeben wurden: Pflege- und Wartungsanleitung (vierfach), Leistungserklärung nach EN 1090-1, Prüfzeugnisse der Dübel, Liste der Farbtöne mit Bezugsquelle, Schichtdickenprotokoll der Pulverbeschichtung.",
    "Die Höhe der Balkongeländer wurde stichprobenweise an zwölf Balkonen gemessen: 1,05 bis 1,07 m über fertigem Belag. Der Abstand zwischen Rahmen und Belag beträgt höchstens 4 cm. Die Stäbe der Stiegengeländer haben einen lichten Abstand von 11,5 cm.",
    "Die nachstehend angeführten Mängel sind bis zu den jeweils genannten Terminen zu beheben. Die ÖBA kontrolliert die Behebung und zeichnet sie in dieser Liste ab.",
    "",
    "## Einstufung",
    "| Klasse | Bedeutung |",
    "| 1 | wesentlicher Mangel, hindert die Benützung, sofort zu beheben |",
    "| 2 | Mangel, binnen 14 Tagen zu beheben |",
    "| 3 | Schönheitsfehler, binnen vier Wochen zu beheben oder Preisminderung |",
    "===",
    "## Haus A (begangen am 12.07.2024)",
    "| Nr. | Ort | Feststellung | Klasse | Frist |",
    "| A-1 | Top A02, Balkon | Lochblech im linken Feld verbeult (etwa handtellergroß), tauschen | 2 | 26.07. |",
    "| A-2 | Top A04, Balkon | Abdeckkappe an der Konsole fehlt | 3 | 09.08. |",
    "| A-3 | Top A06, Balkon | Beschichtung am Eckpfosten abgeplatzt, etwa 2 cm², ausbessern | 3 | 09.08. |",
    "| A-4 | Top A09 bis A12 | Nachgefertigte Elemente im zweiten Obergeschoß: Farbton im Streiflicht geringfügig glänzender. Bauherr nimmt hin, keine Minderung | 3 | keine |",
    "| A-5 | Stiegenhaus, Erdgeschoß | Wandhandlauf endet 12 cm vor der ersten Stufe, laut Norm bis über die Stufenvorderkante zu führen, verlängern | 2 | 26.07. |",
    "| A-6 | Stiegenhaus, 1. Obergeschoß | Rosette am dritten Pfosten lose | 3 | 26.07. |",
    "| A-7 | Stiegenhaus, 2. Obergeschoß | Silikonfuge an der Wandkonsole verschmiert, reinigen | 3 | 09.08. |",
    "",
    "Haus A gilt vorbehaltlich der Behebung der Mängel A-1 und A-5 als übernommen.",
    "Anmerkung der Hausverwaltung: Bei Top A01 hat der Mieter bereits am Tag des Einzugs einen Blumenkasten mit Schraubzwingen am Rahmen befestigt. Die Hausverwaltung weist die Mieter im Rundschreiben darauf hin, dass Anbauten an den Geländern nur mit den zugelassenen Halterungen erlaubt sind.",
    "===",
    "## Haus B (begangen am 12.07.2024)",
    "| Nr. | Ort | Feststellung | Klasse | Frist |",
    "| B-1 | Top B03, Balkon | Reste der Befestigung des Musterelementes sichtbar (zwei Bohrlöcher in der Stirnseite), verschließen | 3 | 09.08. |",
    "| B-2 | Top B05, Balkon | Geländer lässt sich am freien Ende um etwa 1 cm bewegen, Konsole nachziehen und prüfen | 1 | 15.07. |",
    "| B-3 | Top B07, Balkon | Fensterbank getauscht (siehe Baubesprechung), in Ordnung | - | erledigt |",
    "| B-4 | Top B08, Balkon | Niet an der Füllung fehlt (rechtes Feld, unten) | 3 | 26.07. |",
    "| B-5 | Top B11, Balkon | Kratzer am Handlaufprofil, 15 cm lang, ausbessern | 3 | 09.08. |",
    "| B-6 | Stiegenhaus, alle Geschoße | Rosetten nach dem Verlegen des Belags gesetzt, zwei davon nicht bündig | 3 | 26.07. |",
    "| B-7 | Stiegenhaus, Erdgeschoß | Edelstahlhandlauf mit Kleberesten der Schutzfolie, reinigen | 3 | 26.07. |",
    "",
    "Mangel B-2 ist wesentlich. Herr Gschier hat die Konsole noch während der Begehung nachgezogen; die Mutter war nicht mit dem vorgeschriebenen Drehmoment angezogen. Die ÖBA verlangt, dass an allen Balkonen der Häuser A und B die Anzugsmomente stichprobenweise (jede vierte Konsole) nachgeprüft und dokumentiert werden. Frist 26.07.",
    "Haus B gilt nach Behebung von B-2 als übernommen.",
    "===",
    "## Haus C (begangen am 09.08.2024)",
    "| Nr. | Ort | Feststellung | Klasse | Frist |",
    "| C-1 | Top C01, Balkon | Sichtschutzwand: Abstand zur Decke ungleich (links 2 cm, rechts 4 cm), ausrichten | 3 | 06.09. |",
    "| C-2 | Top C03, Balkon | Dichtmasse an zwei Dübeln fehlt | 2 | 23.08. |",
    "| C-3 | Top C06, Balkon | Lochblech mit Putzspritzern, reinigen (Verursacher: Fassadenfirma, wird weiterverrechnet) | 3 | 23.08. |",
    "| C-4 | Top C09, Balkon | Grat an der Unterkante des Handlaufprofils beim Stoß zur Sichtschutzwand. Der Hausbetreuer hat sich bei der Begehung daran den Handrücken aufgerissen. Verletzungsgefahr, sofort entgraten | 1 | sofort |",
    "| C-5 | Top C10, Balkon | Sichtschutzwand klappert bei Wind, Konsole an der Decke nachziehen | 2 | 23.08. |",
    "| C-6 | Stiegenhaus, 2. Obergeschoß | Stiegengeländer am Austritt: Abstand zur Wand 13 cm, zulässig sind 12 cm, Abschlussstab ergänzen | 2 | 23.08. |",
    "",
    "Zu C-4: Herr Gschier hat den Grat an Ort und Stelle mit der Feile entfernt und die Stelle mit dem Lackstift ausgebessert. Erste Hilfe durch Frau Ofner (Pflaster aus dem Baubüro). Die ÖBA ordnet an, dass sämtliche Stöße zwischen Handlaufprofil und Sichtschutzwand in den Häusern C und D bis 16.08. auf Grate durchgesehen werden; Achleitner bestätigt die Durchsicht schriftlich.",
    "Haus C gilt nach Erledigung von C-4 als übernommen.",
    "===",
    "## Haus D (begangen am 09.08.2024)",
    "| Nr. | Ort | Feststellung | Klasse | Frist |",
    "| D-1 | Top D02, Balkon | Abdeckkappe an der Konsole fehlt | 3 | 06.09. |",
    "| D-2 | Top D05, französisches Fenster | Absturzsicherung sitzt schief (5 mm auf 1,10 m), ausrichten | 3 | 06.09. |",
    "| D-3 | Top D07, Balkon | Beschichtung an der Sichtschutzwand durch Transport zerkratzt, Element tauschen | 2 | 06.09. |",
    "| D-4 | Top D12, Balkon | Entwässerungsschlitz im Fußprofil durch Silikon verschlossen, öffnen | 2 | 23.08. |",
    "| D-5 | Stiegenhaus, Erdgeschoß | Wandhandlauf: Endkappe fehlt | 3 | 23.08. |",
    "",
    "## Zusammenfassung",
    "Mit 09.08.2024 gilt die Gesamtleistung als förmlich übernommen. Die Gewährleistungsfrist beginnt für alle vier Häuser einheitlich am 09.08.2024 und endet am 09.08.2027, für den Korrosionsschutz am 09.08.2029.",
    "Die Vertragstermine wurden eingehalten (Haus C und D unter Berücksichtigung der Verlängerung laut Baubesprechung). Eine Vertragsstrafe fällt nicht an.",
    "Die Mängelbehebung wird am 06.09.2024 um 8:00 Uhr gemeinsam kontrolliert.",
    "",
    "Schantl e.h. · Ofner e.h. · Pusterhofer e.h. · Prettenthaler e.h.",
]), stempel="ÖBA Pusterhofer|Original im Bauakt")

# ===========================================================================
# P-2024-015  Kernstock Logistik GmbH: Lagerhalle Zubau, Stahltragwerk
# ===========================================================================
KERNSTOCK = ["Kernstock Logistik GmbH", "z. Hd. Herrn Mag. Helmut Kernstock", "Gewerbepark Süd 3", "8473 Unterfelling an der Mur"]
ABS_KERNSTOCK = absender("Kernstock Logistik GmbH", "Lagerlogistik · Kühltransporte · Zollabwicklung", "Gewerbepark Süd 3, 8473 Unterfelling an der Mur",
                         "Tel. 03453 555 870 · einkauf@kernstock-logistik.example",
                         fuss="Kernstock Logistik GmbH · FN 945566 h · UID ATU94556677")

LV_HALLE = [
    ("01", "Planung und Baustelleneinrichtung", [
        ("01.01", "Werkstatt- und Montageplanung auf Grundlage der Einreichstatik des Planers, einschließlich Übersichtsplänen, Ankerplan mit Lasten für den Baumeister und Schweißanweisungen. Vorlage zur Freigabe in zwei Stufen (Ankerplan, danach Tragwerk).", 1, "pausch.", 14500.00),
        ("01.02", "Statische Bearbeitung der Anschlüsse (Rahmenecken, Firststoß, Fußpunkte, Verbandsanschlüsse) mit prüffähigem Nachweis.", 1, "pausch.", 5200.00),
        ("01.03", "Baustelleneinrichtung für die Dauer der Montage: Mannschafts- und Magazincontainer, Absperrung des Montagebereiches gegen den laufenden Lagerbetrieb, Räumung.", 1, "pausch.", 6800.00),
    ]),
    ("02", "Stahltragwerk, Lieferung und Fertigung", [
        ("02.01", "Hallenstützen HEA 300, S355J2, Länge rund 8,60 m, mit Fußplatte 30 mm und Kopfplatte für den biegesteifen Riegelanschluss; 18 Stück in den Achsen 1 bis 9, Reihen A und D.", 16.2, "t", 2950.00),
        ("02.02", "Rahmenriegel IPE 500, S355J2, mit geschweißten Vouten an den Rahmenecken (Länge 2,40 m) und geschraubtem Firststoß; Spannweite 30,00 m, Dachneigung 6 Grad.", 31.5, "t", 3050.00),
        ("02.03", "Giebelwandstützen HEA 200, S235JR, gelenkig am Riegel angeschlossen, Achsen 1 und 9.", 6.8, "t", 2900.00),
        ("02.04", "Pfetten IPE 180, S235JR, als Durchlaufträger über die Rahmen, Feldlänge 6,00 m, mit Pfettenschuhen und Stoßlaschen; im Bereich der Verbandsfelder als Druckpfetten.", 19.4, "t", 2700.00),
        ("02.05", "Wandriegel U 140 und Wechselrahmen für vier Sektionaltore 4,00 x 4,50 m und zwei Verladeschleusen, S235JR.", 9.6, "t", 2850.00),
        ("02.06", "Dach- und Wandverbände aus Rohren 88,9 x 5 mm und Rundstahl 24 mm mit Spannschlössern, in den Feldern 1/2 und 8/9.", 5.1, "t", 3400.00),
        ("02.07", "Ankerkörbe mit je vier Ankerbolzen M30, Schablonen, Futterplatten und Kleinteile. Die Ankerkörbe werden dem Baumeister vier Wochen vor dem Betonieren der Fundamente geliefert.", 7.4, "t", 3600.00),
    ]),
    ("03", "Korrosionsschutz", [
        ("03.01", "Strahlen im Werk auf Sa 2 1/2 und Grundbeschichtung Zinkphosphat, Trockenschichtdicke 80 µm.", 96.0, "t", 240.00),
        ("03.02", "Deckbeschichtung im Werk, Trockenschichtdicke 80 µm, Farbton RAL 7035 Lichtgrau; Ausbesserung der Montageschäden nach der Montage.", 96.0, "t", 190.00),
        ("03.03", "Aufpreis für Feuerverzinkung der Wandriegel und Torrahmen an den Außenwänden anstelle der Beschichtung.", 9.6, "t", 620.00),
    ]),
    ("04", "Brandschutz", [
        ("04.01", "Reaktive Brandschutzbeschichtung (Dämmschichtbildner) für die Feuerwiderstandsklasse R 30 auf den Stützen und Rahmenriegeln der Achsen 1 und 2. Der Zubau grenzt in Achse 1 an die bestehende Halle; laut Bescheid der Bezirkshauptmannschaft Murfeld müssen die ersten beiden Rahmen bis zur Brandwand 30 Minuten tragfähig bleiben. Systemaufbau mit Zulassung, Schichtdicke nach Profilfaktor, Auftrag im Werk.", 410.0, "m²", 46.00),
        ("04.02", "Überzugslack auf die Brandschutzbeschichtung im Farbton der übrigen Konstruktion.", 410.0, "m²", 12.00),
        ("04.03", "Kennzeichnung der beschichteten Bauteile mit Schildern, Schichtdickenprotokoll und Übereinstimmungserklärung des Verarbeiters.", 1, "pausch.", 900.00),
    ]),
    ("05", "Montage", [
        ("05.01", "Montage des gesamten Stahltragwerks einschließlich Autokran, Hubarbeitsbühnen, Montageverbänden und Vermessung. Die Hallenbodenplatte ist zum Zeitpunkt der Montage noch nicht hergestellt; befahrbares Planum bauseits.", 1, "pausch.", 68000.00),
        ("05.02", "Ausrichten und Vergießen der Stützenfüße mit schwindfreiem Vergussmörtel.", 18, "Stk", 235.00),
        ("05.03", "Einmessen der Ankerkörbe gemeinsam mit dem Baumeister vor dem Betonieren, Kontrolle nach dem Ausschalen, Protokoll.", 1, "pausch.", 3600.00),
    ]),
    ("06", "Regieleistungen (nur auf Anordnung)", [
        ("06.01", "Monteurstunde einschließlich Werkzeug.", 40, "h", 64.00),
        ("06.02", "Autokran 60 t mit Fahrer, je Stunde.", 8, "h", 185.00),
    ]),
]
_lv_seiten = {"01": [], "02": [], "03": [], "04": [], "05": [], "06": []}
_lv_summen = {}
for _lg, _titel, _positionen in LV_HALLE:
    _zl = [f"## Leistungsgruppe {_lg}: {_titel}", "| Pos. | Leistung | Menge | EH | Einheitspreis | Positionspreis |"]
    for _p, _text, _m, _eh, _ep in _positionen:
        _zl.append(f"| {_p} | {_text} | {str(_m).replace('.', ',')} | {_eh} | {eur(_ep)} | {eur(round(_m * _ep, 2))} |")
    _lv_summen[_lg] = summe([(t, m, e, p) for _, t, m, e, p in _positionen])
    _zl += [f">> Summe Leistungsgruppe {_lg}: {eur(_lv_summen[_lg])} EUR", ""]
    _lv_seiten[_lg] = _zl
NETTO_HALLE = round(sum(_lv_summen.values()), 2)

dok(PH + "LV_Stahltragwerk_ausgepreist.pdf", "pdf", "\n".join(KOPF_AM + [""] + KERNSTOCK + [
    "", ">> Angebotsnummer: AN-2024-044", ">> Datum: 18.03.2024", ">> Bearbeiterin: Dipl.-Ing. Katrin Lesjak, Durchwahl 24",
    "", "# Angebot AN-2024-044: Zubau Lagerhalle, Stahltragwerk", "",
    "Sehr geehrter Herr Mag. Kernstock,",
    "wir danken für die Einladung zur Angebotslegung durch Ihr Planungsbüro Thaller vom 26.02.2024 und übermitteln das ausgepreiste Leistungsverzeichnis für das Stahltragwerk Ihres Hallenzubaus.",
    "",
    "## Vorbemerkungen",
    "Gegenstand ist das Tragwerk eines eingeschoßigen Zubaus an der Ostseite Ihrer bestehenden Halle 2: Länge 48,00 m, Breite 30,00 m, Traufenhöhe 8,50 m, Satteldach mit 6 Grad Neigung, neun Zweigelenkrahmen im Abstand von 6,00 m. Dach- und Wandverkleidung aus Sandwichpaneelen, Tore, Fundamente und Bodenplatte gehören nicht zu unserem Leistungsumfang.",
    "Grundlagen des Angebotes: Einreichplan und Einreichstatik des Planungsbüros Thaller vom 12.02.2024, Baubescheid der Bezirkshauptmannschaft Murfeld vom 30.01.2024, Besichtigung am 05.03.2024.",
    "Die Massen des Leistungsverzeichnisses haben wir anhand der Einreichstatik überschlägig geprüft. Abgerechnet wird nach dem Gewicht laut geprüfter Stückliste (theoretisches Gewicht ohne Zuschlag für Schweißnähte und Beschichtung).",
    "Ausführung nach EN 1090-2, Ausführungsklasse EXC2. Unser Betrieb ist nach EN 1090-1 bis EXC2 zertifiziert; Schweißaufsicht: Ing. Thomas Wurzinger.",
    "Der Stahlpreis ist auf Basis der Preisliste der Stahlhandel Murtal GmbH vom März 2024 kalkuliert. Bei Auftragserteilung nach dem 30.04.2024 behalten wir uns eine Anpassung der Positionen der Leistungsgruppe 02 nach dem Index für Formstahl vor.",
    "===",
    *_lv_seiten["01"], *_lv_seiten["02"],
    "===",
    *_lv_seiten["03"],
    "Hinweis zur Leistungsgruppe 03: Der Aufbau entspricht der Korrosivitätskategorie C2 (unbeheizte Halle, trocken). Sollte in der Halle gekühlte Ware mit Tauwasseranfall gelagert werden, empfehlen wir einen Aufbau für C3 mit einer zusätzlichen Zwischenbeschichtung; Mehrpreis 85,00 EUR je Tonne.",
    "===",
    *_lv_seiten["04"],
    "Hinweis zur Leistungsgruppe 04: Der Dämmschichtbildner ist stoßempfindlich. Beschädigungen durch Staplerverkehr sind kein Gewährleistungsfall. Wir empfehlen einen Anfahrschutz an den Stützen der Achsen 1 und 2, den wir gesondert anbieten können.",
    "",
    *_lv_seiten["05"],
    "===",
    *_lv_seiten["06"],
    "## Zusammenstellung",
    "| Leistungsgruppe | Bezeichnung | Summe EUR |",
    *[f"| {lg} | {t} | {eur(_lv_summen[lg])} |" for lg, t, _ in LV_HALLE],
    f">> Angebotssumme netto: {eur(NETTO_HALLE)} EUR",
    f">> zuzüglich 20 % USt: {eur(round(NETTO_HALLE * 0.2, 2))} EUR",
    f">> Angebotssumme brutto: {eur(round(NETTO_HALLE * 1.2, 2))} EUR",
    "",
    "## Termine",
    "Ankerplan drei Wochen nach Auftrag, Lieferung der Ankerkörbe sechs Wochen nach Auftrag. Fertigung zwölf Wochen ab Freigabe der Werkstattpläne. Montagedauer drei Wochen; Voraussetzung ist die Übergabe der Fundamente mit Einmessprotokoll mindestens fünf Werktage vor Montagebeginn.",
    "",
    "## Zahlung",
    "30 % bei Auftragserteilung gegen Anzahlungsgarantie, 40 % bei Lieferung auf die Baustelle, 25 % nach Montageende, 5 % nach Abnahme. Zahlungsziel 21 Tage netto.",
    "",
    *ANGEBOT_SCHLUSS,
    "",
    "Mit freundlichen Grüßen",
    "Dipl.-Ing. Katrin Lesjak, Projektleitung Stahlbau · Gerhard Achleitner, Geschäftsführer",
]), fusszeile=FUSS_AM, titel="Angebot AN-2024-044")

dok(PH + "Bestellung_Kernstock.pdf", "scan", brief(
    ABS_KERNSTOCK, EMPF, "Unterfelling an der Mur, 09.04.2024", "Bestellung Nr. KL-B-24-0388: Stahltragwerk Zubau Halle 2",
    ["Sehr geehrte Frau Dipl.-Ing. Lesjak,",
     f"auf Grundlage Ihres Angebotes AN-2024-044 vom 18.03.2024 und unseres Gespräches vom 04.04.2024 bestellen wir das Stahltragwerk für den Zubau unserer Halle 2 zum Pauschalpreis von 455.000,00 EUR netto. Der Pauschalpreis ersetzt die Abrechnung nach Gewicht; die Angebotssumme von {eur(NETTO_HALLE)} EUR wurde einvernehmlich abgerundet. Die Regieleistungen der Leistungsgruppe 06 sind darin nicht enthalten und werden nur auf unsere schriftliche Anordnung erbracht.",
     "Den von Ihnen empfohlenen Beschichtungsaufbau für die Korrosivitätskategorie C3 bestellen wir nicht, da im Zubau ausschließlich Trockenware auf Paletten gelagert wird. Den Anfahrschutz an den Stützen lassen wir vom Regalbauer liefern.",
     "Termine: Die Fundamente stellt die Grabner Bau GmbH bis 23.08.2024 her. Montagebeginn ist der 02.09.2024, Montageende der 20.09.2024. Der Dachdecker beginnt am 23.09.2024 mit den Paneelen; dieser Termin ist für uns wesentlich, weil die Halle zum Weihnachtsgeschäft in Betrieb gehen muss.",
     "Zahlung laut Ihrem Angebot. Die Anzahlungsgarantie über 30 % ersuchen wir an unsere Buchhaltung, Frau Edith Wolfbauer, zu senden.",
     "Unser Vertreter auf der Baustelle ist Herr Dipl.-Ing. Georg Thaller vom gleichnamigen Planungsbüro; kaufmännische Fragen bitte an den Unterzeichneten."],
    "Mit freundlichen Grüßen\nMag. Helmut Kernstock\nGeschäftsführer"),
    stempel="EINGELANGT|11. April 2024|Achleitner Metallbau", schrift="serif")

dok(PH + "Mappe2.xlsx", "xlsx", blaetter=[
    ("Materialauszug", [
        ["Materialauszug Hallenzubau Kernstock, P-2024-015, Stand 21.05.2024 (D. Pölzl, Arbeitsvorbereitung)", None, None, None, None, None, None],
        [],
        ["Pos.", "Bauteil", "Profil", "Güte", "Stück", "Länge mm", "Gewicht kg"],
        [1, "Stützen Reihe A und D", "HEA 300", "S355J2", 18, 8580, 13640],
        [2, "Rahmenriegel", "IPE 500", "S355J2", 18, 15120, 24690],
        [3, "Vouten aus halbiertem Profil", "IPE 500", "S355J2", 18, 2400, 2140],
        [4, "Giebelwandstützen", "HEA 200", "S235JR", 12, 9400, 4770],
        [5, "Pfetten", "IPE 180", "S235JR", 128, 6180, 14870],
        [6, "Druckpfetten Verbandsfelder", "RRO 120 x 120 x 5", "S235JRH", 24, 5980, 2540],
        [7, "Wandriegel", "U 140", "S235JR", 96, 5990, 9200],
        [8, "Torrahmen und Wechsel", "HEA 140", "S235JR", 24, 4500, 2670],
        [9, "Verbandsrohre", "Rohr 88,9 x 5", "S235JRH", 32, 7800, 2580],
        [10, "Zugstangen", "Rundstahl 24", "S355J2", 48, 8450, 1440],
        [11, "Kopf- und Fußplatten, Steifen, Laschen", "Blech 12 bis 30 mm", "S355J2", None, None, 9860],
        [12, "Ankerbolzen mit Ankerplatte", "M30 x 800", "8.8", 72, 800, 560],
        [None, "Summe ohne Schrauben", None, None, None, None, 88960],
        [],
        ["Hinweis", "Gewicht laut Angebot 96,0 t. Die Differenz bleibt wegen des Pauschalpreises ohne Folgen für die Abrechnung."],
    ]),
    ("Bestellung Stahlhandel", [
        ["Bestellung bei Stahlhandel Murtal GmbH vom 23.05.2024, J. Feldhofer", None, None, None],
        [],
        ["Profil", "Handelslänge m", "Stangen", "Liefertermin"],
        ["HEA 300 S355J2+M mit Abnahmeprüfzeugnis 3.1", 18.1, 9, "KW 25"],
        ["IPE 500 S355J2+M mit Abnahmeprüfzeugnis 3.1", 16.1, 20, "KW 25"],
        ["HEA 200", 12.1, 10, "KW 24"],
        ["IPE 180", 12.1, 66, "KW 24"],
        ["U 140", 12.1, 48, "KW 24"],
        ["HEA 140", 12.1, 9, "KW 24"],
    ]),
], nn=True, autor="D. Pölzl")

# --- Bautagesberichte (Serie, Scans und Handyfotos) --------------------------------------
BTB = [
    (1, "Montag, 16.09.2024", "scan_0031.pdf", "scan", {}, "bewölkt, trocken, 16 °C, schwacher Wind",
     "A. Gschier (Montageleiter), K. Draxler, M. Ornig, S. Hirzer, L. Ferstl; Kranführer Hödl", "6:30 bis 17:00 Uhr",
     "Autokran 60 t (Kranverleih Hödl), zwei Hubarbeitsbühnen 16 m, Teleskopstapler",
     ["Baustelle eingerichtet, Container aufgestellt, Montagebereich zur Halle 2 mit Bauzaun abgesperrt.",
      "Erste Anlieferung (zwei Sattelzüge): Stützen und Riegel der Achsen 1 bis 4 abgeladen und nach Achsen sortiert gelagert.",
      "Stützen in den Achsen 1 bis 3 gestellt (sechs Stück), ausgerichtet und mit Montageverband gesichert."],
     "Planum nach dem Regen vom Wochenende weich, Kran nur auf Baggermatratzen aufstellbar. Baumeister legt morgen früh zusätzliche Matratzen in Achse 5 bis 9."),
    (2, "Dienstag, 17.09.2024", "scan_0032.pdf", "scan", {}, "sonnig, 19 °C, windstill",
     "A. Gschier, K. Draxler, M. Ornig, S. Hirzer, L. Ferstl; Kranführer Hödl", "6:30 bis 17:30 Uhr",
     "Autokran 60 t, zwei Hubarbeitsbühnen 16 m, Teleskopstapler",
     ["Stützen in den Achsen 4 bis 9 gestellt (zwölf Stück). Damit stehen alle 18 Hallenstützen.",
      "Rahmenriegel der Achsen 1 und 2 am Boden vormontiert (Firststoß verschraubt), eingehoben und an den Rahmenecken verschraubt.",
      "Wandverband im Feld 1/2 der Reihe A eingebaut."],
     "Am Fundament 6/D steht ein Ankerbolzen 12 mm aus der Flucht. Bolzen nach Rücksprache mit Fr. Lesjak warm nachgerichtet, Futterplatte mit Langloch gesetzt. Hr. Thaller wurde informiert und ist einverstanden."),
    (3, "Mittwoch, 18.09.2024", "IMG_2291.jpg", "foto", {}, "heiter, 21 °C",
     "A. Gschier, K. Draxler, M. Ornig, S. Hirzer, L. Ferstl; Kranführer Hödl", "6:30 bis 17:00 Uhr",
     "Autokran 60 t, zwei Hubarbeitsbühnen 16 m",
     ["Rahmenriegel der Achsen 3 bis 6 eingehoben und verschraubt.",
      "Vorspannen der Schrauben an den Rahmenecken Achse 1 und 2 mit dem Drehmomentschlüssel, protokolliert."],
     "10:15 Uhr unangemeldete Kontrolle durch das Arbeitsinspektorat (Hr. Ing. Pammer). Unterweisungsnachweise und Bühnenscheine vorgelegt, alles in Ordnung. Einzige Beanstandung: An einer Anschlagkette fehlt die Prüfplakette. Kette sofort ausgeschieden und durch Ersatz aus dem Magazin getauscht."),
    (4, "Donnerstag, 19.09.2024", "scan_0033.pdf", "scan", {"guete": "schlecht"}, "stürmisch, Böen bis 65 km/h laut Windmesser am Kran, 14 °C, ab Mittag Regenschauer",
     "A. Gschier, K. Draxler, M. Ornig, S. Hirzer, L. Ferstl; Kranführer Hödl", "6:30 bis 15:00 Uhr",
     "Autokran 60 t (ab 10:30 Uhr außer Betrieb), eine Hubarbeitsbühne",
     ["Rahmenriegel Achse 7 bis 8:40 Uhr eingehoben. Danach wegen der Böen kein weiterer Hub.",
      "Kranarbeit um 10:30 Uhr auf Anordnung des Kranführers eingestellt, Ausleger abgelegt. Stehzeit des Krans 4,5 Stunden.",
      "Ersatzweise am Boden: Pfetten der Felder 1 bis 3 vorsortiert, Pfettenschuhe angeschraubt, Schrauben der Achsen 3 bis 6 nachgezogen."],
     "Arbeiten auf den Bühnen ab 10:30 Uhr untersagt. Achse 7 zusätzlich mit zwei Seilen abgespannt. Freitag kein Kran verfügbar (anderer Einsatz), Fortsetzung am Montag."),
    (5, "Montag, 23.09.2024", "IMG_2304.jpg", "foto", {}, "bedeckt, 15 °C, trocken",
     "A. Gschier, K. Draxler, M. Ornig, S. Hirzer; Kranführer Hödl", "6:30 bis 17:30 Uhr",
     "Autokran 60 t, zwei Hubarbeitsbühnen 16 m",
     ["Rahmenriegel der Achsen 8 und 9 eingehoben. Damit stehen alle neun Rahmen.",
      "Dachverbände in den Feldern 1/2 und 8/9 eingebaut und gespannt, Montageverbände in Achse 1 bis 3 entfernt.",
      "Pfetten in den Feldern 1 bis 4 verlegt."],
     "L. Ferstl in der Berufsschule. Dachdecker (Fa. Kogler) war zur Besichtigung da und beginnt wegen unseres Rückstandes erst am 30.09."),
    (6, "Dienstag, 24.09.2024", "scan_0036.pdf", "scan", {"guete": "fax"}, "Nebel, später sonnig, 17 °C",
     "A. Gschier, K. Draxler, M. Ornig, S. Hirzer; Kranführer Hödl bis Mittag", "6:30 bis 17:00 Uhr",
     "Autokran 60 t bis 12:00 Uhr, zwei Hubarbeitsbühnen 16 m",
     ["Pfetten in den Feldern 5 bis 8 verlegt. Kran um 12:00 Uhr abgerüstet und abgefahren.",
      "Giebelwandstützen Achse 9 gestellt, Wandriegel Reihe D begonnen."],
     "Bei den Druckpfetten für das Feld 8/9 sind vier Stück um 200 mm zu kurz geliefert (5.780 statt 5.980 mm, Zuschnittfehler im Werk). E. Hodžić fertigt bis Donnerstag nach. Einbau mit der Bühne, kein Kran nötig."),
]
for _nr, _tag, _datei, _art, _opt, _wetter, _leute, _zeit, _geraet, _leistung, _besonders in BTB:
    _z = ["!! Achleitner Metallbau GmbH", f"# Bautagesbericht Nr. {_nr}", "",
          "| Baustelle | Kernstock Logistik, Zubau Halle 2, Unterfelling |",
          "| Projekt | P-2024-015 |",
          f"| Tag | {_tag} |",
          f"| Wetter | {_wetter} |",
          f"| Arbeitszeit | {_zeit} |",
          f"| Personal | {_leute} |",
          f"| Geräte | {_geraet} |",
          "", "!! Ausgeführte Arbeiten"]
    _z += [f"{i}. {t}" for i, t in enumerate(_leistung, 1)]
    _z += ["", "!! Besondere Vorkommnisse, Behinderungen, Anordnungen", _besonders, "",
           "Unterschrift Montageleiter: Gschier          Gesehen Bauleitung AG: Thaller"]
    dok(PH + "Bautagesberichte/" + _datei, _art, "\n".join(_z), nn=True, schrift="mono" if _art == "scan" else "sans",
        **({"pt": 10.5} if _art == "scan" else {"pt": 11.0}), **_opt)

dok(PH + "Behinderungsanzeige_2024-08-26.pdf", "pdf", brief(
    AM, KERNSTOCK, "Sankt Veit am Forst, 26.08.2024",
    "Behinderungsanzeige gemäß ÖNORM B 2110, Bestellung KL-B-24-0388, Zubau Halle 2",
    ["Sehr geehrter Herr Mag. Kernstock,",
     "bei der gemeinsamen Kontrolle am heutigen Tag mussten wir feststellen, dass die Fundamente für unser Stahltragwerk nicht wie vereinbart am 23.08.2024 fertiggestellt wurden. Die Fundamente der Achsen 1 bis 6 sind betoniert und ausgeschalt. In den Achsen 7 bis 9 sind die Ankerkörbe zwar versetzt, die Fundamente aber noch nicht betoniert; laut Polier der Grabner Bau GmbH ist nach dem Wassereinbruch in der Baugrube mit dem Betonieren frühestens am 03.09.2024 zu rechnen.",
     "Wir zeigen hiermit an, dass wir in der Ausführung unserer Leistung behindert sind. Der vereinbarte Montagebeginn am 02.09.2024 kann nicht gehalten werden. Eine Teilmontage der Achsen 1 bis 6 ist aus Gründen der Standsicherheit im Bauzustand und wegen der doppelten Kranmobilisierung nicht sinnvoll.",
     "Unter der Annahme, dass die Fundamente der Achsen 7 bis 9 am 03.09. betoniert und uns am 11.09. mit Einmessprotokoll übergeben werden, beginnen wir mit der Montage am 16.09.2024. Das Montageende verschiebt sich entsprechend auf den 04.10.2024. Der Beginn des Dachdeckers am 23.09. ist damit nicht zu halten; wir ersuchen Sie, die Firma Kogler zu verständigen.",
     "Die fertig beschichteten Bauteile lagern seit 19.08. versandbereit in unserem Lager in der Bahnhofstraße. Die Mehrkosten aus der Verschiebung (Lagerung, Umdisposition des Krans, Vorhaltung der Bühnen) melden wir gesondert an, sobald sie feststehen.",
     "Wir ersuchen um schriftliche Bestätigung der neuen Termine bis 30.08.2024."],
    "Mit freundlichen Grüßen\nDipl.-Ing. Katrin Lesjak\nProjektleitung Stahlbau", zeichen=["Per E-Mail und eingeschrieben"]), fusszeile=FUSS_AM)

dok(PH + "Mehrkosten_Fundamente.docx", "docx", """
# Mehrkostenforderung MKF-01

| Projekt | P-2024-015, Kernstock Logistik, Zubau Halle 2 |
| Bestellung | KL-B-24-0388 vom 09.04.2024 |
| Datum | 14.10.2024 |
| Verfasserin | Dipl.-Ing. Katrin Lesjak |
| Bezug | unsere Anzeige vom 26.08.2024, Ihre Terminbestätigung vom 29.08.2024 |

## Sachverhalt
Die Fundamente der Achsen 7 bis 9 wurden uns statt am 23.08. erst am 11.09.2024 übergeben. Der Montagebeginn verschob sich vom 02.09. auf den 16.09.2024. Die Ursache liegt nicht in unserem Bereich.

## Forderung
| Nr. | Leistung | Menge | Einheit | Preis EUR | Betrag EUR |
| 1 | Lagerung der versandfertigen Bauteile, 96 t, zwei Wochen über die vereinbarte Abholung hinaus | 2 | Wochen | 480,00 | 960,00 |
| 2 | Stornogebühr des Kranverleihs für den abgesagten Termin 02.09. laut Rechnung Hödl | 1 | pausch. | 1.150,00 | 1.150,00 |
| 3 | Vorhaltung zweier Hubarbeitsbühnen, die bereits ab 02.09. gemietet waren | 10 | Tage | 190,00 | 1.900,00 |
| 4 | Zweites Einmessen der Ankerkörbe in den Achsen 7 bis 9 nach dem Wassereinbruch | 6 | h | 64,00 | 384,00 |
| 5 | Nachrichten eines Ankerbolzens am Fundament 6/D, Futterplatte mit Langloch | 3 | h | 64,00 | 192,00 |
| | Summe netto | | | | 4.586,00 |

Nicht geltend gemacht wird die Stehzeit des Krans am 19.09.2024 wegen Sturm; das Wetterrisiko tragen wir selbst.

## Ersuchen
Wir ersuchen um Anerkennung dem Grunde und der Höhe nach bis 31.10.2024. Die Forderung wird mit der Schlussrechnung verrechnet.

K. Lesjak
""", autor="K. Lesjak", kopfzeile="Achleitner Metallbau GmbH · Industriestraße 8 · 8472 Sankt Veit am Forst")

dok(PH + "Abnahmeprotokoll_Halle.pdf", "scan", "\n".join(KOPF_AM + [
    "", "# Übernahmeprotokoll Stahltragwerk", "",
    "| Bauvorhaben | Kernstock Logistik GmbH, Zubau Halle 2 |",
    "| Projekt | P-2024-015 |",
    "| Datum | 11.10.2024, 13:00 bis 14:30 Uhr |",
    "| Teilnehmer | Mag. Helmut Kernstock, Dipl.-Ing. Georg Thaller (Planungsbüro), Dipl.-Ing. Katrin Lesjak, Anton Gschier |",
    "",
    "## Befund",
    "Das Stahltragwerk wurde vom Boden und von der Hubarbeitsbühne aus besichtigt. Die Dacheindeckung ist zu etwa zwei Dritteln hergestellt.",
    "Vermessung der Stützen durch den Geometer am 07.10.2024: größte Abweichung aus dem Lot 9 mm auf 8,50 m (Stütze 4/A), zulässig laut EN 1090-2 sind 28 mm.",
    "Vorspannprotokolle der Rahmenecken und des Firststoßes liegen vollständig vor. Schichtdicken der Brandschutzbeschichtung in den Achsen 1 und 2 laut Protokoll des Verarbeiters eingehalten, Schilder angebracht.",
    "",
    "## Mängel",
    "| Nr. | Beschreibung | Erledigung bis |",
    "| 1 | Beschichtung an fünf Riegeln durch Anschlagmittel abgescheuert, auszubessern | 25.10.2024 |",
    "| 2 | Stütze 2/D: Dämmschichtbildner am Fuß auf 20 cm abgeplatzt (Stapler des Dachdeckers), auszubessern; Kosten trägt der Verursacher | 25.10.2024 |",
    "| 3 | Zwei Spannschlösser im Wandverband Feld 8/9 nicht gekontert | 18.10.2024 |",
    "| 4 | Dokumentation (Stückliste, Werkszeugnisse, Leistungserklärung) ist noch zu übergeben | 31.10.2024 |",
    "",
    "## Ergebnis",
    "Das Werk wird mit heutigem Tag übernommen. Die Gewährleistung läuft drei Jahre und endet am 11.10.2027. Die letzte Rate von 5 % wird nach Erledigung der Punkte 1 bis 4 fällig.",
    "Herr Mag. Kernstock hält fest, dass die Halle durch die Verschiebung zwei Wochen später als geplant an den Dachdecker übergeben wurde; Ansprüche daraus werden gegen Achleitner Metallbau nicht erhoben.",
    "",
    "Kernstock e.h. · Thaller e.h. · Lesjak e.h.",
]), fusszeile=FUSS_AM)

dok(PH + "scan_0058.pdf", "scan", """
>> Danubia Long Products s.r.o.
>> Rolling Mill 2 · Quality Department
>> Works certificate issued electronically, valid without signature

# Inspection certificate 3.1 according to EN 10204

| Certificate No. | 24-061877 |
| Customer | Stahlhandel Murtal GmbH |
| Customer order | 4500218834 / final consignee Achleitner Metallbau, P-2024-015 |
| Product | Hot rolled H sections HE 300 A, length 18.1 m, 9 bars |
| Standard | EN 10025-2:2019, tolerances EN 10034 |
| Steel grade | S355J2+M |
| Heat No. | 482913 |
| Delivery condition | thermomechanically rolled |

## Chemical composition (ladle analysis, %)
| C | Si | Mn | P | S | Cu | Al | Nb | CEV |
| 0.14 | 0.21 | 1.38 | 0.014 | 0.009 | 0.22 | 0.031 | 0.024 | 0.39 |

## Mechanical properties
| Test | Requirement | Result |
| Yield strength ReH | min. 355 MPa | 412 MPa |
| Tensile strength Rm | 470 to 630 MPa | 541 MPa |
| Elongation A5 | min. 22 % | 27.5 % |
| Charpy V impact energy at minus 20 °C, longitudinal | min. 27 J | 118 / 126 / 109 J |

Visual inspection and dimensional check: without objection.
We hereby certify that the products described above have been tested and comply with the terms of the order. The material is suitable for hot dip galvanizing, class 1 according to EN 10025-2, table 1.

Inspection representative: M. Kováč, Quality Department
Date of issue: 12 June 2024
""", stempel="Wareneingang|geprüft 24.06.24|Hodžić", nn=True, schrift="mono", pt=10.0)

dok(PH + "email_northbay_racking.txt", "txt", """
From: Daniel Hargreaves <d.hargreaves@northbay-racking.example>
To: Katrin Lesjak <k.lesjak@achleitner-metallbau.example>
Cc: Georg Thaller; Helmut Kernstock
Sent: Thursday, 7 November 2024 16:48
Subject: Kernstock extension, hall 2 - pallet racking interface with your steel frame

Dear Ms Lesjak,

Mr Thaller suggested I contact you directly. We are supplying the pallet racking for the
new extension (six double runs, top beam level at 6.90 m) and will start installation on
2 December. Before we finalise our layout I need to clarify three points with you as the
steelwork contractor.

1. Tying the racking to the building columns. Our installers would like to fix the top
   ties of runs 1 and 6 to your columns in rows A and D, using clamps on the inner flange
   (no drilling, no welding). The horizontal load per tie is approx. 1.5 kN. Would you
   accept this, or do the columns have to remain free of any attachments? I understand
   that the columns on gridlines 1 and 2 carry an intumescent coating - we would of course
   keep clear of those.

2. Clear height under the haunches. Your general arrangement drawing shows 7.42 m clear
   under the haunch at the eaves and 8.50 m eaves height. Can you confirm 7.42 m is the
   as-built figure? Our top pallet needs 7.30 m including the sprinkler clearance.

3. Column protection. Mr Kernstock told us the column guards are in our scope. We plan
   400 mm high steel guards bolted to the floor slab only, 50 mm clear of the base plates.
   Please let me know if the grout around the base plates projects further than that.

A short reply by Friday next week would help us a lot. You can write in German if that
is easier, my colleague in Vienna will translate.

Kind regards
Daniel Hargreaves
Project Engineer
Northbay Racking Systems Ltd., Leeds
Phone +44 113 555 0142
""")

dok(PH + "mail_hoedl_kran.txt", "txt", """
Von: Disposition <dispo@kranverleih-hoedl.example>
An: Katrin Lesjak
Gesendet: Mittwoch, 28. August 2024 07:55
Betreff: AW: Kernstock Unterfelling - Kran umbuchen

Guten Morgen Frau Lesjak,

habe mir das angeschaut. Der 60-Tonner mit dem Kollegen Reinhard ist ab 16.09. frei, aber nur
bis einschließlich Donnerstag 19.09., am Freitag 20.09. steht er beim Sägewerk in Oberzwiesel.
Ab Montag 23.09. können Sie ihn wieder haben, so lange Sie wollen.

Für den abgesagten 02.09. muss ich Ihnen leider die Stornogebühr verrechnen, weil wir den
Sondertransport für den Ballast schon bestellt hatten. Ich habe mit dem Chef geredet, wir
machen 1.150 statt der üblichen 1.800, weil Sie Stammkunde sind.

Stundensatz bleibt wie vereinbart, An- und Abfahrt je 2 Stunden. Wenn der Boden wieder so
weich ist wie im Frühjahr beim Steg, brauchen wir Baggermatratzen, die müssten bauseits da
sein. Bitte dem Baumeister sagen.

Bestätigen Sie mir das bitte noch kurz schriftlich, dann trage ich es fix ein.

LG
Manuela Hödl
Kranverleih Hödl GmbH
""")

# ===========================================================================
# P-2024-022  Landesklinikum Murfeld: Fluchtstiege Trakt C
# ===========================================================================
KLINIKUM = ["Landesklinikum Murfeld", "Abteilung Technik und Bau", "z. Hd. Herrn Ing. Bernhard Sattler", "Spitalgasse 20", "8470 Murfeld"]
ABS_KLINIKUM = absender("Landesklinikum Murfeld", "Abteilung Technik und Bau", "Spitalgasse 20, 8470 Murfeld",
                        "Tel. 03452 555 4400 · technik@lk-murfeld.example")

POS_STIEGE = [
    ("Werkplanung, prüffähige Statik und Bestandsaufnahme der Fassade Trakt C", 1, "pausch.", 7900.00),
    ("Außenliegende Fluchtstiege als Stahlkonstruktion, vier Geschoße, Höhe 14,20 m, zweiläufig mit Zwischenpodesten, vier Stützen HEB 200, Wangen aus Flachstahl 250 x 12 mm, feuerverzinkt, rund 11,8 t", 1, "pausch.", 58400.00),
    ("Gitterroststufen 1.200 x 270 mm mit gelochter Sicherheitsantrittskante, Maschenweite 30 x 10 mm, feuerverzinkt", 96, "Stk", 86.00),
    ("Podestbelag aus Gitterrosten 30 x 10 mm, engmaschig, stöckelschuhsicher", 38.0, "m²", 145.00),
    ("Füllstabgeländer Höhe 1,10 m mit beidseitigem Handlauf, feuerverzinkt", 74.0, "m", 228.00),
    ("Anschluss an die Geschoßdecken des Bestandes mit thermisch getrennten Konsolen und Verbundankern", 16, "Stk", 310.00),
    ("Anschlusspodeste an die drei neuen Fluchttüren, schwellenlos, mit Entwässerungsrinne", 3, "Stk", 1250.00),
    ("Montage einschließlich Autokran, Absperrung und Bauzaun", 1, "pausch.", 21500.00),
]
NETTO_STIEGE = summe(POS_STIEGE)

dok(PL + "Angebot_AN-2024-061_Fluchtstiege.pdf", "pdf", rechnung(
    AM, "AN-2024-061", "22.04.2024", POS_STIEGE, empf=KLINIKUM, nummer_wort="Angebotsnummer",
    betreff="Angebot AN-2024-061: Fluchtstiege Trakt C",
    zeilen_kopf=["Bearbeiterin: Dipl.-Ing. Katrin Lesjak, Durchwahl 24", "Vergabeverfahren LKM-2024-B-017, Direktvergabe mit vorheriger Bekanntmachung"],
    vortext="Sehr geehrter Herr Ing. Sattler, zu Ihrer Bekanntmachung vom 02.04.2024 bieten wir die Errichtung der zweiten Fluchtstiege an der Nordfassade des Traktes C (Interne Abteilung, Erdgeschoß bis 3. Obergeschoß) wie folgt an:",
    schluss=["## Ausführung und Termine",
             "Fundamente (vier Einzelfundamente laut unserem Lastenplan) und die Durchbrüche für die drei Fluchttüren samt Türen sind bauseits herzustellen.",
             "Fertigung im Werk im August und September 2024, Montage im Oktober 2024 in längstens zehn Arbeitstagen. Die Arbeiten erfolgen bei laufendem Betrieb des Klinikums; dafür legen wir vor Montagebeginn ein Montage- und Sicherheitskonzept vor.",
             "Im Angebot ist die Montage an Werktagen von Montag bis Freitag kalkuliert. Für Arbeiten an Wochenenden oder in der Nacht gelten die Zuschläge laut Kollektivvertrag.",
             "Zahlungsplan: 30 % nach Freigabe der Werkpläne, 60 % nach Montage, 10 % nach Übernahme; 30 Tage netto.",
             "", *ANGEBOT_SCHLUSS, "",
             "Mit freundlichen Grüßen", "Dipl.-Ing. Katrin Lesjak, Projektleitung Stahlbau"]), fusszeile=FUSS_AM)

dok(PL + "Scan_20240603.pdf", "scan", brief(
    ABS_KLINIKUM, EMPF, "Murfeld, 03.06.2024", "Zuschlagserteilung, Vergabeverfahren LKM-2024-B-017, Fluchtstiege Trakt C",
    ["Sehr geehrte Damen und Herren,",
     f"im oben genannten Vergabeverfahren sind drei Angebote eingelangt. Ihr Angebot AN-2024-061 vom 22.04.2024 war nach rechnerischer und technischer Prüfung das wirtschaftlich günstigste. Wir erteilen Ihnen hiermit den Zuschlag zur geprüften Angebotssumme von {eur(NETTO_STIEGE)} EUR netto.",
     "Vertragsgrundlagen sind in dieser Reihenfolge: dieses Schreiben, die Bekanntmachung samt Leistungsbeschreibung vom 02.04.2024, die Allgemeinen Vertragsbedingungen des Landes für Bauleistungen, Ihr Angebot.",
     "Vor Beginn der Arbeiten sind vorzulegen: die prüffähige Statik (Prüfung durch den Prüfingenieur des Landes, Dauer etwa drei Wochen), die Werkpläne, das Montage- und Sicherheitskonzept sowie die Namen aller auf dem Gelände eingesetzten Personen für die Ausstellung der Zutrittskarten.",
     "Wir weisen darauf hin, dass die Rettungszufahrt an der Nordseite des Traktes C zu keinem Zeitpunkt verstellt werden darf und dass die Interne Abteilung während der gesamten Bauzeit belegt ist. Arbeiten, die mit Lärm oder Erschütterungen verbunden sind, bedürfen der vorherigen Abstimmung mit der Stationsleitung.",
     "Die Baubewilligung liegt vor (Bescheid der Stadtgemeinde Murfeld vom 14.05.2024). Die Fundamente lässt das Klinikum bis 20.09.2024 herstellen.",
     "Technischer Ansprechpartner ist der Unterzeichnete, Durchwahl 4412."],
    "Mit freundlichen Grüßen\nIng. Bernhard Sattler\nLeiter Technik und Bau\n\nMag. Dr. Elisabeth Fauland\nKaufmännische Direktorin"),
    stempel="EINGANG|05. Juni 2024|Sekretariat RT", nn=True, schrift="serif")

# --- Nachträge NT-01 bis NT-04 (Serie) -------------------------------------------------
NACHTRAEGE = [
    ("01", "16.09.2024", "pdf", "Geänderte Verankerung am Bestand",
     "Bei der Bestandsaufnahme am 10.09.2024 hat sich gezeigt, dass die Außenwand des Traktes C im 2. und 3. Obergeschoß nicht wie in den Bestandsplänen aus Stahlbeton, sondern aus Hochlochziegeln mit vorgesetzter Dämmung besteht. Die angebotenen Verbundanker sind dafür nicht zugelassen. Der Prüfingenieur verlangt Durchsteckanker mit Gegenplatten an der Innenseite der Wand.",
     [("Kernbohrungen 32 mm durch die Außenwand, Länge bis 55 cm, staubarm mit Absaugung", 16, "Stk", 118.00),
      ("Gewindestangen M24 aus nichtrostendem Stahl mit Gegenplatte 250 x 250 x 15 mm, innen im Gangbereich, weiß beschichtet", 16, "Stk", 164.00),
      ("Mehraufwand Statik und Abstimmung mit dem Prüfingenieur", 1, "pausch.", 980.00),
      ("Abdecken und Reinigen der Gänge im 2. und 3. Obergeschoß nach Vorgabe der Hygienefachkraft", 1, "pausch.", 720.00)],
     "Die Bohrarbeiten im Gangbereich dauern zwei Tage und werden mit der Stationsleitung abgestimmt. Die Bauzeit verlängert sich dadurch nicht."),
    ("02", "07.10.2024", "docx", "Montage an Wochenenden",
     "Mit Schreiben vom 01.10.2024 hat das Klinikum angeordnet, dass der Autokran wegen der Rettungszufahrt nur an Samstagen und Sonntagen aufgestellt werden darf. Im Angebot war die Montage von Montag bis Freitag kalkuliert. Die Montage der Stiege erfolgt nun an den Wochenenden 19./20.10. und 26./27.10.2024.",
     [("Zuschlag für Samstagsarbeit (50 %) auf 5 Monteure je 2 Tage zu 9 Stunden", 90, "h", 32.00),
      ("Zuschlag für Sonntagsarbeit (100 %) auf 5 Monteure je 2 Tage zu 9 Stunden", 90, "h", 64.00),
      ("Mehrkosten Autokran zum Wochenendtarif laut Kranverleih Hödl", 4, "Tage", 420.00),
      ("Zusätzliche An- und Abrüstung des Krans (zweimal statt einmal)", 1, "pausch.", 1350.00),
      ("Ausnahmebewilligung für die Sonntagsarbeit, Gebühren und Aufwand", 1, "pausch.", 280.00)],
     "Die Wochenendarbeit ist bei der Behörde gemeldet. Die Mannschaft erhält in der Folgewoche Ersatzruhe; Arbeiten unter der Woche beschränken sich auf Geländer und Beläge ohne Kran."),
    ("03", "21.10.2024", "pdf", "Breitere Anschlusspodeste im 1. und 2. Obergeschoß",
     "Die Brandschutzplanerin des Klinikums hat die Fluchttüren im 1. und 2. Obergeschoß von 1,00 m auf 1,25 m lichte Durchgangsbreite vergrößert, damit im Ernstfall Betten mit Evakuierungstüchern hinausgebracht werden können. Die bereits gefertigten Anschlusspodeste sind dafür zu schmal und müssen umgebaut werden.",
     [("Umbau zweier Anschlusspodeste im Werk: Wechselträger versetzen, Rost neu zuschneiden, Nachverzinken", 2, "Stk", 1480.00),
      ("Zusätzliche Entwässerungsrinne mit Rost, Länge 1,40 m statt 1,10 m (Differenz)", 2, "Stk", 190.00),
      ("Verlängerung des Handlaufs am Podest und Anpassung des Geländers", 2, "Stk", 365.00),
      ("Änderung der Werkpläne, Index D", 1, "pausch.", 420.00)],
     "Das Podest im 3. Obergeschoß bleibt unverändert, weil dort keine Bettenstation liegt. Der Umbau erfolgt vor der Montage und verschiebt den Termin nicht."),
    ("04", "11.11.2024", "docx", "Taubenabwehr und Tropfschutz über dem Eingang der Ambulanz",
     "Bei der Begehung am 05.11.2024 hat die Hygienefachkraft verlangt, dass sich an der neuen Stiege keine Tauben niederlassen können, weil darunter der Eingang zur Internen Ambulanz liegt. Zusätzlich soll unter dem untersten Lauf ein Tropfschutz verhindern, dass Schmelzwasser von den Gitterrosten auf wartende Personen fällt.",
     [("Taubenabwehrnetz aus Polyethylen, Maschenweite 50 mm, an der Unterseite der Podeste und zwischen den Stützen, mit Edelstahlseil gespannt", 64.0, "m²", 38.00),
      ("Spikes aus Edelstahl auf den Wangenoberkanten und den Konsolen", 46.0, "m", 14.50),
      ("Tropfschutz unter dem Lauf Erdgeschoß bis 1. Obergeschoß aus Aluminium-Trapezblech mit Rinne und Ablauf zum bestehenden Kanal", 9.5, "m²", 172.00),
      ("Hubarbeitsbühne für zwei Tage", 2, "Tage", 190.00)],
     "Die Arbeiten werden nach der Übernahme der Stiege an zwei Werktagen ausgeführt. Die Stiege bleibt währenddessen benützbar."),
]
for _nr, _datum, _art, _titel, _grund, _pos, _hinweis in NACHTRAEGE:
    _netto = summe(_pos)
    _z = KOPF_AM + [""] + KLINIKUM + [
        "", f">> Nachtrag Nr.: NT-{_nr}", f">> Datum: {_datum}", ">> Zum Auftrag LKM-2024-B-017, Projekt P-2024-022",
        "", f"# Nachtragsangebot NT-{_nr}: {_titel}", "",
        "Sehr geehrter Herr Ing. Sattler,",
        "zu unserem Auftrag Fluchtstiege Trakt C melden wir folgende Leistungsänderung an und ersuchen um Beauftragung.",
        "", "## Begründung", _grund, "", "## Leistungen",
        "| Pos. | Leistung | Menge | Einheit | Einheitspreis | Gesamt |"]
    _z += [f"| {i} | {b} | {str(m).replace('.', ',')} | {e} | {eur(pr)} | {eur(round(m * pr, 2))} |" for i, (b, m, e, pr) in enumerate(_pos, 1)]
    _z += ["", f">> Summe Nachtrag NT-{_nr} netto: {eur(_netto)} EUR", f">> zuzüglich 20 % USt: {eur(round(_netto * 0.2, 2))} EUR",
           "", "## Auswirkung auf Termine", _hinweis, "",
           "Die Preise beruhen auf der Preisbasis des Hauptauftrages. Wir ersuchen um schriftliche Beauftragung; ohne Auftrag führen wir die geänderte Leistung nicht aus.",
           "", "Mit freundlichen Grüßen", "Dipl.-Ing. Katrin Lesjak, Projektleitung Stahlbau"]
    dok(PL + f"Nachtraege/Nachtrag_NT-{_nr}.{_art}", _art, "\n".join(_z), fusszeile=FUSS_AM)

# --- Montage- und Sicherheitskonzept (lang) ---------------------------------------------------
dok(PL + "Montage_und_Sicherheitskonzept.pdf", "pdf", "\n".join(KOPF_AM + [
    "", "# Montage- und Sicherheitskonzept", "",
    "| Bauvorhaben | Landesklinikum Murfeld, Fluchtstiege Trakt C |",
    "| Auftrag | LKM-2024-B-017, Projekt P-2024-022 |",
    "| Verfasser | Dipl.-Ing. Katrin Lesjak, Sandra Zmugg (Sicherheitsvertrauensperson) |",
    "| Stand | 30.09.2024, Fassung 2 |",
    "| Freigabe Klinikum | Ing. Bernhard Sattler, 02.10.2024 |",
    "",
    "## 1 Zweck",
    "Dieses Konzept beschreibt, wie die Stahlkonstruktion der Fluchtstiege an der Nordfassade des Traktes C montiert wird, ohne den Betrieb des Klinikums zu gefährden. Es ist Bestandteil der Unterweisung aller eingesetzten Personen und liegt im Baucontainer auf.",
    "Fassung 2 berücksichtigt die Anordnung des Klinikums vom 01.10.2024 (Aufstellung des Autokrans nur an Wochenenden) und ersetzt die Fassung 1 vom 12.09.2024 zur Gänze.",
    "",
    "## 2 Beteiligte und Erreichbarkeit",
    "| Funktion | Name | Telefon |",
    "| Projektleitung | Dipl.-Ing. Katrin Lesjak | 0664 555 2401 |",
    "| Montageleiter | Anton Gschier | 0664 555 2417 |",
    "| Sicherheitsvertrauensperson | Sandra Zmugg | 0664 555 2433 |",
    "| Technik und Bau Klinikum | Ing. Bernhard Sattler | 03452 555 4412 |",
    "| Portier (rund um die Uhr besetzt) | | 03452 555 4000 |",
    "| Stationsleitung Interne 2, Trakt C | DGKP Maria Trummer | 03452 555 4630 |",
    "| Hygienefachkraft | DGKP Silke Neuhold | 03452 555 4188 |",
    "",
    "## 3 Örtliche Verhältnisse",
    "Die Stiege steht an der Nordfassade des Traktes C zwischen den Fensterachsen 7 und 9. Im Erdgeschoß befindet sich dort der Eingang zur Internen Ambulanz, im 1. und 2. Obergeschoß die Bettenstationen Interne 1 und Interne 2, im 3. Obergeschoß Büros und der Besprechungsraum der Pflegedirektion.",
    "Unmittelbar vor der Fassade verläuft die Rettungszufahrt zur Notaufnahme im Trakt B. Sie ist 5,50 m breit. Nördlich davon liegt der Personalparkplatz P3, der für die Dauer der Montage zur Hälfte als Lager- und Kranstellfläche gesperrt wird (24 Stellplätze).",
    "===",
    "## 4 Ablauf der Montage",
    "| Schritt | Zeitraum | Tätigkeit | Gerät |",
    "| 1 | Do 17.10. und Fr 18.10. | Baustelle einrichten, Bauzaun, Ambulanzeingang mit Schutztunnel überbauen, Fundamente einmessen | Lkw mit Ladekran |",
    "| 2 | Sa 19.10. | Anlieferung, Stützen stellen, Lauf und Podeste Erdgeschoß bis 1. Obergeschoß | Autokran 60 t |",
    "| 3 | So 20.10. | Läufe und Podeste bis 2. Obergeschoß, Anschluss an die Decken | Autokran 60 t |",
    "| 4 | Mo 21.10. bis Fr 25.10. | Durchsteckanker im 2. Obergeschoß, Geländer und Stufen der unteren Geschoße, ohne Kran | Hubarbeitsbühne |",
    "| 5 | Sa 26.10. | Läufe und Podeste bis 3. Obergeschoß, Kopfverband | Autokran 60 t |",
    "| 6 | So 27.10. | Reserve bei Schlechtwetter, sonst Abrüsten des Krans | Autokran 60 t |",
    "| 7 | Mo 28.10. bis Do 31.10. | Durchsteckanker im 3. Obergeschoß, restliche Geländer, Beläge, Ausbesserung der Verzinkung | Hubarbeitsbühne |",
    "| 8 | Mo 04.11. | Räumung, Übergabe der Fläche P3 | |",
    "",
    "Am Allerheiligentag (Fr 01.11.) und am Wochenende danach wird nicht gearbeitet.",
    "",
    "## 5 Kran und Lasten",
    "Autokran 60 t des Kranverleihs Hödl, Aufstellung auf der Fläche P3 mit Abstützung auf Lastverteilplatten 1,5 x 1,5 m. Größte Einzellast: Podest mit Lauf 2. auf 3. Obergeschoß, 2,3 t bei 19 m Ausladung. Unter dem Parkplatz verläuft in 1,40 m Tiefe der Fernwärmekanal; die Stützen des Krans dürfen nur innerhalb der vom Klinikum markierten Flächen stehen.",
    "Über belegte Räume wird nicht geschwenkt. Lasten werden ausschließlich über die Fläche P3 und den eingezäunten Streifen vor der Fassade geführt. Bei Windgeschwindigkeiten über 12 m/s am Auslegerkopf wird der Kranbetrieb eingestellt.",
    "Der Kranführer und der Einweiser stehen über Funk in Verbindung. Einweiser ist ausschließlich der Montageleiter oder sein namentlich bestimmter Vertreter.",
    "===",
    "## 6 Rettungszufahrt",
    "Die Rettungszufahrt bleibt in voller Breite frei. Es werden dort weder Fahrzeuge abgestellt noch Material gelagert, auch nicht kurzzeitig. Muss ein Hub die Zufahrt queren, sperrt ein Posten mit Funkgerät die Zufahrt für höchstens drei Minuten; der Portier wird vor jedem solchen Hub angerufen und kann ihn untersagen. Ein Einsatzfahrzeug mit Blaulicht hat immer Vorrang: Die Last wird abgesetzt oder zurückgeschwenkt, der Posten gibt die Durchfahrt frei.",
    "Der Schutztunnel über dem Ambulanzeingang (Gerüstkonstruktion mit Bohlenbelag und Plane, lichte Breite 2,00 m, lichte Höhe 2,30 m) bleibt bis zur Übernahme stehen. Rollstühle und Liegen müssen ungehindert durchkommen.",
    "",
    "## 7 Zutritt, Ausweise, Verhalten im Haus",
    "Alle Monteure tragen die Zutrittskarte des Klinikums sichtbar. Der Zutritt zu den Stationen ist nur für die Arbeiten an den Durchsteckankern gestattet und nur in Begleitung einer vom Klinikum bestimmten Person. Im Haus gilt: saubere Überschuhe, Händedesinfektion beim Betreten der Station, keine Gespräche mit Patientinnen und Patienten über deren Befinden, kein Fotografieren.",
    "Rauchen ist auf dem gesamten Gelände verboten, ausgenommen die gekennzeichnete Raucherzone beim Wirtschaftshof. Toiletten und Waschgelegenheit stehen im Wirtschaftshof zur Verfügung, nicht in der Ambulanz.",
    "===",
    "## 8 Lärm und Erschütterungen",
    "Das Klinikum hat für die Arbeiten an und neben den Bettenstationen folgende Ruhezeiten festgelegt, die ohne Ausnahme gelten:",
    "| Zeit | Regelung |",
    "| 12:00 bis 14:00 Uhr | Mittagsruhe der Stationen: keine lärmintensiven Tätigkeiten |",
    "| vor 8:00 Uhr | keine lärmintensiven Tätigkeiten (Visite und Frühstück) |",
    "| nach 17:00 Uhr | keine lärmintensiven Tätigkeiten |",
    "| Samstag und Sonntag | Kranmontage zulässig; Schlagschrauber und Trennschleifer erst ab 9:00 Uhr |",
    "Lärmintensiv im Sinne dieser Regelung sind Kernbohrungen, Stemmen, Trennschleifen, Schlagschrauber und das Einschlagen von Ankern. Diese Tätigkeiten sind daher nur von 8:00 bis 12:00 Uhr und von 14:00 bis 17:00 Uhr erlaubt.",
    "Die Kernbohrungen für die Durchsteckanker werden der Stationsleitung am Vortag bis 15:00 Uhr mit Zimmernummer angekündigt. Die Stationsleitung kann einzelne Bohrungen verschieben, wenn in dem betroffenen Zimmer ein Patient in kritischem Zustand liegt. In diesem Fall wird an einer anderen Achse weitergearbeitet; Wartezeiten bis zu einer Stunde je Tag sind mit dem Nachtrag abgegolten.",
    "Gebohrt wird nass mit Absaugung. Auf der Innenseite fängt ein Staubschutzzelt aus Folie mit Unterdruckgerät den Bohrschlamm ab; Aufbau nach Anweisung der Hygienefachkraft.",
    "",
    "## 9 Brandschutz während der Montage",
    "Schweiß- und Trennarbeiten an der Fassade sind Heißarbeiten und bedürfen eines Freigabescheines des Klinikums, der täglich neu ausgestellt wird. Je Arbeitsstelle stehen zwei Feuerlöscher (6 kg Pulver und 9 l Schaum) bereit. Nach Ende der Heißarbeiten bleibt eine Brandwache eine Stunde an der Arbeitsstelle.",
    "Die bestehende Fluchtstiege an der Südseite des Traktes C bleibt während der gesamten Bauzeit uneingeschränkt benützbar. Die drei neuen Fluchttüren bleiben bis zur Übernahme der Stiege von innen versperrt und sind mit dem Schild »Kein Ausgang, Absturzgefahr« gekennzeichnet.",
    "===",
    "## 10 Absturzsicherung und persönliche Schutzausrüstung",
    "Die Läufe werden am Boden mit Montagegeländern versehen und so eingehoben. An offenen Podestkanten wird vor dem Betreten ein Seitenschutz angebracht. Wo das nicht möglich ist, sichern sich die Monteure mit Auffanggurt und Höhensicherungsgerät an den dafür vorgesehenen Anschlagösen der Stützen (Tragkraft je Öse 12 kN).",
    "Helm, Sicherheitsschuhe S3, Handschuhe und Warnweste sind auf der gesamten Baustelle zu tragen, Gehörschutz bei den in Abschnitt 8 genannten Tätigkeiten, Schutzbrille beim Trennen und Bohren.",
    "",
    "## 11 Notfälle",
    "Bei einem Arbeitsunfall: Notruf über den Portier (Durchwahl 4000), nicht über 144. Der Portier verständigt die Notaufnahme im Trakt B, die Erstversorgung erfolgt dort. Ersthelfer der Mannschaft: Anton Gschier und Kevin Draxler.",
    "Bei Brandalarm im Haus (Sirene und Durchsage): Arbeiten einstellen, Lasten absetzen, Kranausleger aus dem Bereich der Fassade schwenken, Sammelplatz beim Wirtschaftshof aufsuchen, Vollzähligkeit an den Portier melden.",
    "",
    "## 12 Unterweisung",
    "Jede eingesetzte Person wird vor Arbeitsbeginn von Sandra Zmugg anhand dieses Konzeptes unterwiesen und bestätigt das mit Unterschrift auf der Liste im Anhang. Leihpersonal und der Kranführer werden gleich behandelt. Die Unterweisung für die Mannschaft findet am 16.10.2024 um 14:00 Uhr im Werk statt, für den Kranführer am 19.10. vor Arbeitsbeginn.",
    "",
    "Sankt Veit am Forst, 30.09.2024",
    "K. Lesjak · S. Zmugg",
]), fusszeile="Achleitner Metallbau GmbH · Montage- und Sicherheitskonzept Fluchtstiege Trakt C · Fassung 2", titel="Montage- und Sicherheitskonzept")

dok(PL + "Pruefbericht_Fluchtweg.pdf", "scan", """
>> Prüfstelle für Brandschutz und Gebäudesicherheit Südsteiermark
>> Ing. Mag. Norbert Hasewend, allgemein beeideter Prüfer
>> Kaiserfeldgasse 5, 8010 Graz

# Prüfbericht B-2024-311

| Objekt | Landesklinikum Murfeld, Trakt C, zweite Fluchtstiege an der Nordfassade |
| Anlass | Schlussüberprüfung vor der Benützung laut Auflage 6 des Baubescheides vom 14.05.2024 |
| Begehung | 19.11.2024, 10:00 bis 12:15 Uhr |
| Teilnehmer | Ing. Bernhard Sattler (Klinikum), Brandschutzbeauftragter Josef Lienhart, Dipl.-Ing. Katrin Lesjak (Achleitner Metallbau), der Unterzeichnete |

## Geprüfte Punkte
| Nr. | Anforderung | Befund |
| 1 | Nutzbare Laufbreite mindestens 1,20 m | 1,22 m gemessen, erfüllt |
| 2 | Steigungsverhältnis höchstens 18/26 cm, gleichmäßig | 17,7/27,0 cm, erfüllt |
| 3 | Handlauf beidseitig, durchgehend, Höhe 90 bis 100 cm | 95 cm, erfüllt |
| 4 | Geländerhöhe mindestens 1,10 m, keine Leiterwirkung | 1,10 m, lotrechte Stäbe, erfüllt |
| 5 | Stufen und Podeste rutschhemmend, auch bei Nässe | Gitterroste mit gezahnten Tragstäben, erfüllt |
| 6 | Fluchttüren in Fluchtrichtung öffnend, mit Paniktürverschluss nach EN 1125 | drei Türen geprüft, erfüllt |
| 7 | Sicherheitsbeleuchtung auf allen Podesten, 1 Lux | im 3. Obergeschoß eine Leuchte ohne Funktion |
| 8 | Fluchtwegkennzeichnung innen und auf den Podesten | im 2. Obergeschoß fehlt das Schild über der Tür |
| 9 | Ausgang ins Freie führt auf gesicherte Fläche, Sammelplatz ausgeschildert | erfüllt |
| 10 | Leistungserklärung und statische Bestätigung der Ausführung | liegen vor |

## Beurteilung
Die Stiege entspricht dem bewilligten Projekt und den Anforderungen der OIB-Richtlinien 2 und 4. Die Punkte 7 und 8 betreffen nicht die Stahlkonstruktion, sondern die Elektro- und Beschilderungsarbeiten des Klinikums; sie sind binnen 14 Tagen zu erledigen und mir mit Lichtbild nachzuweisen.
!! Die Fluchtstiege wird mit heutigem Tag ohne Einschränkung zur Benützung freigegeben.
Die wiederkehrende Überprüfung ist alle fünf Jahre vorzunehmen, erstmals im November 2029.

Graz, 20.11.2024
Hasewend e.h.
""", guete="schlecht", stempel="Technik und Bau|zur Kenntnis|Sattler 22.11.", schrift="serif")

dok(PL + "Maengel_und_Restpunkte.xlsx", "xlsx", blaetter=[("Restpunkte", [
    ["Landesklinikum Murfeld, Fluchtstiege Trakt C: Mängel und Restpunkte nach Übernahme am 05.11.2024", None, None, None, None, None],
    ["Geführt von K. Lesjak, letzter Stand 02.12.2024", None, None, None, None, None],
    [],
    ["Nr.", "Geschoß", "Mangel / Restpunkt", "Gemeldet von", "Frist", "Status"],
    [1, "EG", "Zinkläufer und Tropfnasen an der Antrittsstufe, scharfkantig, verschleifen", "Sattler", "15.11.2024", "erledigt 08.11."],
    [2, "EG", "Fußplatte Stütze 3: Verguss ausgebrochen, nacharbeiten", "Lesjak", "15.11.2024", "erledigt 12.11."],
    [3, "1. OG", "Gitterrost am Anschlusspodest wippt, Klemme fehlt", "Lienhart", "15.11.2024", "erledigt 08.11."],
    [4, "1. OG", "Entwässerungsrinne vor der Fluchttür mit Bauschutt verlegt", "Sattler", "15.11.2024", "erledigt 08.11."],
    [5, "2. OG", "Gegenplatte im Gang Zimmer 214: Beschichtung zerkratzt, ausbessern in Weiß", "Trummer", "29.11.2024", "erledigt 26.11."],
    [6, "2. OG", "Handlauf am Podest: Stoß nicht verschliffen", "Lesjak", "15.11.2024", "erledigt 12.11."],
    [7, "3. OG", "Geländerfeld am Austritt: zwei Stäbe verbogen (Transportschaden), Feld tauschen", "Gschier", "13.12.2024", "Feld in der Verzinkerei"],
    [8, "3. OG", "Abdeckblech am Kopfverband fehlt", "Lesjak", "29.11.2024", "erledigt 26.11."],
    [9, "alle", "Ausbesserung der Verzinkung an den Montagestößen mit Zinkstaubfarbe, zweite Schicht", "Lesjak", "29.11.2024", "erledigt 26.11."],
    [10, "alle", "Typenschild und Schild »Stiege bei Schnee und Eis nicht geräumt« laut Klinikum", "Sattler", "13.12.2024", "offen, Text vom Klinikum fehlt"],
    [11, "außen", "Parkplatz P3: zwei Randsteine durch die Kranabstützung gebrochen", "Sattler", "13.12.2024", "offen, Angebot Baumeister angefordert"],
    [],
    ["Offen", 3, None, None, None, None],
    ["Erledigt", 8, None, None, None, None],
])], autor="K. Lesjak")

dok(PL + "neu (2).docx", "docx", """
# Aktenvermerk

| Datum | 14.10.2024, 15:20 Uhr |
| Gespräch | Telefonat K. Lesjak mit Ing. Sattler, danach mit dem Flugbetriebsleiter Hrn. Pichler |
| Betrifft | P-2024-022, Autokran und Hubschrauberlandeplatz |

Herr Sattler hat angerufen, weil dem Flugbetriebsleiter erst jetzt aufgefallen ist, dass unser Autokran an den beiden Wochenenden in der Anflugschneise zum Hubschrauberlandeplatz auf dem Dach des Traktes A steht. Der Ausleger reicht mit rund 34 m über die Höhe der Landeplattform hinaus.

Mit Herrn Pichler wurde Folgendes festgelegt:

1. An den Montagetagen (19., 20., 26. und 27.10.) melden wir uns um 6:45 Uhr beim Portier an. Der Portier gibt uns ein Funkgerät des Hauses, das auf dem Kanal der Flugeinweiser mithört.
2. Wird ein Hubschrauber angekündigt, bekommen wir über dieses Funkgerät die Durchsage »Anflug Christophorus«. Die Vorwarnzeit beträgt in der Regel acht bis zehn Minuten.
3. Bei dieser Durchsage wird die Last sofort abgesetzt, der Ausleger eingefahren und auf unter 15 m abgelegt, und zwar binnen fünf Minuten. Erst wenn der Portier »Platz frei« durchgibt, wird weitergearbeitet. Das gilt auch für den Abflug.
4. Hängt eine Last, die nicht in fünf Minuten sicher abgesetzt werden kann (Lauf beim Einfädeln), sagt Anton das sofort über Funk; der Hubschrauber weicht dann auf den Sportplatz aus. Das soll die Ausnahme bleiben.
5. An der Auslegerspitze muss die rote Hindernisbefeuerung eingeschaltet sein, auch bei Tag.
6. Stehzeiten aus diesem Grund verrechnen wir nicht gesondert, dafür akzeptiert das Klinikum die Reserve am Sonntag, 27.10., ohne Diskussion.

Herr Pichler schätzt, dass an einem Wochenende zwei bis vier Anflüge zu erwarten sind.

Weiter an: Anton Gschier, Kranverleih Hödl (Frau Hödl, mit der Bitte, den Kranführer vorab zu informieren). In das Sicherheitskonzept nehme ich das nicht mehr auf, die Fassung 2 ist schon freigegeben; dieser Vermerk wird bei der Unterweisung ausgeteilt.

K. L.
""", nn=True, autor="K. Lesjak")

dok(PL + "Planliste_Werkstattzeichnungen.xlsx", "xlsx", blaetter=[("Planliste", [
    ["Planliste P-2024-022 Fluchtstiege Trakt C", None, None, None, None, None],
    ["Geführt von D. Pölzl, Arbeitsvorbereitung", None, None, None, None, None],
    [],
    ["Plan Nr.", "Inhalt", "Index", "Datum", "Freigabe Prüfingenieur", "Freigabe Klinikum"],
    ["022-U01", "Übersicht, Ansichten und Schnitte 1:50", "D", "22.10.2024", "24.10.2024", "24.10.2024"],
    ["022-F01", "Fundament- und Ankerplan mit Lasten", "B", "19.08.2024", "02.09.2024", "03.09.2024"],
    ["022-W01", "Werkstattzeichnung Stützen HEB 200, Achsen 1 bis 4", "B", "02.09.2024", "16.09.2024", "nicht erforderlich"],
    ["022-W02", "Werkstattzeichnung Läufe Erdgeschoß bis 2. Obergeschoß", "B", "02.09.2024", "16.09.2024", "nicht erforderlich"],
    ["022-W03", "Werkstattzeichnung Läufe 2. bis 3. Obergeschoß, Kopfverband", "B", "02.09.2024", "16.09.2024", "nicht erforderlich"],
    ["022-W04", "Werkstattzeichnung Zwischenpodeste", "A", "26.08.2024", "16.09.2024", "nicht erforderlich"],
    ["022-W05", "Werkstattzeichnung Anschlusspodeste, Türbreite 1,25 m im 1. und 2. Obergeschoß", "D", "22.10.2024", "24.10.2024", "24.10.2024"],
    ["022-W06", "Werkstattzeichnung Geländer und Handläufe", "A", "09.09.2024", "nicht erforderlich", "18.09.2024"],
    ["022-D01", "Detail Deckenanschluss mit Verbundanker (Erdgeschoß, 1. Obergeschoß)", "A", "26.08.2024", "16.09.2024", "17.09.2024"],
    ["022-D02", "Detail Durchsteckanker mit Gegenplatte (2. und 3. Obergeschoß)", "C", "23.09.2024", "30.09.2024", "01.10.2024"],
    ["022-D03", "Detail Entwässerungsrinne und Schwelle Fluchttür", "B", "22.10.2024", "nicht erforderlich", "24.10.2024"],
    ["022-M01", "Montageplan mit Kranstandort und Hubfolge", "B", "30.09.2024", "nicht erforderlich", "02.10.2024"],
    [],
    ["Hinweis", "Gefertigt wird nur nach Plänen mit beiden Freigaben. Alte Indizes aus der Werkstatt einziehen (E. Hodžić)."],
])], autor="D. Pölzl")

dok(PL + "IMG_3310.jpg", "foto", """
!! LK Murfeld Trakt C - Naturmaß 10.9.
!! Gschier / Draxler

| Geschoß | OK Decke über Gelände | Wand |
| EG | + 0,42 | Beton |
| 1. OG | + 3,98 | Beton |
| 2. OG | + 7,54 | ZIEGEL !! |
| 3. OG | + 11,10 | ZIEGEL !! |

Dämmung 14 cm, Putz 2 cm.
Fensterachse 7 bis 9: 5,62 m licht.
Im 2. + 3. OG kein Beton hinter dem Putz, Probebohrung
3 x gemacht -> roter Staub. Verbundanker geht so nicht.
Katrin + Prüfing. verständigen!
Regenrohr bei Achse 8 muss versetzt werden (Spengler).
Blitzschutzableitung bei Achse 9 - wer hängt die um?
""", nn=True, pt=13.0)

# ===========================================================================
# P-2024-033  Weingut Tschermonegg: Verkostungspavillon, Stahl-Glas-Fassade
# ===========================================================================
WEINGUT = ["Weingut Tschermonegg", "Herrn Johann Tschermonegg", "Kogelberg 17", "8474 Rebenkogel"]
ABS_LACKNER = absender("Glas Lackner GmbH", "Isolierglas · Sicherheitsglas · Glasbau", "Gewerbestraße 2, 8471 Sulzgraben bei Murfeld",
                       "Tel. 03452 555 190 · auftrag@glas-lackner.example",
                       fuss="Glas Lackner GmbH · FN 956677 g · UID ATU95667788 · IBAN AT51 9999 3300 0061 2200")

POS_PAVILLON = [
    ("Werkplanung, prüffähige Statik für Tragwerk und Verglasung, Abstimmung mit dem Architekturbüro", 1, "pausch.", 12400.00),
    ("Stahltragwerk aus Rechteckhohlprofilen, sechs Rahmen im Abstand von 2,80 m, Dachträger mit Gefälle, feuerverzinkt und pulverbeschichtet, rund 8,6 t", 1, "pausch.", 46800.00),
    ("Pfosten-Riegel-Fassade als Aufsatzkonstruktion auf Stahlprofilen 60 x 140 mm, Ansichtsbreite 60 mm, mit Dreifach-Isolierverglasung laut Glasspezifikation des Architekten", 118.0, "m²", 690.00),
    ("Hebeschiebetür zweiflügelig 3,60 x 2,60 m, wärmegedämmt, in die Fassade eingebunden", 2, "Stk", 9800.00),
    ("Attikaverblechung und Dachrandprofil aus Aluminium, beschichtet wie Tragwerk", 46.0, "m", 165.00),
    ("Montage einschließlich Autokran, Glassauger und Hubarbeitsbühne", 1, "pausch.", 24500.00),
]
NETTO_PAVILLON = summe(POS_PAVILLON)

dok(PG + "Angebot_AN-2024-097_Pavillon.pdf", "pdf", rechnung(
    AM, "AN-2024-097", "08.07.2024", POS_PAVILLON, empf=WEINGUT, nummer_wort="Angebotsnummer",
    betreff="Angebot AN-2024-097: Verkostungspavillon, Stahlbau und Fassade",
    zeilen_kopf=["Bearbeiter: Markus Prettenthaler, Durchwahl 27"],
    vortext="Sehr geehrter Herr Tschermonegg, vielen Dank für den Nachmittag in Ihrem Weingarten und die Vorstellung des Entwurfs durch Frau Havel. Für den Verkostungspavillon am Kogelberg (Grundfläche 9,00 x 14,00 m, lichte Raumhöhe 3,20 m) bieten wir den Stahlbau und die Fassade wie folgt an:",
    schluss=["## Ausführung und Termine",
             "Bodenplatte, Dachaufbau mit Begrünung, Haustechnik und Innenausbau sind nicht Teil unseres Angebotes. Der außenliegende Sonnenschutz (Raffstore) wird vom Architekturbüro gesondert ausgeschrieben; die Konsolen dafür sehen wir an den Riegeln vor.",
             "Werkplanung ab Auftrag acht Wochen, Fertigung im Winter, Montage des Tragwerks im Jänner 2025, Verglasung im Februar und März 2025, sofern die Witterung es zulässt (Verklebung der Dichtungen nicht unter plus 5 °C).",
             "Zahlungsplan: 30 % Anzahlung, 30 % nach Montage des Tragwerks, 30 % nach Verglasung, 10 % nach Übernahme; 14 Tage netto.",
             "", *ANGEBOT_SCHLUSS, "",
             "Mit freundlichen Grüßen", "Markus Prettenthaler, Projektleitung Geländer und Fassaden"]), fusszeile=FUSS_AM)

dok(PG + "Minutes_Design_Meeting_03.pdf", "pdf", """
>> Studio Havel & Byrne Architects
>> Trubarjeva 41, 1000 Ljubljana · studio@havel-byrne.example

# Tasting Pavilion Tschermonegg: Minutes of Design Meeting No. 3

| Date and venue | 12 September 2024, 10:00 to 12:30, winery office, Kogelberg 17 |
| Present | Johann Tschermonegg (client), Nina Havel and Conor Byrne (architects), Markus Prettenthaler and Dominik Pölzl (Achleitner Metallbau, steel and façade), Franz Lackner (Glas Lackner, glazing) |
| Apologies | structural engineer (written comments received) |
| Minutes by | Conor Byrne |

These minutes are issued in English as agreed at the kick-off; a German summary will follow for the client. Please raise any objections within one week.

## 3.1 Colour of the steelwork
Three powder-coated samples were viewed outside against the vineyard. The client and the architects agreed on DB 703 (dark iron mica grey, fine texture) for all visible steel including the mullions, transoms and roof edge trim. The originally proposed RAL 9005 jet black was rejected because it showed every fingerprint and looked too hard next to the old press house. Achleitner to order the powder from their usual supplier and to send a coated reference plate 300 x 300 mm to the studio for the record.
Action: Achleitner, by 27 September.

## 3.2 Mullion size
The engineer confirmed that the façade mullions can be reduced from 60 x 160 mm to 60 x 140 mm if the corner posts remain at 100 x 140 mm. Face width stays at 60 mm throughout. Mr Prettenthaler pointed out that the smaller section leaves only 12 mm for the cable duct of the blinds; the electrician must be told.
Action: architects to inform the electrical designer.

## 3.3 Sliding doors
The client wants both sliding doors to open towards the terrace side so that the room can be opened along 7.2 m in summer. The threshold shall be flush (max. 15 mm) for wheelchair access. Achleitner to check drainage of the flush threshold with the door manufacturer.
Action: Achleitner, by 4 October.

## 3.4 Roof drainage
The green roof drains to the north via two internal downpipes inside the corner posts. Mr Pölzl noted that the posts are galvanised inside and that an inner PE pipe DN 70 is required; the architects agreed. Emergency overflows through the parapet, two no., 100 x 60 mm.

## 3.5 Glazing
Mr Lackner presented the glass build-ups. The specification will be revised (Rev B) to include the bird-protection print on the two façades facing the orchard. The client asked for the lowest possible reflection; samples of the solar-control coating will be shown at the next meeting.
Action: architects to issue Rev B by 20 September.

## 3.6 Programme
Shop drawings for approval by 31 October. Steel erection planned for calendar week 3 of 2025, glazing from week 8. The client stressed that the pavilion must be ready for the spring tasting on 26 April 2025.

Next meeting: 10 October 2024, 10:00, same venue.
""", fusszeile="Studio Havel & Byrne Architects · Project 2406 Tasting Pavilion · Minutes DM-03", schrift="serif")

# --- Glasspezifikation des Architekten (englisch, lang) ----------------------------------------
dok(PG + "Glazing_Specification_Rev_B.pdf", "pdf", """
>> Studio Havel & Byrne Architects
>> Trubarjeva 41, 1000 Ljubljana · studio@havel-byrne.example

# Glazing Specification

| Project | 2406 Tasting Pavilion, Tschermonegg Winery, Kogelberg |
| Document | SP-04 Glazing, Revision B |
| Date | 20 September 2024 |
| Issued to | Achleitner Metallbau GmbH (façade contractor), Glas Lackner GmbH (glass supplier), structural engineer, client |
| Supersedes | Revision A of 2 August 2024 |

## 1 Scope
This specification covers all glass in the external envelope of the pavilion: the stick-system curtain wall on four sides, the two lift-and-slide doors and the fixed light above the entrance. It defines the glass build-ups, the performance to be achieved, the permitted tolerances and the requirements for installation and testing. Internal glass (bar front, mirror) is not included.
The façade contractor is responsible for the structural design of the glass and its fixings and shall submit calculations for approval before ordering. Where the calculation requires thicker panes than those listed in section 3, the thicker pane governs and the contractor shall inform the architect; thinner panes are not permitted.

## 2 Standards
EN 1279 (insulating glass units), EN 12150 (thermally toughened safety glass), EN 14179 (heat-soak tested toughened glass), EN 14449 (laminated safety glass), EN 12600 (pendulum test), EN 13830 (curtain walling), ÖNORM B 3716 parts 1 to 5 (glass in building), ÖNORM B 5320 (installation of windows and doors), OIB Guideline 4 (safety in use) and OIB Guideline 6 (energy).

## 3 Summary of changes in Revision B
Bird-protection print added to glass type GT-01 on the east and south façades (section 4.4). Solar-control coating changed to a neutral, low-reflection product (section 4.2). Warranty period for the edge seal extended from five to ten years (section 9).
===
## 4 Glass types

## 4.1 GT-01: curtain wall, standard panes
Triple insulating glass unit, nominal pane size 1,340 x 3,150 mm, 28 no.

| Layer | Build-up |
| Outer pane | 8 mm thermally toughened safety glass, heat-soak tested, solar-control coating on face 2 |
| Cavity 1 | 16 mm, argon 90 %, warm-edge spacer, black |
| Middle pane | 6 mm float glass, heat-strengthened where required by thermal stress analysis |
| Cavity 2 | 16 mm, argon 90 %, warm-edge spacer, black |
| Inner pane | 8.8 mm laminated safety glass (2 x 4 mm, 0.76 mm PVB), low-e coating on face 5 |

Total thickness 54.8 mm, weight approx. 56 kg/m², i.e. about 236 kg per standard pane.

## 4.2 Performance of GT-01
| Property | Requirement |
| Thermal transmittance Ug | not more than 0.6 W/m²K |
| Total solar energy transmittance g | not more than 0.35 |
| Light transmittance | not less than 60 % |
| External light reflectance | not more than 12 % |
| Colour rendering index Ra | not less than 94 |
| Sound reduction Rw | not less than 38 dB |

The solar-control coating shall be neutral in colour. Green or blue tints in reflection are not acceptable. A sample 600 x 600 mm of the complete unit shall be approved by the architect and the client on site in daylight before production.

## 4.3 GT-02: lift-and-slide doors
Triple insulating glass unit as GT-01, but with outer and inner pane both in laminated safety glass 8.8 mm, because the doors are a traffic area on both sides. Pane size approx. 1,700 x 2,450 mm, 4 no. The door manufacturer confirms the permitted glass weight per leaf (max. 400 kg).
===
## 4.4 Bird-protection print (east and south façades only)
The pavilion stands at the edge of an orchard with a known population of song birds. On the east and south façades the outer pane of GT-01 shall carry a ceramic screen print on face 1: dots 9 mm in diameter in a 90 mm grid, colour light grey, covering less than 1 % of the surface. The pattern shall be tested and rated "highly effective" according to the Austrian standard ONR 191040. The print is not required on the north and west façades, where the roof overhang and the pergola shade the glass.

## 4.5 GT-03: fixed light above the entrance
Double insulating glass unit, 6 mm toughened / 16 mm argon / 8.8 mm laminated, Ug not more than 1.1 W/m²K, with opaque enamel on face 2 in the colour of the steelwork (DB 703). 1 no., 2,740 x 620 mm. This pane conceals the roller-shutter box of the entrance.

## 5 Edges and processing
All edges of toughened and laminated panes ground (arrissed edges are not sufficient). No holes or notches in any pane. Spacer bars shall line up at the corners; visible butt joints of the spacer are permitted only at the bottom edge. The edge seal shall be UV-resistant silicone, because the glazing rebate is ventilated and partly exposed at the roof edge.
The stamp for toughened glass shall be placed in the bottom left corner as seen from inside, max. 20 mm from the edges, so that it is covered by the pressure plate.

## 6 Tolerances and visual quality
| Item | Permitted |
| Pane dimensions | plus or minus 2 mm |
| Squareness (difference of diagonals) | 3 mm |
| Offset of panes within a unit | 2 mm |
| Overall bow | 2 mm per metre |
| Roller-wave distortion of toughened glass | 0.10 mm, measured over 300 mm |
| Edge dip | 0.25 mm |

Visual quality is assessed according to the guideline of the Austrian glass trade association, from a distance of 2 m, in diffuse daylight, at right angles to the pane. Because the client attaches great importance to an undisturbed view of the vineyard, roller waves shall run horizontally in all panes; this must be stated on the order to the toughening plant.
===
## 7 Installation
Setting blocks of hard plastic (Shore A 70), length 100 mm, at 100 mm from each corner; blocks shall support all three panes of the unit. No timber blocks. The glazing rebate shall be drained and ventilated to the outside at every transom.
Panes shall be stored upright on A-frames, protected from sun (thermal stress in stacked coated glass) and from rain. Units with damaged edges or with moisture in the cavity shall not be installed.
Lifting only with vacuum lifters with at least four suction pads and a redundant vacuum circuit, rated for the pane weight with a safety factor of 2. Before each lift the surface must be dry and free of dust. No lifting at wind speeds above 8 m/s or at temperatures below minus 5 °C.
Pressure plates shall be tightened to the torque stated by the system supplier (5 Nm unless stated otherwise), starting from the centre of each pane edge. Gaskets shall be cut 2 % over length and vulcanised or glued at the corners; gluing only at temperatures above plus 5 °C.

## 8 Testing on site
After completion of each façade a water-tightness test shall be carried out on site following EN 13051 (spray bar, 5 l/min per metre, 30 minutes). At least one test per façade, the positions to be chosen by the architect and to include a corner post and a door head. Any leak shall be repaired and the test repeated on the same area and on one additional area.
The façade contractor shall record the tests with photographs and hand over a signed test report.
===
## 9 Warranty
The glass supplier shall warrant the insulating glass units against failure of the edge seal (condensation or dust inside the cavity) for ten years from handover. For the ceramic print and the enamel the warranty against fading and peeling is likewise ten years. Thermal breakage of the middle pane within five years shall be replaced free of charge unless caused by the user, for example by stickers, blinds mounted close to the glass or furniture placed directly against it.
Breakage during transport, storage and installation is at the risk of the façade contractor until handover.

## 10 Spare glass
One spare unit of GT-01 without print shall be delivered with the main consignment and stored by the client in the press house. The delivery time for replacement units is typically seven weeks; the spare unit is intended to bridge this period in case of breakage during the tasting season.

## 11 Documents to be submitted
1. Structural calculation of all glass types, including climatic loads at 380 m above sea level.
2. Thermal stress analysis for the middle pane, considering the green-roof overhang and partial shading by the pergola.
3. Declaration of performance and CE marking for all units.
4. Heat-soak test records for each furnace batch.
5. Test certificate for the bird-protection print.
6. Cleaning and maintenance instructions in German for the client.

Ljubljana, 20 September 2024
Nina Havel, architect
""", fusszeile="Studio Havel & Byrne Architects · Project 2406 · SP-04 Glazing · Rev B", titel="SP-04 Glazing Specification", schrift="serif")

dok(PG + "scan_0077.pdf", "scan", "\n".join(ABS_LACKNER["kopf"] + [""] + EMPF + [
    "", ">> Auftragsbestätigung Nr. 2024-11-0412", ">> Sulzgraben, 18.11.2024", ">> Ihre Bestellung vom 13.11.2024, Hr. Feldhofer", ">> Kommission: Pavillon Tschermonegg",
    "", "# Auftragsbestätigung", "",
    "Wir danken für Ihren Auftrag und bestätigen wie folgt:",
    "",
    "| Pos. | Bezeichnung | Stück | Fläche m² | Preis je m² | Gesamt EUR |",
    "| 1 | 3-fach-Isolierglas Typ GT-01, 8 ESG-H Sonnenschutz / 16 Ar / 6 Float / 16 Ar / 8.8 VSG, Ug 0,6, Format 1.340 x 3.150 mm | 16 | 67,54 | 236,00 | 15.939,44 |",
    "| 2 | wie Pos. 1, jedoch Außenglas mit keramischem Punktraster (Vogelschutz) auf Ebene 1 | 12 | 50,65 | 268,00 | 13.574,20 |",
    "| 3 | 3-fach-Isolierglas Typ GT-02 für Hebeschiebetüren, außen und innen 8.8 VSG, Format 1.700 x 2.450 mm | 4 | 16,66 | 281,00 | 4.681,46 |",
    "| 4 | 2-fach-Isolierglas Typ GT-03 mit Emaillierung im Ton DB 703, Format 2.740 x 620 mm | 1 | 1,70 | 198,00 | 336,60 |",
    "| 5 | Reserveeinheit wie Pos. 1 | 1 | 4,22 | 236,00 | 995,92 |",
    "| 6 | Heißlagerungsprüfung (Heat-Soak-Test) mit Protokoll je Ofencharge | 1 | | pauschal | 680,00 |",
    "",
    ">> Summe netto: 36.207,62 EUR",
    ">> abzüglich 3 % Objektrabatt: - 1.086,23 EUR",
    ">> Auftragswert netto: 35.121,39 EUR",
    ">> zuzüglich 20 % USt: 7.024,28 EUR",
    "",
    "## Lieferung",
    "Liefertermin: KW 8/2025, in zwei Teillieferungen (Pos. 1, 3, 4 und 5 am 17.02.2025, Pos. 2 wegen des Siebdrucks am 24.02.2025). Fixmaßbestellung; Änderungen der Formate sind nach dem 29.11.2024 nicht mehr möglich.",
    "Die Anlieferung erfolgt frei Baustelle Kogelberg auf unseren A-Gestellen aus Stahl, Entladung durch Ihren Kran. Unser Fahrer hilft nicht beim Abladen.",
    "",
    "## Leihgestelle",
    "Die Gestelle bleiben unser Eigentum. Sie sind uns binnen 21 Kalendertagen ab Lieferung leer und besenrein zur Abholung zu melden. Nach Ablauf dieser Frist berechnen wir je Gestell und Kalendertag eine Miete von 9,50 EUR netto. Für nicht retournierte oder beschädigte Gestelle stellen wir den Wiederbeschaffungswert von 780,00 EUR je Stück in Rechnung. Geliefert werden voraussichtlich drei Gestelle.",
    "",
    "## Zahlung",
    "40 % bei Auftragsbestätigung, Rest 30 Tage nach Lieferung netto. Glasbruch nach der Übergabe an Ihren Kranführer geht zu Lasten des Bestellers.",
    "",
    "Mit freundlichen Grüßen",
    "Franz Lackner",
]), fusszeile=ABS_LACKNER["fuss"], stempel="EINGELANGT|20. Nov. 2024|Einkauf JF", nn=True)

dok(PG + "Dokument2.docx", "docx", """
# Schadensprotokoll Glasbruch

| Projekt | P-2024-033, Verkostungspavillon Weingut Tschermonegg |
| Datum, Uhrzeit | Mittwoch, 26.02.2025, etwa 10:40 Uhr |
| Ort | Südfassade, Feld S4 (viertes Feld von der Ecke Südost) |
| Aufgenommen von | Markus Prettenthaler, am selben Tag um 13:00 Uhr auf der Baustelle |
| Beteiligte | Anton Gschier, Kevin Draxler, Matthias Ornig, Kranführer der Fa. Hödl |

## Hergang
Beim Einbau der Scheibe S4 (Typ GT-01 mit Vogelschutzdruck, 1.340 x 3.150 mm, rund 236 kg) hing die Scheibe am Vakuumheber mit vier Saugtellern am Kranhaken. Beim Einschwenken in den Falz löste sich der obere linke Saugteller. Die Scheibe kippte etwa 10 cm, schlug mit der unteren Kante auf die Klotzung und dann gegen den Riegel. Das Außenglas (ESG) zerfiel sofort in Krümel, das mittlere Glas brach, das innere Verbundglas blieb als Ganzes stehen. Die Scheibe wurde am Heber abgelassen und gesichert.
Verletzt wurde niemand. Kevin Draxler stand innen am Falz und hat Glaskrümel abbekommen; er trug Schutzbrille und Helm.

## Ursache
Der Vakuumheber (Leihgerät, Seriennummer VH-600-2291) zeigte vor dem Hub den vollen Unterdruck an. An der Scheibe war in der Früh Reif; die Oberfläche wurde abgewischt, war aber im Bereich des oberen linken Saugtellers vermutlich noch feucht. Außentemperatur um 10:40 Uhr plus 2 °C. Die Spezifikation des Architekten verlangt eine trockene, staubfreie Oberfläche vor jedem Hub.
Der zweite Vakuumkreis hat gehalten, sonst wäre die Scheibe abgestürzt.

## Schaden
| Pos. | Schaden | Betrag netto EUR |
| 1 | Ersatzscheibe GT-01 mit Punktraster laut Preis Glas Lackner | 1.131,00 |
| 2 | Expresszuschlag des Glaslieferanten | 340,00 |
| 3 | Entsorgung, Reinigung des Kiesbetts vor der Fassade | 180,00 |
| 4 | Zweiter Kraneinsatz für den Einbau der Ersatzscheibe (halber Tag) | 620,00 |
| 5 | Kratzer am Riegel, Ausbesserung der Beschichtung | 150,00 |
| | Summe | 2.421,00 |

## Maßnahmen
1. Feld S4 wurde provisorisch mit einer OSB-Platte und Folie geschlossen.
2. Die unbedruckte Reserveeinheit kann nicht verwendet werden, weil an der Südfassade der Vogelschutzdruck vorgeschrieben ist.
3. Ersatz ist bei Glas Lackner bestellt; zugesagt für den 02.04.2025.
4. Ab sofort werden Scheiben vor dem Ansaugen mit dem Heißluftgebläse getrocknet. Unter plus 3 °C wird nicht verglast.
5. Meldung an die Murfelder Versicherung (Montageversicherung) durch Petra Kaltenegger. Der Selbstbehalt beträgt 1.000,00 EUR.
6. Herr Tschermonegg wurde von mir noch am selben Tag verständigt. Der Termin der Frühjahrsverkostung ist nicht gefährdet.

M. Prettenthaler, 26.02.2025
""", nn=True, autor="M. Prettenthaler")

dok(PG + "Mappe1.xlsx", "xlsx", blaetter=[
    ("Kalkulation", [
        ["Vorkalkulation Pavillon Tschermonegg (AN-2024-097), M. Prettenthaler, 04.07.2024", None, None, None],
        [],
        ["Kostenart", "Menge", "Satz EUR", "Betrag EUR"],
        ["Stahl Tragwerk, Hohlprofile und Bleche (8,6 t)", 8.6, 1732.56, 14900.00],
        ["Fassadensystem: Aufsatzprofile, Dichtungen, Pressleisten, Deckschalen", 118, 180.51, 21300.00],
        ["Isolierverglasung (Richtpreis Glas Lackner vom 28.06.)", 118, 327.97, 38700.00],
        ["Hebeschiebetüren, Zukauf fertig verglast", 2, 6600.00, 13200.00],
        ["Aluminiumblech Attika, Zuschnitt und Kantung", 46, 67.39, 3100.00],
        ["Verzinkung und Pulverbeschichtung Tragwerk", 8.6, 930.23, 8000.00],
        ["Fertigungsstunden Werkstatt", 480, 58.00, 27840.00],
        ["Montagestunden", 310, 64.00, 19840.00],
        ["Statik und Glasstatik (Fremdleistung)", 1, 9500.00, 9500.00],
        ["Kran, Hubarbeitsbühne, Vakuumheber (Miete)", 1, 4920.00, 4920.00],
        ["Summe Herstellkosten", None, None, 161300.00],
        [],
        ["Verwaltungs- und Vertriebsgemeinkosten", "11,0 %", None, 17743.00],
        ["Zwischensumme Selbstkosten", None, None, 179043.00],
        ["Wagnis und Gewinn", "7,4 %", None, 13249.18],
        ["Kalkulierter Angebotspreis netto", None, None, 192292.18],
        ["Angebotssumme laut AN-2024-097 (Einheitspreise gerundet)", None, None, NETTO_PAVILLON],
        [],
        ["Vermerk GA", "Unter 7 % Wagnis und Gewinn geben wir das nicht her, das Glasrisiko liegt bei uns. Nachlass höchstens 1,5 %, wenn er sofort unterschreibt."],
    ]),
    ("Stunden", [
        ["Stundenschätzung Werkstatt", None, None],
        [],
        ["Arbeitsgang", "Stunden", "Anmerkung"],
        ["Zuschnitt und Bohren", 70, "Säge und Bohranlage"],
        ["Rahmen heften und schweißen", 190, "Sichtnähte, verschliffen"],
        ["Fassadenpfosten mit Aufsatzprofil vorbereiten", 120, "Gewindebolzen setzen"],
        ["Attika und Kleinteile", 60, None],
        ["Probezusammenbau einer Ecke", 40, "auf Wunsch der Architekten"],
        ["Summe", 480, None],
    ]),
], nn=True, autor="M. Prettenthaler")

dok(PG + "Praesentation1.pptx", "pptx", folien=[
    ("Verkostungspavillon Tschermonegg", ["Bauablauf Stahl und Glas", "Besprechung mit dem Bauherrn am 09.01.2025", "Achleitner Metallbau GmbH"]),
    ("Wo wir stehen", ["Werkpläne am 08.11.2024 von Architekten und Statiker freigegeben", "Tragwerk gefertigt, verzinkt und beschichtet (DB 703)",
                       "Probeecke im Werk am 12.12.2024 von Frau Havel abgenommen", "Bodenplatte vom Baumeister am 20.12.2024 übergeben"]),
    ("Montage Tragwerk", ["KW 3: sechs Rahmen und Dachträger, zwei Tage mit Autokran", "KW 4: Trapezblech und Dachaufbau durch den Dachdecker",
                          "Zufahrt über den Hohlweg nur mit dem kleinen Kran möglich, Gewicht höchstens 26 t", "Bitte den Traktor und die Bütten vom Vorplatz wegstellen"]),
    ("Fassade und Glas", ["KW 5 bis 7: Pfosten-Riegel-Fassade, Dichtungen, Entwässerung", "KW 8 und 9: Verglasung, 34 Scheiben, die schwerste wiegt 270 kg",
                          "Verglast wird nur bei trockenem Wetter über plus 3 °C", "KW 10: Hebeschiebetüren, Attika, Abdichtung zum Gründach"]),
    ("Was wir von Ihnen brauchen", ["Baustrom 32 A beim Presshaus", "Lagerplatz für drei Glasgestelle, eben und befestigt, etwa 25 m²",
                                    "Zufahrt an den Glasliefertagen frei von Besuchern und Lieferanten", "Ansprechperson vor Ort, wenn Sie beim Rebschnitt sind"]),
    ("Termine bis zur Frühjahrsverkostung", ["Dichtheitsprüfung der Fassade: KW 11", "Übergabe an den Innenausbau: 17.03.2025", "Förmliche Übernahme: 11.04.2025",
                                             "Frühjahrsverkostung: 26.04.2025"]),
], nn=True, autor="M. Prettenthaler")

dok(PG + "Uebergabeprotokoll_Pavillon.pdf", "pdf", "\n".join(KOPF_AM + [
    "", "# Protokoll der förmlichen Übernahme", "",
    "| Bauvorhaben | Verkostungspavillon Weingut Tschermonegg, Kogelberg 17 |",
    "| Projekt | P-2024-033 |",
    "| Datum | 11.04.2025, 15:00 bis 16:45 Uhr |",
    "| Anwesend | Johann und Theresia Tschermonegg, Arch. Nina Havel, Markus Prettenthaler, Gerhard Achleitner |",
    "",
    "## Feststellungen",
    "Tragwerk, Fassade, Türen und Attika wurden gemeinsam besichtigt. Die Ersatzscheibe im Feld S4 wurde am 03.04.2025 eingebaut; ein Farbunterschied zu den Nachbarscheiben ist nicht erkennbar. Die Hebeschiebetüren lassen sich mit einer Hand bewegen, die Schwelle ist 12 mm hoch.",
    "Der Bericht über die Prüfung der Schlagregendichtheit, die Leistungserklärungen, die Protokolle der Heißlagerung und die Reinigungsanleitung wurden übergeben. Die Reserveeinheit steht auf einem Holzgestell im Presshaus.",
    "",
    "## Mängel und offene Punkte",
    "| Nr. | Beschreibung | Frist |",
    "| 1 | Deckschale am Eckpfosten Nordwest nicht eingerastet, steht 3 mm vor | 25.04.2025 |",
    "| 2 | Silikonfuge zwischen Attikablech und Fassade an der Westseite unsauber, auf 2 m neu ziehen | 25.04.2025 |",
    "| 3 | Scheibe N7: Saugerabdruck von außen sichtbar bei Gegenlicht, nach Reinigung durch die Fachfirma nochmals beurteilen | 09.05.2025 |",
    "| 4 | Griff der östlichen Hebeschiebetür hat Spiel | 25.04.2025 |",
    "",
    "## Vereinbarungen",
    "Die Übernahme erfolgt mit heutigem Tag. Gewährleistung drei Jahre bis 11.04.2028, auf den Randverbund der Isoliergläser zehn Jahre laut Erklärung des Glaslieferanten.",
    "Frau Havel hält fest, dass die Architekten mit der Ausführung der Sichtnähte und der Probeecke sehr zufrieden sind und das Projekt für einen Stahlbaupreis einreichen möchten. Achleitner Metallbau stimmt der Veröffentlichung von Fotos zu.",
    "Die letzte Rate von 10 % wird nach Erledigung der Punkte 1, 2 und 4 fällig.",
    "",
    "J. Tschermonegg e.h. · N. Havel e.h. · M. Prettenthaler e.h.",
]), fusszeile=FUSS_AM)

dok(PG + "Pruefung_Fassade_Wasser.docx", "docx", """
# Bericht über die Prüfung der Schlagregendichtheit

| Projekt | P-2024-033, Verkostungspavillon Tschermonegg |
| Prüfung | Dichtheitsprüfung der Pfosten-Riegel-Fassade am Bau in Anlehnung an EN 13051 |
| Datum | 13.03.2025 und Wiederholung am 18.03.2025 |
| Durchgeführt von | Markus Prettenthaler, Kevin Draxler; Zeugin: Arch. Nina Havel (13.03.) |

## Verfahren
Sprührohr mit Düsen im Abstand von 400 mm, 250 mm vor der Fassade, Wassermenge 5 Liter je Minute und Meter, Dauer 30 Minuten je Prüffeld. Beobachtung von innen mit Handlampe, zusätzlich Löschpapier an den Riegelenden.

## Prüffelder und Ergebnis am 13.03.2025
| Feld | Lage | Ergebnis |
| N3/N4 | Nordfassade, Regelfeld mit Riegelstoß | dicht |
| O1 | Ostfassade, Eckpfosten Nordost mit innenliegendem Fallrohr | dicht |
| S6 | Südfassade, Sturz über der Hebeschiebetür | Wassereintritt nach 11 Minuten am linken Riegelende, etwa ein Esslöffel in 30 Minuten |
| W2 | Westfassade, Regelfeld am Dachrand | dicht |

## Ursache und Behebung bei Feld S6
Am Anschluss des Riegels über der Tür war das Dichtstück der inneren Dichtebene um etwa 4 mm zu kurz geschnitten; das Wasser lief aus dem Falz nicht in den Pfosten ab, sondern nach innen. Dichtstück am 14.03. getauscht, Stoß mit Dichtkleber versiegelt, Entwässerungsöffnung im Pfosten kontrolliert.

## Wiederholung am 18.03.2025
| Feld | Lage | Ergebnis |
| S6 | Südfassade, Sturz über der Hebeschiebetür (Wiederholung) | dicht |
| S2 | Südfassade, zusätzliches Feld laut Spezifikation | dicht |
| W5 | Sturz über der zweiten Hebeschiebetür, auf Wunsch der Architektin | dicht |

## Beurteilung
Nach der Behebung sind alle geprüften Felder dicht. Die Riegelanschlüsse über beiden Türen wurden vorsorglich gleich ausgeführt. Lichtbilder Nr. 1 bis 14 liegen im Projektordner.

M. Prettenthaler
""", autor="M. Prettenthaler", kopfzeile="Achleitner Metallbau GmbH · Projekt P-2024-033")

# ===========================================================================
# P-2025-004  Autohaus Pichlmaier: Vordach und Werbepylon
# ===========================================================================
PICHLMAIER = ["Autohaus Pichlmaier GmbH", "z. Hd. Frau Christina Pichlmaier", "Grazer Straße 201", "8472 Sankt Veit am Forst"]

POS_AUTOHAUS = [
    ("Vordach über dem Schauraumeingang, Stahlkonstruktion aus IPE 240 an vier Stützen, 18,00 x 4,50 m, feuerverzinkt und pulverbeschichtet, Eindeckung mit Verbundsicherheitsglas 2 x 8 mm auf Punkthaltern", 1, "pausch.", 38600.00),
    ("Entwässerung des Vordaches über eine Kastenrinne aus Edelstahl mit zwei Fallrohren in den Stützen", 1, "pausch.", 3450.00),
    ("Werbepylon, Höhe 9,00 m, Querschnitt 2,20 x 0,45 m, Stahlrohrrahmen feuerverzinkt mit Verkleidung aus Aluminium-Verbundplatten, vorbereitet für Leuchtkästen", 1, "Stk", 17900.00),
    ("Fundament für den Pylon samt Ankerkorb, Aushub und Wiederherstellung der Pflasterung", 1, "pausch.", 6200.00),
    ("Statik für Vordach und Pylon, Einreichunterlagen für die Bauanzeige", 1, "pausch.", 3800.00),
    ("Montage einschließlich Autokran und Hubarbeitsbühne", 1, "pausch.", 9400.00),
]
NETTO_AUTOHAUS = summe(POS_AUTOHAUS)

dok(PA + "Angebot_AN-2025-006_Vordach_Pylon.pdf", "pdf", rechnung(
    AM, "AN-2025-006", "20.01.2025", POS_AUTOHAUS, empf=PICHLMAIER, nummer_wort="Angebotsnummer",
    betreff="Angebot AN-2025-006: Vordach und Werbepylon",
    zeilen_kopf=["Bearbeiter: Markus Prettenthaler, Durchwahl 27"],
    vortext="Sehr geehrte Frau Pichlmaier, vielen Dank für das Gespräch am 13.01.2025 in Ihrem Schauraum. Nach den Gestaltungsvorgaben Ihres Markenherstellers (Handbuch für Händlerbetriebe, Ausgabe 2024) bieten wir Vordach und Pylon wie folgt an:",
    schluss=["## Ausführung und Termine",
             "Die Leuchtkästen, die Folierung mit dem Markenzeichen und der Elektroanschluss kommen vom Werbetechniker des Herstellers und sind nicht enthalten. Wir stimmen die Befestigungspunkte mit ihm ab.",
             "Lieferzeit zehn Wochen ab Freigabe der Werkpläne. Die Montage dauert vier Arbeitstage; der Schauraumeingang bleibt über den Seiteneingang erreichbar.",
             "Zahlungsplan: 40 % bei Auftrag, 60 % nach Montage; 14 Tage netto, bei Zahlung binnen 8 Tagen 2 % Skonto.",
             "", *ANGEBOT_SCHLUSS, "",
             "Mit freundlichen Grüßen", "Markus Prettenthaler, Projektleitung Geländer und Fassaden"]), fusszeile=FUSS_AM)

dok(PA + "Auftragsbestaetigung_AB-2025-004.docx", "docx", "\n".join(KOPF_AM + [""] + PICHLMAIER + [
    "", ">> Sankt Veit am Forst, 10.02.2025", "",
    "# Auftragsbestätigung AB-2025-004: Vordach und Werbepylon", "",
    "Sehr geehrte Frau Pichlmaier,",
    "herzlichen Dank für Ihren Auftrag vom 06.02.2025, den wir auf Grundlage unseres Angebotes AN-2025-006 gern bestätigen.",
    f"Auftragssumme: {eur(NETTO_AUTOHAUS)} EUR netto abzüglich des vereinbarten Abschlages von 1.350,00 EUR, somit {eur(NETTO_AUTOHAUS - 1350)} EUR netto, das sind {eur((NETTO_AUTOHAUS - 1350) * 1.2)} EUR einschließlich Umsatzsteuer.",
    "Gegenüber dem Angebot wurde Folgendes geändert:",
    "1. Das Vordach wird auf Ihren Wunsch um ein Feld verkürzt und misst nun 15,00 x 4,50 m; dafür entfällt eine Stütze vor dem Werkstatttor. Der Preisunterschied ist im Abschlag berücksichtigt.",
    "2. Der Pylon rückt um 3,50 m nach Osten an die Grundgrenze zur Grazer Straße, damit er von beiden Fahrtrichtungen sichtbar ist. Der Abstand zur Fahrbahnkante beträgt dann 4,20 m; die Zustimmung der Straßenverwaltung holen Sie ein.",
    "3. Farbton für Vordach und Pylonrahmen: RAL 9006 Weißaluminium laut Händlerhandbuch.",
    "Termine: Werkpläne zur Freigabe bis 28.02.2025, Montage in der KW 17 (22. bis 25.04.2025). Den genauen Tag für den Kran stimmen wir zwei Wochen vorher mit Ihrem Werkstattleiter Herrn Schober ab, damit die Kundenparkplätze rechtzeitig frei sind.",
    "Die Anzahlung von 40 % stellen wir Ihnen in den nächsten Tagen in Rechnung.",
    "",
    "Mit freundlichen Grüßen",
    "Markus Prettenthaler · Mag. Sabine Achleitner-Roth",
]), fusszeile=FUSS_AM, autor="M. Prettenthaler")

dok(PA + "Statik_Pylon_Kurzbericht.pdf", "pdf", """
>> Ziviltechnikerbüro Dipl.-Ing. Wolfgang Harrer
>> Schillerplatz 9, 8010 Graz · Tel. 0316 555 718

# Statischer Kurzbericht: Werbepylon Autohaus Pichlmaier

| Auftraggeber | Achleitner Metallbau GmbH, P-2025-004 |
| Projektnummer | 25-014 |
| Datum | 03.03.2025 |

## 1 Bauwerk
Freistehender Werbepylon, Höhe über Gelände 9,00 m, Ansichtsfläche 2,20 m breit, Tiefe 0,45 m. Tragkonstruktion: zwei Stiele aus Rechteckhohlprofil 250 x 150 x 8 mm, S355J2H, im Abstand von 1,60 m, durch Riegel 100 x 100 x 5 mm im Abstand von 1,50 m zu einem Rahmen verbunden. Verkleidung aus Aluminium-Verbundplatten 4 mm auf Hutprofilen. Eigengewicht samt Leuchtkästen 1,45 t.

## 2 Einwirkungen
Maßgebend ist die Windlast. Standort Sankt Veit am Forst, Basisgeschwindigkeitsdruck 0,39 kN/m², Geländekategorie III (Ortsrand), Böengeschwindigkeitsdruck in 9 m Höhe 0,71 kN/m². Kraftbeiwert für die frei stehende Tafel 1,8. Daraus ergibt sich eine Windkraft von 25,3 kN auf die Breitseite mit einem Hebelarm von 4,95 m, ferner die Ausmitte von einem Viertel der Breite laut EN 1991-1-4, Abschnitt 7.4.
Anprall von Fahrzeugen ist nicht angesetzt; der Pylon steht hinter einem 15 cm hohen Randstein und erhält zwei Rammschutzbügel.

## 3 Nachweise der Stahlkonstruktion
| Bauteil | Beanspruchung (Bemessungswert) | Ausnutzung |
| Stiele am Fußpunkt | Biegung 94 kNm je Stiel | 0,71 |
| Riegel | Querkraft 11 kN | 0,22 |
| Fußplatte 30 mm, je Stiel vier Anker M27 8.8 | Zug je Anker 118 kN | 0,64 |
| Verformung am Kopf unter häufiger Windlast | 41 mm, das ist h/220 | zulässig h/150 |

## 4 Fundament
Blockfundament aus Beton C25/30, 3,00 x 1,60 m im Grundriss, Dicke 1,20 m, Unterkante 1,40 m unter Gelände (frostfrei), bewehrt mit Matten Q335 oben und unten sowie Bügeln um den Ankerkorb. Kippnachweis: Sicherheit 1,62, erforderlich 1,50. Größte Bodenpressung an der Kante 148 kN/m², zulässig laut Baugrundauskunft der Gemeinde (sandiger Kies) 250 kN/m².
Liegen im Bereich des Fundamentes Leitungen, ist das Fundament zu verschieben, nicht zu verkleinern.

## 5 Hinweise
Die Leuchtkästen dürfen zusammen nicht mehr als 280 kg wiegen. Jede Vergrößerung der Ansichtsfläche (Fahnen, Transparente) ist unzulässig. Die Anker sind nach dem Ausrichten mit Kontermuttern zu sichern und die Fußplatte mit Vergussmörtel zu unterfüllen.

Graz, 03.03.2025
Dipl.-Ing. Wolfgang Harrer
""", fusszeile="ZT Harrer · Projekt 25-014 · Werbepylon Pichlmaier")

dok(PA + "IMG_4127.jpg", "foto", """
!! Pichlmaier Pylon - Fundament
!! Mi 9.4.25, Draxler / Ornig + Minibagger Fa. Grabner

Aushub 7:30 begonnen, Pflaster vorher aufgenommen
und auf Palette gestapelt (42 Stk.).
Bei 0,60 m Erdkabel quer durch die Grube -
war in keinem Plan! Kabel durchtrennt.
Hofbeleuchtung + Schranke beim Gebrauchtwagenplatz
ohne Strom. Hr. Schober hat Elektriker geholt
(Elektro Waltl), Kabel um 11:15 geflickt, Muffe gesetzt.
Markus hat mit Harrer telefoniert: Fundament 0,80 m
Richtung Gebäude verschoben, Größe bleibt.
Kabel liegt jetzt neben dem Fundament, mit Sand
abgedeckt + Warnband.
Aushub fertig 14:00, Sohle 1,40 m, Kies, trocken.
Ankerkorb gesetzt, eingemessen. Beton kommt Do 7:00 (4 m³).
Elektrikerrechnung geht an uns -> Versicherung?
""", nn=True, pt=13.0)

dok(PA + "Fax_Freigabe_Werkplan.pdf", "scan", """
>> Autohaus Pichlmaier GmbH
>> Grazer Straße 201, 8472 Sankt Veit am Forst
>> Telefax 03453 555 612

!! TELEFAX an Achleitner Metallbau, Hrn. Prettenthaler
!! 2 Seiten einschließlich dieser · 05.03.2025

Sehr geehrter Herr Prettenthaler,

anbei der Werkplan 004-U01 Index A mit unseren Anmerkungen zurück. Grundsätzlich freigegeben, bitte Folgendes noch berücksichtigen:

1. Der Importeur verlangt beim Vordach eine Durchfahrtshöhe von mindestens 3,20 m, weil die neuen Transporter mit Hochdach 3,05 m hoch sind. In Ihrem Plan sind 3,00 m eingetragen. Bitte die Stützen entsprechend verlängern.
2. Die Glasplatten sollen nicht klar, sondern mit einer weißen Punktbedruckung (Bedruckungsgrad 40 %) ausgeführt werden, damit man das Laub darauf nicht sieht. Was kostet das mehr?
3. Am Pylon brauchen wir unten eine versperrbare Revisionsöffnung 40 x 60 cm für den Trafo der Leuchtkästen. Der Werbetechniker (Fa. Lichtwerk Kaiser) schickt Ihnen die Maße.
4. Die Montage bitte nicht am Freitag, 25.04. - da haben wir die Frühjahrsausstellung mit Probefahrten und der Hof muss frei sein. Montag bis Donnerstag ist recht.

Mein Mann meint, die Regenrinne sollte größer sein als gezeichnet, im Sommer 2024 ist uns beim alten Vordach zweimal das Wasser übergegangen. Bitte schauen Sie sich das an.

Mit freundlichen Grüßen
Christina Pichlmaier
""", guete="fax", stempel="ERLEDIGT|Index B am 11.03.|MP")

# ===========================================================================
# Fragen (40): (Frage, Pfad, Art)
# ===========================================================================
_BTB = PH + "Bautagesberichte/"
_NT = PL + "Nachtraege/"

FRAGEN = [
    # --- wortgleich (6) ---
    ("Behinderungsanzeige Fundamente Achsen 7 bis 9 Ankerkörbe nicht betoniert", PH + "Behinderungsanzeige_2024-08-26.pdf", "wortgleich"),
    ("Schadensprotokoll Glasbruch Vakuumheber Saugteller Südfassade", PG + "Dokument2.docx", "wortgleich"),
    ("Bemusterung Balkonfüllung Lochung Rv 5-8 Variante A", PW + "Dokument4.docx", "wortgleich"),
    ("Ultraschallprüfung Stumpfnähte Untergurt Anzeige nicht zulässig", PS + "scan_0412.pdf", "wortgleich"),
    ("Materialauszug Hallenzubau Stützen HEA 300 Rahmenriegel IPE 500 Gewicht", PH + "Mappe2.xlsx", "wortgleich"),
    ("Auftragsschreiben Fußgängersteg Gemeinderat einstimmig beschlossen Handlaufbeleuchtung nicht beauftragt", PS + "Auftragsschreiben_Gemeinde_2023-10-23.pdf", "wortgleich"),
    # --- umschrieben (10) ---
    ("Wie lange kommt kein Pkw vorbei, während die Brücke hineingehoben wird?", PS + "Montageanweisung_Einhub.docx", "umschrieben"),
    ("Wo beschwert sich jemand, dass es an den Brüstungen schon nach ein paar Monaten braun herunterrinnt?", PW + "scan_0101.pdf", "umschrieben"),
    ("Was verrechnet uns der Glaser, wenn wir seine Böcke nicht rechtzeitig zurückgeben?", PG + "scan_0077.pdf", "umschrieben"),
    ("Bis wann müssen wir beim Anbau des Frächters noch für Fehler geradestehen?", PH + "Abnahmeprotokoll_Halle.pdf", "umschrieben"),
    ("Was müssen wir beim Spital tun, sobald der Notarzt aus der Luft kommt?", PL + "neu (2).docx", "umschrieben"),
    ("Mit welchem Aufschlag haben wir das Glashaus für den Winzer durchgerechnet?", PG + "Mappe1.xlsx", "umschrieben"),
    ("Wann sind wir beim dritten Block mit dem Anschrauben der Brüstungen dran?", PW + "Terminplan_Montage.xlsx", "umschrieben"),
    ("Welche Leitung haben wir bei der Reklamesäule vom Kfz-Händler erwischt?", PA + "IMG_4127.jpg", "umschrieben"),
    ("Hat der Sachverständige die Nottreppe beim Krankenhaus genehmigt oder gab es Einwände?", PL + "Pruefbericht_Fluchtweg.pdf", "umschrieben"),
    ("An welchem Tag wird der neue Bachübergang aufgemacht und wer sorgt für die Bewirtung?", PS + "mail_koeberl_eroeffnung.txt", "umschrieben"),
    # --- nummer (4) ---
    ("MKF-01", PH + "Mehrkosten_Fundamente.docx", "nummer"),
    ("NA-2024-007-01", PW + "Nachtragsangebot_Sichtschutz.pdf", "nummer"),
    ("Schmelze 482913", PH + "scan_0058.pdf", "nummer"),
    ("Angebot AN-2024-012", PS + "Zusatzauftrag_Schwingungstilger.pdf", "nummer"),
    # --- tippfehler (4) ---
    ("statik pylon fundamnt windlast pichlmeier", PA + "Statik_Pylon_Kurzbericht.pdf", "tippfehler"),
    ("restpunkte fluchtstige klinikum maengel offen", PL + "Maengel_und_Restpunkte.xlsx", "tippfehler"),
    ("planlist werkstattzeichnugen trakt c index freigabe", PL + "Planliste_Werkstattzeichnungen.xlsx", "tippfehler"),
    ("dichtheitspruefg fassade pavilion schlagregn", PG + "Pruefung_Fassade_Wasser.docx", "tippfehler"),
    # --- serie (8) ---
    ("In welcher Baubesprechung Sonnleiten wurde festgelegt, dass die Geländer zuerst bei Haus B und erst dann bei Haus A montiert werden?", PW + "Baubesprechung_03_2024-04-09.docx", "serie"),
    ("Baubesprechung Sonnleiten, in der der Diebstahl der Geländerelemente aus dem Lager besprochen wurde", PW + "Baubesprechung_07_2024-06-04.pdf", "serie"),
    ("Protokoll Wohnanlage Sonnleiten: Bauherr entscheidet sich im Stiegenhaus für Handlauf aus Edelstahl, Mehrpreis je Laufmeter", PW + "Baubesprechung_02_2024-03-26.pdf", "serie"),
    ("Bautagesbericht Halle Kernstock von dem Tag, an dem der Kran wegen Sturmböen abgestellt werden musste", _BTB + "scan_0033.pdf", "serie"),
    ("An welchem Montagetag bei Kernstock hat das Arbeitsinspektorat die Baustelle kontrolliert?", _BTB + "IMG_2291.jpg", "serie"),
    ("Aufmaß Sonnleiten für das Haus mit den breiteren Balkonen an der Südseite, Summe Balkongeländer", PW + "Aufmass_Haus_C.xlsx", "serie"),
    ("Nachtrag Fluchtstiege Landesklinikum: Zuschläge für Samstags- und Sonntagsarbeit, Kran zum Wochenendtarif", _NT + "Nachtrag_NT-02.docx", "serie"),
    ("Welcher Nachtrag beim Landesklinikum betrifft das Netz gegen Tauben und den Tropfschutz?", _NT + "Nachtrag_NT-04.docx", "serie"),
    # --- lang (5) ---
    ("Wie viel gibt die Brücke nach, wenn lauter Leute draufstehen?", PS + "Statik_Steg_Forstbach_23-087.pdf", "lang"),
    ("Wie lange muss das Gerippe beim Frächter aushalten, wenn drinnen alles brennt?", PH + "LV_Stahltragwerk_ausgepreist.pdf", "lang"),
    ("Wann dürfen wir neben den Krankenzimmern Krach machen?", PL + "Montage_und_Sicherheitskonzept.pdf", "lang"),
    ("Wo hat sich beim Rundgang durch die Siedlung einer blutig gekratzt?", PW + "Uebernahme_Maengelliste_2024.pdf", "lang"),
    ("Wie viel behält sich der Bauträger für künftige Reklamationen ein und womit kriegen wir es früher heraus?", PW + "Auftragsschreiben_RW-SO-14-2024.pdf", "lang"),
    # --- fremdsprache (3) ---
    ("Bis zu welcher Windgeschwindigkeit dürfen die Scheiben beim Pavillon mit dem Sauger gehoben werden?", PG + "Glazing_Specification_Rev_B.pdf", "fremdsprache"),
    ("Darf der Regalbauer seine Regale an unseren Hallenstützen bei Kernstock festmachen?", PH + "email_northbay_racking.txt", "fremdsprache"),
    ("Which defects were recorded when the footbridge was handed over to the municipality?", PS + "Abnahmeprotokoll_Steg_2024-05-07.pdf", "fremdsprache"),
]
