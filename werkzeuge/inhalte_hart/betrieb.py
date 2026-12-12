"""Bereich Betrieb: Organisation, Qualitätsmanagement, IT, Fuhrpark, Werkstatt und Posteingang.

Serien: Werkstattbesprechungen nach Kalenderwoche (8), Arbeitsanweisungen AA-01 bis AA-07 (7),
Schweißer-Prüfungsbescheinigungen (5), Kalibrierscheine (4), Begutachtungen nach § 57a (4).
Lange Dokumente: QM-Handbuch, Brandschutzordnung, Auditbericht, IT-Betriebshandbuch,
Fuhrparkordnung und die englische Betriebsanleitung der Plasmaschneidanlage.
Alles ist frei erfunden.
"""
from .basis import AM, EMPF, KOPF_AM, absender, brief, dok

O = "Organisation/"
Q = "QM/"
IT = "IT/"
F = "Fuhrpark/"
W = "Werkstatt/"
S = "Scans/"
EING = "EINGELANGT|{}|Achleitner Metallbau"
KOPF = "\n".join(KOPF_AM)

# ===========================================================================
# Organisation
# ===========================================================================
dok(O + "Organigramm_2024.pdf", "pdf", KOPF + """

# Organigramm und Zuständigkeiten

>> Stand: 08.01.2024, freigegeben von G. Achleitner

!! Geschäftsführung
Gerhard Achleitner, Geschäftsführer und Eigentümer. Vertretung nach außen, Kalkulationsfreigabe ab 50.000 EUR, Personalentscheidungen.
Mag. Sabine Achleitner-Roth, kaufmännische Leitung, Prokuristin. Finanzen, Verträge, Versicherungen, Personalwesen.

!! Technik
Ing. Thomas Wurzinger, technischer Leiter, verantwortliche Schweißaufsichtsperson nach EN ISO 14731. Stellvertretende Schweißaufsicht: Elvir Hodžić.
Dipl.-Ing. Katrin Lesjak, Projektleitung Stahlbau (Hallen, Tragwerke, Stege).
Markus Prettenthaler, Projektleitung Geländer und Fassaden.
Dominik Pölzl, IT und Arbeitsvorbereitung (Stücklisten, Zuschnittoptimierung, NC-Programme).

!! Fertigung und Montage
Elvir Hodžić, Werkstattleiter, Halle 1 und 2 in der Industriestraße. Ihm unterstehen 19 Facharbeiter und 3 Lehrlinge.
Franz Wippel, Vorarbeiter Pulverbeschichtung und Lager am Standort Bahnhofstraße 31 (5 Mitarbeiter).
Anton Gschier, Obermonteur. Drei Montagepartien mit zusammen 11 Monteuren.

!! Verwaltung
Petra Kaltenegger, Buchhaltung. Monika Stradner, Lohnverrechnung und Personal. Jürgen Feldhofer, Einkauf. Roswitha Temmel, Sekretariat und Empfang.

!! Beauftragte
| Aufgabe | Person | Vertretung |
| Qualitätsmanagement (ISO 9001, EN 1090) | Sandra Zmugg | Ing. Thomas Wurzinger |
| Sicherheitsvertrauensperson | Sandra Zmugg | Anton Gschier |
| Brandschutzbeauftragter | Elvir Hodžić | Franz Wippel |
| Ersthelfer Halle 1 und 2 | Christoph Reinisch, Roswitha Temmel | Stefan Kowald |
| Ersthelfer Bahnhofstraße | Franz Wippel | Ivana Petrović |
| Abfallbeauftragter | Jürgen Feldhofer | Elvir Hodžić |
| Datenschutzkoordination | Mag. Sabine Achleitner-Roth | Dominik Pölzl |
| Lehrlingsausbilder | Elvir Hodžić | Christoph Reinisch |
| Kranbeauftragter und Anschlagmittel | Manfred Trummer | Elvir Hodžić |

Die Sicherheitsfachkraft und die Arbeitsmedizinerin werden extern über das Präventionszentrum Murfeld gestellt (Begehung zweimal jährlich).
""", fusszeile=AM["fuss"])


def _besprechung(kw: str, datum: str, zeit: str, anwesend: str, fehlt: str, punkte: list[tuple[str, list[str]]],
                 aufgaben: list[tuple[str, str, str]], naechste: str) -> str:
    z = [KOPF, "", f"# Werkstattbesprechung KW {kw}/2024", "", f">> Protokoll Nr. WB-2024-{kw}",
         f"Datum und Ort: {datum}, Besprechungsraum Halle 1, {zeit}",
         f"Anwesend: {anwesend}", f"Entschuldigt: {fehlt}", "Protokoll: Sandra Zmugg", ""]
    for nr, (titel, abs_) in enumerate(punkte, 1):
        z.append(f"## {nr}. {titel}")
        z += abs_
        z.append("")
    z += ["## Aufgaben aus dieser Besprechung", "| Nr. | Aufgabe | Wer | Bis |"]
    for nr, (was, wer, bis) in enumerate(aufgaben, 1):
        z.append(f"| {nr} | {was} | {wer} | {bis} |")
    z += ["", f"Nächste Werkstattbesprechung: {naechste}. Das Protokoll hängt am Schwarzen Brett in Halle 1 und liegt im Ordner Organisation/Besprechungen.",
          "Einwände gegen das Protokoll bitte binnen drei Arbeitstagen an S. Zmugg."]
    return "\n".join(z)


_STAMM = "E. Hodžić, Ing. T. Wurzinger, S. Zmugg, A. Gschier, D. Pölzl, F. Wippel, C. Reinisch"
BESP = O + "Besprechungen/"

dok(BESP + "Werkstattbesprechung_KW06_2024.docx", "docx", _besprechung(
    "06", "Montag, 05.02.2024", "06:45 bis 07:35 Uhr", _STAMM + ", J. Feldhofer", "Dipl.-Ing. K. Lesjak (Baustelle)",
    [("Arbeitssicherheit", [
        "Keine Unfälle seit der letzten Besprechung. Ein Splitter im Auge (Schleifarbeit ohne Brille, Halle 2) wurde vom Ersthelfer ausgespült, kein Arztbesuch nötig. Hodžić erinnert: Schutzbrille auch bei kurzen Arbeiten.",
        "Die Hallenheizung bei Tor 2 ist seit Donnerstag ausgefallen (Brennerstörung am Dunkelstrahler). Der Kundendienst kommt am Mittwoch. Bis dahin bleibt Tor 2 geschlossen, Anlieferungen über Tor 1."]),
      ("Auslastung und Termine", [
        "Zuschnitt für die Lagerhalle Kernstock (P-2024-015) beginnt in dieser Woche: 46 Stützen HEA 240 und 22 Binder IPE 400. Das Material ist am Freitag vollständig eingelangt.",
        "Für den Steg Forstbach (P-2023-041) sind noch die Geländerpfosten zu heften. Montagetermin unverändert KW 9.",
        "Wegen des engen Termins bei Kernstock wird am Samstag, 17.02., eine freiwillige Schicht von 06:00 bis 12:00 Uhr gefahren. Bisher gemeldet: 7 Mann."]),
      ("Maschinen und Werkzeug", [
        "An der Bandsäge sind in drei Wochen vier Sägebänder gerissen, immer an der Schweißstelle. Vermutung: Charge fehlerhaft. Feldhofer reklamiert beim Lieferanten und bestellt als Ersatz zehn Bimetallbänder 5.450 x 41 mm mit Zahnung 3/4 bei einem zweiten Händler.",
        "Der Akku-Schlagschrauber Nr. 14 ist verschwunden. Bitte in den Montagebussen nachsehen."]),
      ("Allfälliges", [
        "Die neue Kaffeemaschine im Aufenthaltsraum wird von der Firma gestellt, die Bohnen zahlt weiterhin die Kaffeekassa (Reinisch)."])],
    [("Sägebänder reklamieren, Ersatz bestellen", "Feldhofer", "07.02."),
     ("Liste Samstagschicht 17.02. fertigstellen", "Hodžić", "12.02."),
     ("Kundendienst Hallenheizung einweisen", "Wippel", "07.02."),
     ("Schlagschrauber Nr. 14 suchen, sonst Verlust melden", "Gschier", "09.02.")],
    "Montag, 04.03.2024, 06:45 Uhr"), autor="Sandra Zmugg")

dok(BESP + "Werkstattbesprechung_KW10_2024.docx", "docx", _besprechung(
    "10", "Montag, 04.03.2024", "06:45 bis 07:40 Uhr", _STAMM + ", Dipl.-Ing. K. Lesjak", "J. Feldhofer (Urlaub)",
    [("Arbeitssicherheit", [
        "Keine Unfälle. Die Begehung mit der Sicherheitsfachkraft am 27.02. hat zwei Punkte ergeben: Der Verbandskasten in Halle 2 war unvollständig (wurde aufgefüllt), und vor dem Elektroverteiler in Halle 1 standen Paletten. Der Bereich ist jetzt gelb schraffiert und bleibt frei.",
        "An den Schweißplätzen 3 und 4 werden in KW 11 neue Absaugarme montiert. Die Plätze sind am Dienstag und Mittwoch gesperrt, die Arbeiten werden auf Platz 5 und 6 verlegt."]),
      ("Auslastung und Termine", [
        "Die Verzinkerei Obersteier hat die Stützen für Kernstock mit sechs Werktagen Verspätung zurückgeliefert (Kesselrevision). Die Montage verschiebt sich dadurch von KW 11 auf KW 12. Lesjak hat den Kunden verständigt, der Kran ist umbestellt.",
        "Der Steg Forstbach ist montiert, die Abnahme mit der Gemeinde ist für 14.03. angesetzt.",
        "Balkone Sonnleiten Haus 1: Die Konsolen sind fertig geschweißt und gehen am Donnerstag zum Verzinken."]),
      ("Lehrlinge", [
        "Lukas Ferstl tritt im Juni zur Lehrabschlussprüfung an. Er bekommt ab sofort jeden Freitagnachmittag zwei Stunden für das Prüfstück (Schweißkonstruktion mit Passung). Betreuung: Reinisch.",
        "Die beiden Lehrlinge im ersten Lehrjahr wechseln im April für vier Wochen in die Pulverbeschichtung."]),
      ("Ordnung", [
        "Im Schrottcontainer landen wieder Edelstahlreste und verzinkte Abschnitte gemischt mit Schwarzstahl. Der Verwerter hat deshalb bei der letzten Abholung nur den Mischschrottpreis gezahlt. Ab sofort gilt: blauer Container Schwarzstahl, grüner Container Edelstahl, Gitterbox verzinkt."])],
    [("Kunden Kernstock schriftlich über neuen Montagetermin informieren", "Lesjak", "05.03."),
     ("Schweißplätze 3 und 4 räumen", "Reinisch", "11.03."),
     ("Beschriftung der Schrottcontainer erneuern", "Wippel", "08.03."),
     ("Prüfstück Ferstl: Zeichnung und Material bereitstellen", "Reinisch", "08.03.")],
    "Dienstag, 02.04.2024, 06:45 Uhr (Montag ist Feiertag)"), autor="Sandra Zmugg")

dok(BESP + "Werkstattbesprechung_KW14_2024.pdf", "pdf", _besprechung(
    "14", "Dienstag, 02.04.2024", "06:45 bis 07:30 Uhr", _STAMM + ", J. Feldhofer", "A. Gschier (Montage Kernstock)",
    [("Arbeitssicherheit", [
        "Keine Unfälle. Beim Stapler (Diesel, 3,5 t) sind die Gabelzinken an der Ferse um mehr als zehn Prozent abgenutzt. Laut Prüfer dürfen sie so nicht weiterverwendet werden. Der Stapler bleibt bis zum Tausch für Lasten über 1,5 t gesperrt, ein Hinweisschild hängt am Lenkrad.",
        "Die jährliche Unterweisung für Kranbediener findet am 11.04. um 13:00 Uhr statt (Trummer)."]),
      ("Auslastung und Termine", [
        "Fertigungsstart für die Fluchtstiege Landesklinikum, Trakt C (P-2024-022): Wangen und Podeste zuerst, dann die Stufen aus Gitterrost. Die Werkstattzeichnungen Index C liegen freigegeben vor. Achtung: Ausführungsklasse EXC2, Schweißnähte der Wangen zu 10 Prozent magnetpulvergeprüft.",
        "Kernstock: Tragwerk steht, es fehlen die Windverbände in Achse 7. Rest diese Woche."]),
      ("Pulverbeschichtung", [
        "Wippel berichtet: Der Ofen zeigt am Regler 190 Grad, die Messfahrt mit dem Datenlogger hat im hinteren Drittel aber nur 171 Grad ergeben. Zwei Chargen Geländer für Sonnleiten haben den Gitterschnitt nicht bestanden und wurden nachbeschichtet. Der Hersteller prüft am 08.04. die Umluftklappe. Bis dahin wird nur die vordere Ofenhälfte belegt.",
        "Die Pulverreste RAL 7016 Feinstruktur reichen noch für etwa 300 m²."]),
      ("Urlaubsplanung", [
        "Die Urlaubswünsche für Juli bis September sind bis Freitag, 19.04., bei Frau Stradner abzugeben. Wer später kommt, nimmt, was übrig ist."])],
    [("Neue Gabelzinken bestellen und Tausch beauftragen", "Feldhofer", "05.04."),
     ("Termin Ofenhersteller begleiten, Messprotokoll ablegen", "Wippel", "08.04."),
     ("Teilnehmerliste Kranunterweisung", "Trummer", "10.04."),
     ("Prüfumfang Fluchtstiege mit Prüffirma abstimmen", "Wurzinger", "12.04.")],
    "Montag, 06.05.2024, 06:45 Uhr"), fusszeile=AM["fuss"])

dok(BESP + "Werkstattbesprechung_KW19_2024.docx", "docx", _besprechung(
    "19", "Montag, 06.05.2024", "06:45 bis 07:50 Uhr", _STAMM + ", M. Prettenthaler, M. Trummer", "D. Pölzl (Schulung)",
    [("Arbeitssicherheit", [
        "Beinahe-Unfall am Donnerstag, 02.05., in Halle 1: Beim Wenden eines Binders (rund 900 kg) mit dem 5-t-Kran ist eine Rundschlinge an einer scharfen Flanschkante eingerissen. Der Binder ist etwa 20 cm auf die Böcke abgesackt, niemand stand im Gefahrenbereich. Ursache: kein Kantenschutz, die Schlinge hatte außerdem schon einen Schnitt im Mantel.",
        "Sofortmaßnahme: Trummer prüft bis Mittwoch alle Rundschlingen und Hebebänder. Beschädigte werden zerschnitten und entsorgt. Kantenschoner liegen ab sofort in der roten Kiste beim Kranschalter. Wer ohne Kantenschutz an scharfen Kanten anschlägt, wird vom Kran abgezogen.",
        "Zmugg trägt den Vorfall in das Verzeichnis der Beinahe-Unfälle ein und bespricht ihn bei der nächsten Unterweisung."]),
      ("Auslastung und Termine", [
        "Sonnleiten, Haus 2: Bei 14 Geländerfeldern der Stiegenhäuser stimmt die Feldlänge nicht (Naturmaß nach Estrich um 35 mm kürzer als im Plan). Die Felder werden in der Werkstatt gekürzt und neu beschichtet. Prettenthaler klärt mit dem Bauherrn, wer die Mehrkosten trägt. Künftig wird erst nach dem Naturmaß gefertigt.",
        "Fluchtstiege Klinikum: Wangen fertig, Prüfung durch die Prüffirma am 15.05."]),
      ("Maschinen und Werkzeug", [
        "Die neuen Gabelzinken sind montiert, der Stapler ist wieder voll freigegeben.",
        "Die Kappsäge für Aluprofile läuft unrund, Lager wird diese Woche getauscht."])],
    [("Alle Rundschlingen und Hebebänder prüfen, Liste an Zmugg", "Trummer", "08.05."),
     ("20 Kantenschoner nachbestellen", "Feldhofer", "10.05."),
     ("Mehrkosten Geländer Haus 2 mit Raiffbau klären", "Prettenthaler", "17.05."),
     ("Beinahe-Unfall in Unterweisung aufnehmen", "Zmugg", "31.05.")],
    "Montag, 03.06.2024, 06:45 Uhr"), autor="Sandra Zmugg")

dok(BESP + "Werkstattbesprechung_KW23_2024.pdf", "pdf", _besprechung(
    "23", "Montag, 03.06.2024", "06:45 bis 07:35 Uhr", _STAMM + ", J. Feldhofer, Dipl.-Ing. K. Lesjak", "niemand",
    [("Arbeitssicherheit", [
        "Keine Unfälle. Wegen der angekündigten Hitze wird der Arbeitsbeginn in der Werkstatt von Montag, 17.06., bis Freitag, 30.08., auf 06:00 Uhr vorverlegt, Arbeitsende 14:30 Uhr, freitags 12:00 Uhr. Die Montagepartien regeln den Beginn mit dem Obermonteur je Baustelle. Mineralwasser steht in beiden Hallen im Kühlschrank bereit.",
        "Die Hallentore bleiben bei Schweißarbeiten mit Schutzgas trotzdem nur einen Spalt offen, sonst gibt es Poren."]),
      ("Überwachungsaudit", [
        "Das Überwachungsaudit ISO 9001 und EN 1090 findet am 18. und 19.06. statt. Der Auditor geht am ersten Tag durch die Werkstatt. Bitte bis dahin: Prüfplaketten an Schweißgeräten und Messmitteln kontrollieren, abgelaufene Messmittel bei Zmugg abgeben, Schweißanweisungen an den Arbeitsplätzen auf den aktuellen Stand bringen, Elektrodenköcher einschalten.",
        "Zusatzwerkstoffe ohne Chargenaufkleber werden vor dem Audit aus dem Verkehr gezogen."]),
      ("Maschinen und Werkzeug", [
        "Die Druckluftanlage verliert über das Wochenende rund 2 bar. Bei der Lecksuche wurden bisher drei undichte Kupplungen in Halle 2 gefunden. Der Kompressor läuft dadurch etwa eine Stunde am Tag unnötig.",
        "Die Säulenbohrmaschine hat einen neuen Not-Halt bekommen."]),
      ("Allfälliges", [
        "Lukas Ferstl hat die Lehrabschlussprüfung mit gutem Erfolg bestanden. Gratulation, die Jause am Freitag geht auf die Firma."])],
    [("Aushang neue Arbeitszeiten Sommer", "Zmugg", "07.06."),
     ("Messmittel und Plaketten kontrollieren", "Zmugg, Reinisch", "14.06."),
     ("Schweißanweisungen an den Plätzen tauschen", "Wurzinger", "14.06."),
     ("Lecksuche Druckluft Halle 1 und Bahnhofstraße", "Wippel", "21.06.")],
    "Montag, 01.07.2024, 06:00 Uhr (Sommerzeit)"), fusszeile=AM["fuss"])

dok(BESP + "Werkstattbesprechung_KW27_2024.docx", "docx", _besprechung(
    "27", "Montag, 01.07.2024", "06:00 bis 06:50 Uhr", _STAMM + ", M. Prettenthaler", "J. Feldhofer, Dipl.-Ing. K. Lesjak",
    [("Arbeitssicherheit", [
        "Ein meldepflichtiger Unfall: Am 24.06. hat sich ein Monteur auf der Baustelle Sonnleiten beim Abladen den Mittelfinger gequetscht (drei Tage Krankenstand). Die Unfallmeldung ist erfolgt. Erinnerung: Geländerfelder nie zu zweit von der Pritsche heben, wenn der Ladekran da ist."]),
      ("Ergebnis Überwachungsaudit", [
        "Das Audit ist bestanden, beide Zertifikate bleiben aufrecht. Es gibt zwei Nebenabweichungen und einige Hinweise. Die Abweichungen betreffen ein Messmittel mit abgelaufener Kalibrierung und fehlende Nachweise über die Wirksamkeit von Schulungen. Einzelheiten stehen im Bericht des Auditors, die Maßnahmen führt Zmugg in der Maßnahmenliste. Danke an alle für die Vorbereitung."]),
      ("Edelstahl für den Pavillon Tschermonegg", [
        "Für den Verkostungspavillon (P-2024-033) wird ab KW 29 Edelstahl 1.4404 verarbeitet. Damit kein Fremdrost entsteht, gilt: Edelstahl wird nur am Platz 6 hinter dem Vorhang bearbeitet. Bürsten, Fächerscheiben, Trennscheiben und Zwingen für Edelstahl werden rot markiert und liegen im roten Wagen. Rot markiertes Werkzeug kommt nie an Schwarzstahl. Auflagen der Böcke mit Holz oder Kunststoff belegen.",
        "Beizen und Passivieren macht ein Fremdbetrieb, die Teile gehen in Folie verpackt hinaus."]),
      ("Betriebsurlaub", [
        "Der Betrieb ist von Montag, 05.08., bis Freitag, 16.08., geschlossen. Eine Notbesetzung (Gschier mit einer Partie) stellt die Montage am Klinikum fertig. Vor dem Urlaub: Gasflaschen zudrehen, Kompressor aus, Pulverkabine reinigen, Kühlschränke leeren."])],
    [("Werkzeug für Edelstahl rot markieren, roten Wagen bestücken", "Reinisch", "12.07."),
     ("Platz 6 mit Schweißvorhang abtrennen", "Hodžić", "12.07."),
     ("Maßnahmen aus dem Audit terminieren", "Zmugg", "15.07."),
     ("Checkliste Betriebsurlaub aushängen", "Wippel", "26.07.")],
    "Montag, 02.09.2024, 06:45 Uhr"), autor="Sandra Zmugg")

dok(BESP + "Werkstattbesprechung_KW36_2024.pdf", "pdf", _besprechung(
    "36", "Montag, 02.09.2024", "06:45 bis 07:45 Uhr", _STAMM + ", J. Feldhofer, G. Achleitner", "M. Prettenthaler",
    [("Arbeitssicherheit", [
        "Keine Unfälle im August. Ab heute gilt wieder der normale Arbeitsbeginn um 06:45 Uhr."]),
      ("Neue Plasmaschneidanlage", [
        "Herr Achleitner berichtet: Die CNC-Plasmaschneidanlage von Brightforge wird in KW 38 geliefert. Tischgröße 3.000 x 1.500 mm, Stromquelle 125 A. Sie kommt in Halle 2 an die Stelle des alten Brennschneidtisches, der in KW 37 abgebaut und verschrottet wird. Die Absaugung wird an den bestehenden Filter angeschlossen, der Elektriker legt eine Zuleitung mit 63 A.",
        "Die Einschulung durch den Techniker des Herstellers dauert zwei Tage (voraussichtlich 24. und 25.09., auf Englisch, Pölzl übersetzt). Bediener: Kowald und Jovanović, Programmierung: Pölzl. Bis zur Freigabe durch Wurzinger werden keine Teile für EXC2-Aufträge darauf geschnitten."]),
      ("Rückblick Serverausfall", [
        "Am 12. und 13.08. war der Server ausgefallen, die Notbesetzung hatte keinen Zugriff auf Zeichnungen. Pölzl stellt deshalb bis Ende September zwei Tablets in die Werkstatt, auf denen die freigegebenen Zeichnungen der laufenden Aufträge auch ohne Server verfügbar sind. Bis dahin druckt die Arbeitsvorbereitung einen Satz Zeichnungen je Auftrag auf Papier aus."]),
      ("Auslastung", [
        "Die Auslastung ist bis Mitte November voll. Für den Pavillon Tschermonegg und den Zubau Kernstock (Vordächer) sind im September Überstunden nötig, vorzugsweise Dienstag und Donnerstag bis 18:00 Uhr. Die Abgeltung erfolgt wie üblich, Details bei Frau Stradner."])],
    [("Brennschneidtisch abbauen, Fläche in Halle 2 freimachen", "Hodžić", "13.09."),
     ("Zuleitung 63 A und Absaugung für die Plasmaanlage beauftragen", "Feldhofer", "06.09."),
     ("Zwei Tablets für die Werkstatt einrichten", "Pölzl", "30.09."),
     ("Überstundenliste September führen", "Hodžić", "laufend")],
    "Montag, 07.10.2024, 06:45 Uhr"), fusszeile=AM["fuss"])

dok(BESP + "Werkstattbesprechung_KW41_2024.docx", "docx", _besprechung(
    "41", "Montag, 07.10.2024", "06:45 bis 07:30 Uhr", _STAMM + ", J. Feldhofer", "Ing. T. Wurzinger (Kundentermin)",
    [("Arbeitssicherheit", [
        "Ein leichter Unfall: Schnittverletzung an der Hand beim Entgraten von Blechen an der neuen Plasmaanlage, genäht mit zwei Stichen, kein Krankenstand. Schnittschutzhandschuhe der Stufe D liegen jetzt am Tisch.",
        "Es wird früh dunkel: Auf den Baustellen ab sofort Stirnlampen und Warnwesten in jedem Bus. Gschier kontrolliert."]),
      ("Termine bis Jahresende", [
        "Die Verlängerungsprüfungen der Schweißer finden am Dienstag, 12.11., im Haus statt (Prüfer der Prüfstelle kommt um 07:30 Uhr). Betroffen sind Reinisch, Kowald und Trummer. Probebleche und Rohre bereitet Hodžić vor.",
        "Inventur am Freitag, 20.12., ab 07:00 Uhr an beiden Standorten. An diesem Tag wird nicht gefertigt. Letzter Arbeitstag ist der 20.12., erster Arbeitstag im neuen Jahr der 07.01.2025.",
        "Die Weihnachtsfeier ist am Freitag, 13.12., um 18:00 Uhr im Gasthaus Zur Forstmühle. Anmeldung bei Frau Temmel bis 29.11."]),
      ("Auslastung", [
        "Vordach und Werbepylon für das Autohaus Pichlmaier (P-2025-004) werden ab KW 46 vorgefertigt. Der Pylon ist 9,5 m hoch und wird in zwei Schüssen gefertigt, Stoß geschraubt.",
        "Pavillon Tschermonegg: Die Fassadenpfosten sind beim Beizen, Rücklieferung KW 43."]),
      ("Fuhrpark", [
        "Die Winterreifen werden in KW 43 und 44 montiert. Den Plan je Fahrzeug hängt Frau Temmel aus. Die Busse bitte am Vorabend ausräumen."])],
    [("Probestücke für die Schweißerprüfungen vorbereiten", "Hodžić", "08.11."),
     ("Zähllisten für die Inventur drucken", "Feldhofer", "13.12."),
     ("Stirnlampen und Warnwesten in den Bussen kontrollieren", "Gschier", "11.10."),
     ("Tisch im Gasthaus für rund 55 Personen reservieren", "Temmel", "11.10.")],
    "Montag, 04.11.2024, 06:45 Uhr"), autor="Sandra Zmugg")

dok(O + "Telefonliste_intern.xlsx", "xlsx", blaetter=[("Telefonliste", [
    ["Interne Telefonliste Achleitner Metallbau GmbH, Stand 02.09.2024"],
    ["Zentrale: 03453 555 40-0, Fax: 03453 555 40-99"],
    [],
    ["Name", "Funktion", "Durchwahl", "Mobil", "E-Mail", "Standort"],
    ["Achleitner Gerhard", "Geschäftsführer", 10, "0664 555 40 10", "g.achleitner@achleitner-metallbau.example", "Industriestraße"],
    ["Achleitner-Roth Sabine, Mag.", "kaufmännische Leitung", 11, "0664 555 40 11", "s.achleitner-roth@achleitner-metallbau.example", "Industriestraße"],
    ["Wurzinger Thomas, Ing.", "technischer Leiter", 20, "0664 555 40 20", "t.wurzinger@achleitner-metallbau.example", "Industriestraße"],
    ["Lesjak Katrin, Dipl.-Ing.", "Projektleitung Stahlbau", 21, "0664 555 40 21", "k.lesjak@achleitner-metallbau.example", "Industriestraße"],
    ["Prettenthaler Markus", "Projektleitung Geländer und Fassaden", 22, "0664 555 40 22", "m.prettenthaler@achleitner-metallbau.example", "Industriestraße"],
    ["Pölzl Dominik", "IT und Arbeitsvorbereitung", 23, "0664 555 40 23", "d.poelzl@achleitner-metallbau.example", "Industriestraße"],
    ["Kaltenegger Petra", "Buchhaltung", 30, "", "buchhaltung@achleitner-metallbau.example", "Industriestraße"],
    ["Stradner Monika", "Lohnverrechnung und Personal", 31, "", "personal@achleitner-metallbau.example", "Industriestraße"],
    ["Feldhofer Jürgen", "Einkauf", 32, "0664 555 40 32", "einkauf@achleitner-metallbau.example", "Industriestraße"],
    ["Temmel Roswitha", "Sekretariat, Empfang", 0, "", "office@achleitner-metallbau.example", "Industriestraße"],
    ["Zmugg Sandra", "Qualitätsmanagement", 24, "0664 555 40 24", "qm@achleitner-metallbau.example", "Industriestraße"],
    ["Hodžić Elvir", "Werkstattleiter", 40, "0664 555 40 40", "werkstatt@achleitner-metallbau.example", "Industriestraße"],
    ["Werkstatt Halle 2", "Wandtelefon bei der Säge", 41, "", "", "Industriestraße"],
    ["Gschier Anton", "Obermonteur", "", "0664 555 40 50", "montage@achleitner-metallbau.example", "Baustelle"],
    ["Wippel Franz", "Vorarbeiter Pulverbeschichtung, Lager", 60, "0664 555 40 60", "lager@achleitner-metallbau.example", "Bahnhofstraße"],
    ["Lager Bahnhofstraße", "Warenannahme", 61, "", "", "Bahnhofstraße"],
    [],
    ["Notfall außerhalb der Arbeitszeit: zuerst Hodžić, dann Achleitner. Alarmanlage: Wachdienst Murfeld, 03453 555 110."],
])], autor="Roswitha Temmel")

dok(O + "Mappe3.xlsx", "xlsx", blaetter=[
    ("Schlüssel", [
        ["Schlüsselverzeichnis Schließanlage, geführt vom Sekretariat"],
        ["Ausgabe nur gegen Unterschrift. Verlust sofort melden, ein Ersatzzylinder kostet 148,00 EUR."],
        [],
        ["Schlüssel-Nr.", "Schließt", "Inhaber", "ausgegeben am", "Anmerkung"],
        ["GHS-01", "Generalhauptschlüssel, alle Türen beider Standorte", "Achleitner Gerhard", "03.05.2019", ""],
        ["GHS-02", "Generalhauptschlüssel, alle Türen beider Standorte", "Achleitner-Roth Sabine", "03.05.2019", ""],
        ["GHS-03", "Generalhauptschlüssel", "Tresor Sekretariat", "03.05.2019", "Reserve, versiegeltes Kuvert"],
        ["HS-11", "Büro, Halle 1, Halle 2, Außentor Industriestraße", "Wurzinger Thomas", "03.05.2019", ""],
        ["HS-12", "Büro, Halle 1, Halle 2, Außentor Industriestraße", "Hodžić Elvir", "03.05.2019", "sperrt in der Früh auf"],
        ["HS-13", "Büro, Halle 1, Halle 2, Außentor Industriestraße", "Temmel Roswitha", "11.01.2021", ""],
        ["HS-14", "Büro, Halle 1, Halle 2, Außentor Industriestraße", "Pölzl Dominik", "14.03.2022", "zusätzlich Serverraum S-01"],
        ["G-21", "Halle 1, Halle 2, Garderobe", "Reinisch Christoph", "03.05.2019", ""],
        ["G-22", "Halle 1, Halle 2, Garderobe", "Gschier Anton", "03.05.2019", "auch Montagelager M-01"],
        ["G-23", "Halle 1, Halle 2, Garderobe", "Trummer Manfred", "19.09.2020", ""],
        ["B-31", "Tor und Halle Bahnhofstraße 31, Pulverlager", "Wippel Franz", "03.05.2019", "sperrt Bahnhofstraße auf und zu"],
        ["B-32", "Tor und Halle Bahnhofstraße 31, Pulverlager", "Petrović Ivana", "07.02.2023", "Vertretung Wippel"],
        ["B-33", "Tor und Halle Bahnhofstraße 31", "Feldhofer Jürgen", "22.06.2021", "für Anlieferungen am Samstag"],
        ["S-01", "Serverraum", "Pölzl Dominik", "14.03.2022", "zweiter Schlüssel im Tresor"],
        ["T-01", "Tankstelle Diesel (Hoftank), Zapfsäule", "Hodžić Elvir", "03.05.2019", ""],
        ["T-02", "Tankstelle Diesel (Hoftank), Zapfsäule", "Gschier Anton", "03.05.2019", ""],
        ["GF-01", "Gasflaschenlager außen", "Hodžić Elvir", "03.05.2019", ""],
        ["GF-02", "Gasflaschenlager außen", "Reinisch Christoph", "03.05.2019", ""],
        ["G-24", "Halle 1, Halle 2, Garderobe", "Kowald Stefan", "02.11.2023", "Ersatz für verlorenen G-20, Zylinder Garderobe getauscht"],
    ]),
    ("Alarmanlage", [
        ["Berechtigte für Scharf- und Unscharfschalten (Codes werden nicht aufgeschrieben)"],
        [],
        ["Standort", "Person", "berechtigt seit", "Rückruf Wachdienst bei Alarm"],
        ["Industriestraße 8", "Hodžić Elvir", "2019", "1. Kontakt"],
        ["Industriestraße 8", "Achleitner Gerhard", "2019", "2. Kontakt"],
        ["Industriestraße 8", "Temmel Roswitha", "2021", ""],
        ["Industriestraße 8", "Pölzl Dominik", "2022", ""],
        ["Bahnhofstraße 31", "Wippel Franz", "2019", "1. Kontakt"],
        ["Bahnhofstraße 31", "Petrović Ivana", "2023", "2. Kontakt"],
    ]),
], autor="Roswitha Temmel", nn=True)

dok(O + "Betriebsurlaub_und_Schliesstage_2024.docx", "docx", KOPF + """

# Rundschreiben an alle Mitarbeiterinnen und Mitarbeiter

>> Sankt Veit am Forst, 15.01.2024

!! Schließtage, Fenstertage und Betriebsurlaub im Jahr 2024

Liebe Kolleginnen und Kollegen,

damit alle ihren Urlaub rechtzeitig planen können, geben wir die Schließtage für das heurige Jahr bekannt. An diesen Tagen sind Büro, Werkstatt und der Standort Bahnhofstraße geschlossen, die Tage werden vom Urlaubsanspruch abgezogen.

| Anlass | Tag | Regelung |
| Fenstertag nach Christi Himmelfahrt | Freitag, 10.05.2024 | geschlossen, 1 Urlaubstag |
| Fenstertag nach Fronleichnam | Freitag, 31.05.2024 | geschlossen, 1 Urlaubstag |
| Betriebsurlaub Sommer | Montag, 05.08. bis Freitag, 16.08.2024 | geschlossen, 9 Urlaubstage (15.08. ist Feiertag) |
| Weihnachten und Jahreswechsel | Montag, 23.12.2024 bis Freitag, 03.01.2025 | geschlossen, 6 Urlaubstage |

Der 24.12. und der 31.12. sind laut Betriebsübung zur Gänze arbeitsfrei und kosten keinen Urlaubstag. Am Faschingsdienstag, 13.02., endet die Arbeit um 12:00 Uhr.

Während des Betriebsurlaubs im Sommer ist das Büro am Dienstag und Donnerstag von 08:00 bis 12:00 Uhr mit einer Person besetzt (Post, Anrufe, dringende Bestellungen). Montagen, die nicht warten können, übernimmt eine Notbesetzung. Wer dazu bereit ist, meldet sich bis Ende Mai bei Anton Gschier.

Lieferanten und Kunden werden vom Sekretariat sechs Wochen vorher verständigt. Die Anlieferung von Material ist in den Schließzeiten nicht möglich, die Verzinkerei holt und bringt letztmalig am Donnerstag vor dem Betriebsurlaub.

Für Rückfragen steht Frau Stradner zur Verfügung.

Mit kollegialen Grüßen
Gerhard Achleitner
Mag. Sabine Achleitner-Roth
""", autor="Roswitha Temmel")

dok(O + "Hausordnung_Standort_Bahnhofstrasse.docx", "docx", KOPF + """

# Hausordnung Lager und Pulverbeschichtung, Bahnhofstraße 31

>> gültig ab 01.03.2023

## 1. Geltung
Diese Hausordnung gilt für alle Beschäftigten, Leiharbeiter, Lieferanten und Besucher am Standort Bahnhofstraße 31. Hausherr vor Ort ist der Vorarbeiter Franz Wippel, in seiner Abwesenheit Ivana Petrović.

## 2. Öffnungszeiten und Warenannahme
Der Standort ist Montag bis Donnerstag von 06:30 bis 15:30 Uhr und Freitag von 06:30 bis 12:00 Uhr besetzt. Warenannahme bis eine Stunde vor Schluss. Lkw über 12 m Länge müssen rückwärts von der Bahnhofstraße einfahren, das Wenden im Hof ist nicht möglich. Die Einfahrt der Nachbarn (Tischlerei) darf nie verstellt werden.

## 3. Pulverbeschichtung
In der Beschichtungshalle und im Pulverlager gilt striktes Rauchverbot und das Verbot von offenem Feuer, auch im Umkreis von fünf Metern vor den Toren. Mobiltelefone bleiben in der Kabine in der Tasche. Die Kabine darf nur mit laufender Absaugung betreten werden. Pulverstaub wird gesaugt, nie mit Druckluft abgeblasen und nie gekehrt.
Der Einbrennofen wird ausschließlich von eingeschultem Personal bedient. Nach Arbeitsende bleibt die Ofentür geöffnet, bis die Anzeige unter 60 Grad zeigt.

## 4. Lager
Langgut wird nur in den Kragarmregalen gelagert, schwere Teile unten. Die Feldlast von 1.800 kg je Kragarm steht auf den Schildern und ist einzuhalten. Verzinkte Teile lagern im Freien auf Kanthölzern mit Gefälle, nie in Folie, damit kein Weißrost entsteht. Fertig beschichtete Teile werden mit Vlies zwischengelegt.

## 5. Stapler
Den Elektrostapler fahren nur Personen mit Staplerschein und schriftlicher Fahrbewilligung des Betriebs. Im Hof gilt Schrittgeschwindigkeit. Der Stapler wird über Nacht an der Ladestation in der Halle abgestellt, Gabel abgesenkt, Schlüssel im Schlüsselkasten.

## 6. Abfälle
Pulverreste und Filterstaub kommen in die gekennzeichneten Fässer und werden vom Entsorger abgeholt. Verpackungsfolie, Karton und Umreifungsbänder werden getrennt gesammelt. Hausmüll der Anrainer gehört nicht in unsere Container.

## 7. Besucher
Besucher melden sich im Büro des Vorarbeiters, tragen sich in das Besucherbuch ein und erhalten eine Warnweste. In die Beschichtungshalle dürfen sie nur in Begleitung.

## 8. Schluss
Wer als Letzter geht, kontrolliert: Ofen aus, Kompressor aus, Tore zu, Alarmanlage scharf. Verstöße gegen diese Hausordnung werden der Geschäftsführung gemeldet.

Sankt Veit am Forst, 20.02.2023
Gerhard Achleitner, Geschäftsführer
""", autor="Franz Wippel")

# --- Brandschutzordnung und Notfallplan (lang, 6 Seiten) ---------------------
dok(O + "Brandschutzordnung_Notfallplan_2024.pdf", "pdf", KOPF + """

# Brandschutzordnung und Notfallplan

>> Ausgabe 4 vom 12.02.2024, ersetzt Ausgabe 3 vom 05.10.2021
>> erstellt: E. Hodžić (Brandschutzbeauftragter), freigegeben: G. Achleitner

## Geltungsbereich
Diese Brandschutzordnung gilt für beide Standorte der Achleitner Metallbau GmbH: Industriestraße 8 (Büro, Halle 1, Halle 2, Freilager) und Bahnhofstraße 31 (Lager, Pulverbeschichtung). Sie ist für alle Beschäftigten, überlassenen Arbeitskräfte und Fremdfirmen verbindlich. Neue Mitarbeiter erhalten sie am ersten Arbeitstag gegen Unterschrift, danach wird sie einmal jährlich unterwiesen.

## Teil A: Verhalten im Brandfall (Aushang)
!! Ruhe bewahren.
!! 1. Alarmieren: Druckknopfmelder einschlagen, Feuerwehr 122 rufen.
Wer meldet? Wo brennt es (Standort, Halle)? Was brennt? Sind Menschen in Gefahr? Auf Rückfragen warten.
!! 2. Retten: Gefährdete Personen warnen, Verletzte und Hilflose mitnehmen.
Türen schließen, aber nicht versperren. Hallentore, wenn gefahrlos möglich, schließen. Aufzüge gibt es nicht, der Lastenlift im Lager darf nicht benutzt werden.
!! 3. Löschen: Nur wenn es ohne Eigengefährdung möglich ist.
Entstehungsbrände mit dem nächsten Feuerlöscher bekämpfen. Brennende Personen mit der Löschdecke oder dem Löscher ablöschen. Metallbrände (Schleifstaub von Aluminium) nie mit Wasser, sondern mit dem Löscher der Brandklasse D beim Schleifplatz Alu.
!! 4. Sammelplatz aufsuchen und dort bleiben, bis die Vollzähligkeit festgestellt ist.
===
## Teil B: Brandverhütung (für alle)

!! B.1 Rauchen
Rauchen ist in allen Gebäuden verboten. Geraucht wird nur an den zwei gekennzeichneten Plätzen: Industriestraße unter dem Vordach bei Tor 3, Bahnhofstraße beim Fahrradständer. Zigarettenreste gehören in die Sicherheitsaschenbecher, nie in Mistkübel oder in den Schrott.

!! B.2 Ordnung und Lagerung
Flucht- und Rettungswege, Notausgänge, Feuerlöscher, Wandhydranten und Elektroverteiler sind immer frei zu halten. Die gelb schraffierten Flächen sind keine Abstellplätze. Putzlappen mit Öl, Verdünnung oder Leinölfirnis kommen ausschließlich in die roten Blechbehälter mit Deckel, weil sie sich selbst entzünden können. Die Behälter werden jeden Freitag geleert.
Brennbare Flüssigkeiten stehen im Sicherheitsschrank in Halle 2. Am Arbeitsplatz nur der Tagesbedarf. Kartonagen und Paletten werden nicht an der Hallenwand gestapelt, der Abstand zum Gebäude beträgt im Freien mindestens fünf Meter.

!! B.3 Elektrische Anlagen
Schadhafte Kabel, Stecker und Geräte werden sofort außer Betrieb genommen und dem Werkstattleiter gemeldet. Mehrfachstecker hintereinander sind verboten. Private Geräte (Heizlüfter, Kochplatten, Radios mit Netzteil) brauchen eine Freigabe und eine Prüfplakette. Ladegeräte für Akkuwerkzeug stehen auf den Blechregalen der Ladestation, nicht auf Holz und nicht in Spinden. Aufgeblähte oder heiß gewordene Akkus kommen in die Sandkiste vor Tor 2.

!! B.4 Gasflaschen
Gasflaschen werden stehend und gegen Umfallen gesichert gelagert, volle und leere getrennt. In den Hallen bleiben nur die angeschlossenen Flaschen und je Schweißplatz eine Reserveflasche. Alle anderen stehen im Gasflaschenlager im Freien. Acetylenflaschen werden nie liegend entleert. Flaschenwagen werden am Abend an die gekennzeichneten Plätze bei den Toren gestellt, damit die Feuerwehr sie rasch ins Freie bringen kann. Der Lageplan der Flaschenstandorte hängt beim Feuerwehr-Schlüsselkasten.
===
!! B.5 Schweißen, Schneiden, Schleifen in der Werkstatt
Die Schweiß- und Schleifplätze in Halle 1 und 2 sind als ständige Heißarbeitsplätze eingerichtet. Im Umkreis von zehn Metern darf nichts Brennbares lagern, auch keine Kartons mit Zusatzwerkstoff und keine Spraydosen. Schweißvorhänge schützen vor Funkenflug zu den Nachbarplätzen. Nach Arbeitsende kontrolliert der letzte Schweißer seinen Platz, der Werkstattleiter oder sein Vertreter geht 30 Minuten nach Schichtende noch einmal durch beide Hallen und zeichnet den Rundgang im Kontrollbuch ab.

!! B.6 Heißarbeiten außerhalb der ständigen Plätze und auf Baustellen
Für jede Heißarbeit außerhalb der eingerichteten Plätze, vor allem auf Montage in fremden Gebäuden, ist vorher ein Freigabeschein auszufüllen. Den Schein unterschreiben der Auftraggeber oder Hausherr und unser Obermonteur. Ohne Schein wird nicht begonnen.
Vor Beginn: Brennbares im Umkreis von zehn Metern entfernen oder mit Schweißschutzdecken abdecken, Öffnungen, Fugen und Durchbrüche abdichten, zwei Feuerlöscher (mindestens je 6 kg Pulver oder 9 l Schaum) und einen Kübel Löschwasser bereitstellen, Brandmelder im Arbeitsbereich vom Betreiber abschalten lassen.
Nach dem Ende: Eine Brandwache bleibt mindestens 60 Minuten am Arbeitsort. Danach wird der Bereich über weitere vier Stunden in Abständen von höchstens einer Stunde kontrolliert, auch die Nachbarräume und das Geschoß darunter. Die Kontrollgänge werden am Schein mit Uhrzeit eingetragen. Erst dann werden die Brandmelder wieder zugeschaltet. Die ausgefüllten Scheine legt der Obermonteur im Büro ab, sie werden drei Jahre aufgehoben.

!! B.7 Pulverbeschichtung (Bahnhofstraße)
Beschichtungspulver bildet mit Luft explosionsfähige Gemische. In der Kabine und im Umkreis von einem Meter um ihre Öffnungen gilt Zone 22. Dort sind nur Geräte mit entsprechender Kennzeichnung zulässig. Die Kabine wird nur mit laufender Absaugung betrieben, die Erdung der Gehänge wird wöchentlich mit dem Ohmmeter geprüft (höchstens 1 Megaohm). Abgelagerter Pulverstaub wird täglich mit dem zugelassenen Industriesauger entfernt. Der Gasbrenner des Ofens wird jährlich vom Kundendienst gewartet, das Protokoll liegt beim Vorarbeiter.
===
## Alarmierung, Räumung und Sammelplätze

!! Alarmierung
Beide Standorte haben Druckknopfmelder an jedem Ausgang. Der Alarm löst die Sirenen in den Hallen aus und wird über die Alarmanlage an den Wachdienst weitergeleitet, aber nicht automatisch an die Feuerwehr. Deshalb immer zusätzlich 122 anrufen. Der Empfang (Frau Temmel) verständigt die Geschäftsführung und den Brandschutzbeauftragten.

!! Räumung
Bei Alarm verlassen alle das Gebäude auf dem kürzesten Weg. Maschinen werden mit dem Not-Halt stillgesetzt, Gasflaschen zugedreht, wenn das ohne Zeitverlust geht. Krane werden in die Parkposition gefahren, Lasten vorher abgesetzt. Niemand geht zurück, um Kleidung, Werkzeug oder Fahrzeuge zu holen. Besucher und Fremdfirmen werden von ihren Ansprechpersonen mitgenommen.

!! Sammelplätze
| Standort | Sammelplatz | Verantwortlich für die Zählung |
| Industriestraße 8 | Besucherparkplatz an der Straße, beim Fahnenmast | Werkstattleiter (Halle 1 und 2), Sekretariat (Büro) |
| Bahnhofstraße 31 | Gehsteig gegenüber der Einfahrt, vor der Tischlerei | Vorarbeiter |

Die Zählung erfolgt anhand der Anwesenheitstafel beim Eingang (Magnete) und des Besucherbuchs. Das Sekretariat nimmt beides mit hinaus. Fehlende Personen werden sofort dem Einsatzleiter der Feuerwehr gemeldet, mit dem zuletzt bekannten Aufenthaltsort.

!! Einweisung der Feuerwehr
Der Brandschutzbeauftragte oder sein Vertreter erwartet die Feuerwehr an der Einfahrt und übergibt die Brandschutzpläne aus dem roten Kasten neben Tor 1. Er weist besonders hin auf: Gasflaschenlager an der Nordseite, Acetylenflaschen an den Schweißplätzen 1 und 2, Dieseltank im Hof (3.000 Liter, doppelwandig), Photovoltaikanlage am Dach von Halle 2 mit Feuerwehrschalter im Stiegenhaus des Bürotrakts.
===
## Teil C: Besondere Aufgaben

!! C.1 Brandschutzbeauftragter
Der Brandschutzbeauftragte (Elvir Hodžić, Stellvertreter Franz Wippel) führt das Brandschutzbuch, organisiert die Eigenkontrollen und die Unterweisungen, gibt Heißarbeiten frei, wenn der Obermonteur verhindert ist, und meldet Mängel direkt der Geschäftsführung. Er hat die Ausbildung nach der einschlägigen Richtlinie absolviert und besucht alle fünf Jahre eine Fortbildung, zuletzt im November 2022.

!! C.2 Brandschutzwarte
Je Halle ist ein Brandschutzwart bestellt: Halle 1 Christoph Reinisch, Halle 2 Stefan Kowald, Bürotrakt Roswitha Temmel, Bahnhofstraße Ivana Petrović. Sie kontrollieren monatlich nach Checkliste: Fluchtwege frei, Feuerlöscher an ihrem Platz und plombiert, Notbeleuchtung in Funktion, Brandschutztüren schließen selbsttätig und sind nicht verkeilt.

!! C.3 Löschgeräte und Prüfungen
| Einrichtung | Anzahl | Prüfintervall | zuletzt | durch |
| Tragbare Feuerlöscher Industriestraße | 27 | 2 Jahre | 03/2023 | Löschtechnik Murfeld |
| Tragbare Feuerlöscher Bahnhofstraße | 9 | 2 Jahre | 03/2023 | Löschtechnik Murfeld |
| Wandhydranten Halle 1 und 2 | 4 | jährlich | 09/2023 | Löschtechnik Murfeld |
| Druckknopfmelder und Sirenen | 14 | jährlich | 11/2023 | Errichter der Alarmanlage |
| Sicherheitsbeleuchtung | beide Standorte | jährlich | 11/2023 | Elektriker |
| Blitzschutzanlage | beide Standorte | 3 Jahre | 06/2022 | Elektriker |
| Rauch- und Wärmeabzug Halle 2 | 6 Klappen | jährlich | 09/2023 | Hersteller |

!! C.4 Übungen
Einmal im Jahr findet eine Räumungsübung statt, abwechselnd an den beiden Standorten. Die letzte Übung war am 19.10.2023 in der Industriestraße: Räumungszeit 3 Minuten 40 Sekunden, zwei Personen in der Garderobe hatten die Sirene nicht gehört. Daraufhin wurde dort eine zusätzliche Sirene montiert. Alle drei Jahre wird die Freiwillige Feuerwehr Sankt Veit am Forst zu einer Begehung eingeladen, damit die Mannschaft die Hallen, die Gaslager und die Löschwasserentnahme am Forstbach kennt.

!! C.5 Fremdfirmen
Fremdfirmen werden vor Arbeitsbeginn vom jeweiligen Auftraggeber im Haus eingewiesen und bestätigen die Einweisung am Formblatt. Heißarbeiten von Fremdfirmen im Haus brauchen ebenfalls einen Freigabeschein.
===
## Notfallplan für sonstige Ereignisse

!! N.1 Arbeitsunfall
Erste Hilfe leisten, Ersthelfer holen, Rettung 144 rufen. Die Unfallstelle bei schweren Unfällen nicht verändern. Verständigung in dieser Reihenfolge: Werkstattleiter oder Obermonteur, Geschäftsführung, Sicherheitsvertrauensperson. Jeder Unfall und jeder Beinahe-Unfall wird am selben Tag im Verbandbuch bzw. im Verzeichnis der Beinahe-Unfälle eingetragen. Die Meldung an die Unfallversicherung macht die Personalstelle binnen fünf Tagen.

!! N.2 Gasaustritt
Bei Gasgeruch oder zischender Flasche: Ventil schließen, wenn gefahrlos möglich. Keine Schalter betätigen, keine Zündquellen, Tore öffnen, Halle räumen. Eine Acetylenflasche, die warm wird oder aus der Rauch austritt, wird nicht mehr angefasst: Halle räumen, Feuerwehr rufen, mindestens 50 Meter Abstand, die Feuerwehr kühlt aus der Deckung.

!! N.3 Stromausfall
Bei einem Stromausfall bleiben die Krane mit hängender Last stehen. Der Bereich unter der Last wird mit Kette abgesperrt, die Last wird nicht von Hand abgelassen. Die Sektionaltore lassen sich mit der Nothandkette rechts neben dem Antrieb öffnen: rote Schnur ziehen, um den Antrieb auszukuppeln, dann mit der Kette hochziehen. Tor 2 hat keine Kette und wird über die Schlupftür umgangen. Der Server und die Telefonanlage laufen über die unterbrechungsfreie Stromversorgung etwa 25 Minuten weiter, danach fährt der Server von selbst herunter. Dauert der Ausfall länger als zwei Stunden, entscheidet der Werkstattleiter über das Arbeitsende. In der Pulverbeschichtung werden Teile, die bereits im Ofen hängen, nach dem Wiederanlauf als Ausschuss behandelt und neu beschichtet.

!! N.4 Hochwasser Bahnhofstraße
Das Grundstück Bahnhofstraße 31 liegt im Abflussbereich eines dreißigjährlichen Hochwassers des Forstbachs. Bei Warnstufe Gelb des Landes für den Bezirk Murfeld oder wenn der Pegel an der Bahnbrücke die Marke 2,10 m übersteigt, räumt die Mannschaft der Pulverbeschichtung die unterste Regalebene: Pulverkartons und Chemikalien für die Vorbehandlung kommen auf Ebene 2 oder höher, der Elektrostapler wird in die Industriestraße überstellt. Die mobilen Dammbalken für die beiden Tore stehen im Montagelager und werden von zwei Personen in etwa 20 Minuten eingesetzt. Zuletzt stand am 04.08.2023 das Wasser im Hof 15 cm hoch, die Halle blieb trocken.

!! N.5 Wichtige Telefonnummern
| Stelle | Nummer |
| Feuerwehr | 122 |
| Polizei | 133 |
| Rettung | 144 |
| Vergiftungsinformation | 01 555 43 43 |
| Wachdienst Murfeld (Alarmanlage) | 03453 555 110 |
| Energie Murfeld, Störungsdienst Strom und Gas | 03453 555 800 |
| Brandschutzbeauftragter E. Hodžić | 0664 555 40 40 |
| Geschäftsführer G. Achleitner | 0664 555 40 10 |
""", fusszeile="Achleitner Metallbau GmbH · Brandschutzordnung Ausgabe 4 · Ausdrucke unterliegen nicht dem Änderungsdienst")

dok(O + "Präsentation1.pptx", "pptx", folien=[
    ("Klausur der Führungsrunde 2024", ["Gasthof Almblick, 22. und 23. November 2024", "Achleitner Metallbau GmbH", "Vorbereitung: S. Achleitner-Roth"]),
    ("Wo stehen wir?", [
        "Betriebsleistung 2024 voraussichtlich 7,4 Mio. EUR (2023: 6,9 Mio. EUR)",
        "48 Mitarbeitende, davon 4 Lehrlinge",
        "Auftragsstand zum 15.11.: 2,1 Mio. EUR, Reichweite bis Ende April 2025",
        "Hallenbau und Tragwerke 46 %, Geländer und Stiegen 31 %, Fassaden 14 %, Schlosserei und Reparaturen 9 %",
        "Größtes Risiko: Abhängigkeit von zwei Bauträgern im Wohnbau"]),
    ("Was heuer gut gelaufen ist", [
        "Überwachungsaudit ohne Hauptabweichung bestanden",
        "CNC-Plasmaanlage seit Oktober in Betrieb, Zukauf von Brennteilen fast auf null",
        "Fluchtstiege Klinikum termingerecht und ohne Mängel übergeben",
        "Drei neue Facharbeiter gefunden, keine Kündigung durch Mitarbeiter"]),
    ("Was uns Geld gekostet hat", [
        "Nacharbeit Geländer Sonnleiten Haus 2: rund 9.800 EUR",
        "Zwei Tage Stillstand im Büro durch den Serverausfall im August",
        "Wartezeiten bei der Verzinkerei: 11 Montagetage verschoben",
        "Pulverofen: Temperaturproblem im Frühjahr, 2 Chargen neu beschichtet"]),
    ("Ziele 2025", [
        "Betriebsleistung 7,8 Mio. EUR bei gleicher Mannschaftsstärke",
        "Nacharbeitsquote unter 1,5 % der Fertigungsstunden (2024: 2,3 %)",
        "Zertifizierung des Schweißbetriebs auf EXC3 prüfen (Entscheidung bis Juni)",
        "Zweiter Verzinker als Ausweichlieferant qualifiziert",
        "Zeiterfassung auf den Baustellen per Handy statt Stundenzettel"]),
    ("Investitionen: Vorschlag", [
        "Abkantpresse 3 m, 135 t (gebraucht): 86.000 EUR",
        "Erweiterung Photovoltaik Halle 1 um 60 kWp: 54.000 EUR",
        "Zweiter Montagebus mit Ladekran-Anhänger: 61.000 EUR",
        "Ersatz Kompressor Bahnhofstraße: 14.500 EUR",
        "Summe 215.500 EUR, Finanzierung über Cashflow und Investitionskredit"]),
    ("Offene Fragen für die Diskussion", [
        "Eigene Pulverbeschichtung behalten oder vergeben?",
        "Nachfolge Werkstattleitung ab 2028 (Hodžić geht in Pension)",
        "Vier-Tage-Woche in der Werkstatt im Winter?",
        "Wer übernimmt das QM, wenn S. Zmugg in Karenz geht?"]),
    ("Nächste Schritte", [
        "Beschlüsse der Klausur bis 06.12. schriftlich an alle Teilnehmer",
        "Investitionsplan zur Bank bis 20.12.",
        "Mitarbeiterinformation bei der Weihnachtsfeier am 13.12."]),
], autor="Sabine Achleitner-Roth", nn=True)

dok(O + "Dokument2.docx", "docx", KOPF + """

# Abfalltrennung in Werkstatt und Lager

>> Merkblatt für alle, Stand 18.03.2024, J. Feldhofer (Abfallbeauftragter)

Seit März wird der Schrott wieder sortenrein abgeholt. Mischschrott bringt uns pro Tonne um rund 110 EUR weniger als sortenreiner Stahlschrott und bei Edelstahl geht es um ein Vielfaches. Deshalb bitte genau trennen.

| Was | Wohin | Abholung |
| Schwarzstahl (Abschnitte, Späne ohne Öl, Blechreste) | blauer Container, Hof Nord | Altmetall Sommer, auf Abruf, etwa alle drei Wochen |
| Edelstahl (alle Güten) | grüner Container, Hof Nord, versperrt | Altmetall Sommer, auf Abruf |
| Verzinkte Abschnitte | Gitterbox bei Tor 3 | mit dem Schwarzstahl, eigene Verwiegung |
| Aluminium (Profile, Bleche, Späne) | zwei Gitterboxen in Halle 2 | Altmetall Sommer, auf Abruf |
| Kupfer, Messing, Kabelreste | Tonne im Werkzeuglager | zweimal jährlich |
| Schleifstaub und Filterstaub der Absaugung | schwarze Fässer mit Deckel | Entsorger, Begleitschein nötig |
| Kühlschmierstoff, Altöl | Auffangwanne im Öllager, Fass 200 l | Entsorger, Begleitschein nötig |
| Spraydosen, Lack- und Verdünnungsreste | gelbe Box im Öllager | Entsorger, Begleitschein nötig |
| Pulverreste und Filterpatronen (Bahnhofstraße) | Fässer mit Spannring | Entsorger, mit der Sammeltour |
| Schweißdrahtspulen aus Kunststoff, Folien | gelber Sack | Gemeinde, 14-tägig |
| Karton | Presscontainer | Gemeinde, auf Abruf |
| Holzpaletten (Einweg), Kanthölzer | Box beim Freilager | Hackschnitzelwerk, gratis |
| Restmüll | graue Tonnen | Gemeinde, wöchentlich |

Europaletten und Gitterboxen sind kein Abfall. Sie werden getauscht, der Bestand steht auf der Liste im Lager.

Begleitscheine für gefährliche Abfälle unterschreibt nur der Abfallbeauftragte oder der Werkstattleiter. Die Durchschläge kommen in den Ordner im Einkauf und werden sieben Jahre aufbewahrt.

Der grüne Container ist versperrt, weil im Vorjahr zweimal Edelstahlschrott gestohlen wurde. Den Schlüssel haben der Werkstattleiter und der Einkauf.
""", autor="Jürgen Feldhofer", nn=True)

dok(O + "notizen_weihnachtsfeier.txt", "txt", """Weihnachtsfeier 2024 - Notizen Temmel

Termin: Fr 13.12.2024, 18:00, Gasthaus Zur Forstmuehle (Saal im 1. Stock, reserviert auf Achleitner)
Wirt: Hr. Kumpitsch, Tel. 03453 555 271

Anmeldungen Stand 02.12.: 41 Mitarbeiter + 9 Begleitung + 3 Pensionisten (Hr. Lorber, Hr. Edlinger, Fr. Marko) = 53
Abgesagt: Jovanovic (Urlaub), Petrovic

Essen (Menue um 34,- pro Person, Getraenke extra, Chef zahlt alles):
 - Rindsuppe mit Frittaten oder Kuerbiscremesuppe
 - Schweinsbraten mit Knoedel und Kraut / Backhendl mit Erdaepfelsalat / Kaesespaetzle (vegetarisch, 6 x vorbestellt)
 - Schokomousse oder Apfelstrudel
Allergien: Reinisch glutenfrei, Fr. Kaltenegger keine Nuesse

Ablauf:
 18:00 Sektempfang
 18:30 Rede Chef, Jahresrueckblick (Sabine zeigt ein paar Folien)
 19:00 Essen
 20:30 Ehrungen: 25 Jahre Hodzic, 10 Jahre Kowald, 10 Jahre Stradner; Lehrabschluss Ferstl
 danach Tombola (Preise: 3 x Gutschein Baumarkt 50,-, Akkuschrauber, Thermenwochenende als Hauptpreis)

Noch zu tun:
 - Geschenkkoerbe fuer die Jubilare bestellen (Hofladen Posch, 3 Stueck a 45,-)
 - Urkunden drucken
 - Taxi-Gutscheine: 20 Stueck bei Taxi Murfeld holen
 - Beamer und Leinwand vom Wirt? nachfragen
 - Lose fuer Tombola (Rolle im Kasten beim Kopierer)
""")

# ===========================================================================
# Qualitätsmanagement
# ===========================================================================
dok(Q + "QM-Handbuch_Rev7.pdf", "pdf", KOPF + """

# Qualitätsmanagement-Handbuch

!! mit werkseigener Produktionskontrolle nach EN 1090-1

>> Revision 7, gültig ab 01.02.2024
>> erstellt: S. Zmugg · geprüft: Ing. T. Wurzinger · freigegeben: G. Achleitner

## Änderungsverzeichnis
| Rev. | Datum | Änderung | Kapitel |
| 4 | 15.03.2019 | Umstellung auf ISO 9001:2015, Risiken und Chancen aufgenommen | alle |
| 5 | 10.01.2021 | Standort Bahnhofstraße (Pulverbeschichtung) in den Geltungsbereich aufgenommen | 1, 6 |
| 6 | 02.05.2022 | Neue Schweißaufsicht, Verweis auf Arbeitsanweisungen AA-01 bis AA-07 | 3, 6 |
| 7 | 01.02.2024 | Lieferantenbewertung neu geregelt, Aufbewahrungsfristen ergänzt, Kennzahlen angepasst | 5, 8 |

## Inhalt
1 Unternehmen und Geltungsbereich · 2 Qualitätspolitik und Ziele · 3 Organisation und Verantwortung · 4 Auftragsabwicklung · 5 Beschaffung und Wareneingang · 6 Fertigung und Schweißen · 7 Prüfung, Prüfmittel, Fehler · 8 Montage, Kennzeichnung, Aufzeichnungen, Verbesserung

Dieses Handbuch beschreibt, wie die Achleitner Metallbau GmbH die Anforderungen der ISO 9001 und der EN 1090-1 und EN 1090-2 erfüllt. Es ist kein Lehrbuch, sondern sagt, wer bei uns was macht und wo es nachzulesen ist. Die gültige Fassung liegt am Server unter QM. Ausdrucke sind nur am Tag des Drucks gültig.
===
## 1 Unternehmen und Geltungsbereich
Die Achleitner Metallbau GmbH wurde 1987 von Johann Achleitner als Schlosserei gegründet und wird seit 2009 in zweiter Generation geführt. Rund 48 Mitarbeitende planen, fertigen und montieren tragende Bauteile und Bausätze aus Stahl, Geländer und Stiegen, Fassadenunterkonstruktionen, Stahl-Glas-Konstruktionen und Hallen. Die Jahresleistung liegt bei rund 7,4 Mio. EUR.
Das Managementsystem gilt für beide Standorte und für die Montage auf den Baustellen. Zertifiziert sind: Qualitätsmanagement nach ISO 9001, werkseigene Produktionskontrolle nach EN 1090-1 für tragende Stahlbauteile bis Ausführungsklasse EXC2, Schweißbetrieb nach EN ISO 3834-3. Nicht im Geltungsbereich sind die Tragwerksplanung (wird von Ziviltechnikern zugekauft) und das Feuerverzinken (Fremdvergabe).
Aluminiumtragwerke nach EN 1090-3 fertigen wir nicht mit CE-Kennzeichnung. Anfragen dazu werden abgelehnt oder an Partnerbetriebe weitergegeben.

## 2 Qualitätspolitik und Ziele
Wir liefern, was vereinbart ist, zum vereinbarten Termin, und wir stehen dafür gerade, wenn etwas nicht passt. Das heißt im Alltag: Jeder prüft seine eigene Arbeit, bevor er sie weitergibt. Fehler werden gemeldet und nicht versteckt. Wer einen Fehler meldet, wird nicht bestraft. Normen und Kundenvorgaben werden eingehalten, auch wenn es eilig ist. Sicherheit geht vor Termin.
Die Geschäftsführung legt jährlich messbare Ziele fest und bewertet sie in der Managementbewertung. Für 2024 gelten:
| Kennzahl | Ziel 2024 | Ergebnis 2023 |
| Nacharbeit in Prozent der Fertigungsstunden | höchstens 2,0 % | 2,6 % |
| Termintreue bei Auslieferung und Montage | mindestens 92 % | 89 % |
| Kundenreklamationen nach Übergabe | höchstens 12 | 17 |
| meldepflichtige Arbeitsunfälle | höchstens 2 | 4 |
| Weiterbildung je Mitarbeiter | mindestens 1,5 Tage | 1,1 Tage |
===
## 3 Organisation und Verantwortung
Die Zuständigkeiten stehen im Organigramm. Für die Qualität wichtig sind:
Die Geschäftsführung stellt Mittel und Personal bereit und gibt dieses Handbuch frei.
Die Qualitätsmanagerin pflegt das System, lenkt die Dokumente, plant interne Audits, führt die Maßnahmenliste und berichtet direkt an die Geschäftsführung. Sie darf eine Auslieferung stoppen, wenn Prüfungen fehlen.
Die verantwortliche Schweißaufsicht (Ing. Wurzinger, Schweißtechniker) entscheidet über alles, was das Schweißen betrifft: Schweißanweisungen, Einsatz der Schweißer, Prüfumfang, Freigabe nach Reparaturen. Vertreter für Aufträge bis EXC2 ist der Werkstattleiter (Schweißwerkmeister). Die Schweißaufsicht ist in schweißtechnischen Fragen nicht weisungsgebunden.
Die Projektleiter sind für die Vertragsprüfung, die technische Klärung und die Übergabe an die Arbeitsvorbereitung verantwortlich.

!! 3.1 Lenkung der Dokumente
Vorgabedokumente (dieses Handbuch, Arbeitsanweisungen, Formulare, Schweißanweisungen) tragen eine Nummer, einen Revisionsstand und ein Freigabedatum. Geändert werden sie nur von der Qualitätsmanagerin. Die Liste der gültigen Dokumente liegt am Server. Alte Fassungen wandern in den Ordner Archiv und werden dort als ungültig gekennzeichnet.
Zeichnungen werden von der Arbeitsvorbereitung gelenkt. In der Werkstatt gilt nur die Zeichnung mit dem grünen Freigabestempel und dem aktuellen Index. Bei einer Indexänderung sammelt die Arbeitsvorbereitung die alten Blätter ein. Handschriftliche Änderungen auf Zeichnungen sind nur mit Kurzzeichen und Datum des Projektleiters gültig.
Normen werden zentral über ein Abonnement bezogen. Die Qualitätsmanagerin prüft halbjährlich, ob sich für uns wichtige Normen geändert haben.

!! 3.2 Kompetenz und Schulung
Für jede Stelle ist festgelegt, welche Ausbildung und welche Nachweise nötig sind (Schweißerprüfung, Kranschein, Staplerschein, Bedienerqualifikation für mechanisiertes Schweißen, Sichtprüfer). Der Schulungsbedarf wird jährlich im Jänner erhoben. Nach jeder Schulung beurteilt der Vorgesetzte binnen drei Monaten, ob sie etwas gebracht hat, und vermerkt das am Schulungsblatt.
===
## 4 Auftragsabwicklung
!! 4.1 Anfrage und Angebot
Anfragen gehen an den zuständigen Projektleiter. Er prüft, ob wir die Arbeit technisch und terminlich ausführen können und welche Ausführungsklasse verlangt ist. Fehlt die Angabe, fragen wir schriftlich nach und nehmen im Angebot EXC2 an. Angebote über 50.000 EUR netto gibt die Geschäftsführung frei.

!! 4.2 Vertragsprüfung
Vor der Auftragsbestätigung wird mit der Checkliste F-04 geprüft: Leistungsumfang und Schnittstellen, Ausführungsklasse, Toleranzen, Korrosionsschutz, Prüfumfang, verlangte Bescheinigungen für Werkstoffe (in der Regel Abnahmeprüfzeugnis 3.1 für tragende Teile), Termine, Pönalen. Die Schweißaufsicht zeichnet die Checkliste bei allen Aufträgen mit tragenden Schweißnähten gegen.

!! 4.3 Arbeitsvorbereitung
Die Arbeitsvorbereitung erstellt Werkstattzeichnungen, Stücklisten und Zuschnittlisten, vergibt Positionsnummern und legt den Auftrag im System an. Jede Position bekommt einen Laufzettel, auf dem Zuschnitt, Zusammenbau, Schweißen, Prüfung und Oberfläche abgezeichnet werden. Für Aufträge ab EXC2 erstellt die Schweißaufsicht einen Schweißplan und bei Bedarf einen Prüfplan.

!! 4.4 Änderungen
Änderungswünsche des Kunden nimmt nur der Projektleiter entgegen. Er hält sie schriftlich fest, klärt Kosten und Termine und gibt geänderte Zeichnungen über die Arbeitsvorbereitung in die Werkstatt. Mündliche Zurufe auf der Baustelle werden am selben Tag per Mail bestätigt.

!! 4.5 Eigentum des Kunden
Vom Kunden beigestelltes Material (zum Beispiel Glas, Beschläge, Bestandsteile zur Reparatur) wird bei der Übernahme auf Schäden geprüft, gekennzeichnet und getrennt gelagert. Schäden oder Verlust werden dem Kunden unverzüglich gemeldet.
===
## 5 Beschaffung und Wareneingang
!! 5.1 Lieferanten
Bestellt wird nur bei freigegebenen Lieferanten. Die Liste führt der Einkauf. Neue Lieferanten für Grundwerkstoffe, Schweißzusätze, Verbindungsmittel und Korrosionsschutz gibt die Schweißaufsicht frei, nachdem eine Probelieferung geprüft wurde.
Seit Revision 7 werden die Lieferanten einmal jährlich im Jänner nach drei Kriterien mit Schulnoten bewertet: Qualität (Gewicht 50 %), Termintreue (30 %), Abwicklung und Papiere (20 %). Ab einem Schnitt schlechter als 2,5 gibt es ein Gespräch, ab 3,5 wird der Lieferant gesperrt, bis er Verbesserungen nachweist. Die Bewertung selbst führt der Einkauf.

!! 5.2 Bestellung
Jede Bestellung von Material für tragende Bauteile nennt Werkstoff, Norm, Abmessung, Toleranzklasse und die verlangte Prüfbescheinigung. Bei Fremdvergabe von Feuerverzinken, Beizen oder zerstörungsfreier Prüfung wird die anzuwendende Norm in die Bestellung geschrieben.

!! 5.3 Wareneingang
Der Wareneingang ist in der Arbeitsanweisung AA-01 geregelt. Material ohne Bescheinigung kommt in das Sperrlager (rot markiertes Regal) und wird erst freigegeben, wenn die Papiere da sind.

!! 5.4 Rückverfolgbarkeit
Für EXC2 muss jedes fertige Bauteil bis zur Bescheinigung der Schmelze zurückverfolgt werden können. Das geschieht über die Chargennummer, die beim Zuschnitt auf jedes Teil und in die Zuschnittliste übertragen wird (AA-02). Reststücke ohne lesbare Kennzeichnung dürfen nur noch für nicht tragende Teile verwendet werden.
Schweißzusätze und Schrauben werden chargenweise gelagert. Die Chargennummern der verwendeten Schrauben stehen im Montageprotokoll.
===
## 6 Fertigung und Schweißen
!! 6.1 Schweißanweisungen und Schweißer
Geschweißt wird ausschließlich nach freigegebenen Schweißanweisungen, die auf qualifizierten Verfahrensprüfungen beruhen. Die Übersicht führt die Schweißaufsicht. An jedem Schweißplatz hängen die dort gültigen Anweisungen.
Tragende Nähte schweißen nur Schweißer mit gültiger Prüfungsbescheinigung für das Verfahren, die Nahtart und die Position. Die Schweißaufsicht bestätigt die Bescheinigungen alle sechs Monate und führt die Liste der Schweißer mit ihren Kennzeichen. Jeder Schweißer schlägt sein Kennzeichen neben tragenden Nähten ein oder trägt es am Laufzettel ein.

!! 6.2 Schweißgeräte
Die Stromquellen werden jährlich gewartet und validiert. Geräte ohne gültige Plakette werden nicht für tragende Nähte verwendet.

!! 6.3 Vorwärmen und Arbeitstemperatur
Bei Blechdicken über 30 mm (S355) und bei Bauteiltemperaturen unter plus 5 Grad wird vorgewärmt. Die Temperatur gibt die Schweißanweisung vor, gemessen wird mit dem Kontaktthermometer 75 mm neben der Naht. Bei Feuchtigkeit an der Nahtstelle wird trockengewärmt.

!! 6.4 Schweißzusätze
Lagerung und Rücktrocknung regelt die Arbeitsanweisung AA-03. Drahtspulen, die länger als zwei Wochen offen am Gerät waren, werden nur noch für Heftarbeiten und nicht tragende Teile aufgebraucht.

!! 6.5 Zuschnitt, Lochen, Richten
Thermisch geschnittene Kanten an tragenden Teilen werden bei EXC2 stichprobenweise auf Härte geprüft, wenn die Zeichnung es verlangt. Stanzen von Löchern ist bei EXC2 bis 16 mm Materialdicke ohne Aufreiben zulässig. Flammrichten erfolgt nur nach Anweisung der Schweißaufsicht, die höchste Temperatur für S355 beträgt 650 Grad (dunkelrot), abgeschreckt wird nicht.

!! 6.6 Oberfläche
Die Vorbereitung für das Feuerverzinken ist in AA-05 geregelt, die Pulverbeschichtung in AA-06. Für Duplex-Systeme (verzinkt und beschichtet) werden die Zinkoberflächen gesweept oder chemisch vorbehandelt, nie nur entfettet.
===
## 7 Prüfung, Prüfmittel und Fehler
!! 7.1 Prüfungen in der Fertigung
Jeder Mitarbeiter prüft seine Arbeit selbst (Maße, Winkel, Vollständigkeit) und zeichnet am Laufzettel ab. Alle Schweißnähte werden zu 100 Prozent sichtgeprüft (AA-04). Der Umfang weiterer zerstörungsfreier Prüfungen richtet sich nach EN 1090-2 und dem Prüfplan. Wir vergeben sie an eine akkreditierte Prüffirma. Geprüft wird frühestens 16 Stunden nach dem Schweißen, bei Blechen über 40 mm nach 40 Stunden.
Vor der Auslieferung macht der Werkstattleiter oder sein Vertreter die Endkontrolle und unterschreibt den Laufzettel. Ohne diese Unterschrift lädt der Lagerist nicht auf.

!! 7.2 Prüfmittel
Alle Messmittel, mit denen über Annahme oder Rückweisung entschieden wird, stehen in der Prüfmittelliste und tragen eine Plakette mit der Nummer und dem nächsten Prüftermin. Rollmaßbänder der Klasse II werden bei der Ausgabe mit dem Referenzmaßband verglichen und nach zwei Jahren ersetzt. Fällt ein Messmittel bei der Kalibrierung durch, bewertet die Qualitätsmanagerin, welche Messungen seit der letzten gültigen Kalibrierung betroffen sein können.
Private Messmittel sind erlaubt, wenn sie in die Liste aufgenommen sind.

!! 7.3 Fehlerhafte Teile
Fehlerhafte Teile werden mit einem roten Anhänger gesperrt und im Sperrbereich abgestellt. Über Nacharbeit, Sonderfreigabe oder Verschrottung entscheidet bei tragenden Teilen die Schweißaufsicht, sonst der Werkstattleiter. Jede Nacharbeit über einer halben Stunde wird in der Fehlersammelliste erfasst. Reparaturschweißungen an derselben Stelle sind höchstens zweimal zulässig.

!! 7.4 Reklamationen
Reklamationen von Kunden nimmt der Projektleiter auf (Formular F-11) und beantwortet sie binnen fünf Arbeitstagen zumindest mit einem Zwischenbescheid. Die Qualitätsmanagerin wertet die Reklamationen vierteljährlich aus.

!! 7.5 Korrekturmaßnahmen
Bei wiederholten oder schweren Fehlern, nach Audits und nach Unfällen wird die Ursache gesucht und eine Maßnahme mit Verantwortlichem und Termin in die Maßnahmenliste eingetragen. Drei Monate nach der Umsetzung wird geprüft, ob die Maßnahme gewirkt hat.
===
## 8 Montage, Kennzeichnung, Aufzeichnungen und Verbesserung
!! 8.1 Montage
Für jede Baustelle mit Tragwerk gibt es eine Montageanweisung des Projektleiters mit Montagefolge, Hebezeugen, Zwischenzuständen und Verbänden. Vorgespannte Schraubverbindungen werden nach AA-07 angezogen und protokolliert. Baustellenschweißungen an tragenden Teilen brauchen die Zustimmung der Schweißaufsicht und einen Witterungsschutz.

!! 8.2 CE-Kennzeichnung und Leistungserklärung
Für jedes ausgelieferte tragende Bauteil oder jeden Bausatz stellt der Projektleiter eine Leistungserklärung aus, die Qualitätsmanagerin vergibt die laufende Nummer (Format LE-Jahr-Nummer). Das CE-Zeichen steht am Lieferschein, bei Einzelteilen zusätzlich am Typenschild. Reine Geländer ohne tragende Funktion für das Bauwerk fallen nicht unter die EN 1090 und erhalten kein CE-Zeichen.

!! 8.3 Aufzeichnungen und Aufbewahrung
Die Auftragsakte enthält: Vertragsprüfung, freigegebene Zeichnungen, Laufzettel, Zuschnittlisten mit Chargen, Werkstoffbescheinigungen, Schweißplan, Prüfberichte, Protokolle der Verzinkerei, Montage- und Abnahmeprotokolle, Leistungserklärung.
Auftragsakten zu Bauteilen mit CE-Kennzeichnung werden zehn Jahre ab Auslieferung aufgehoben, die ersten drei Jahre im Büro, danach im Archivraum über der Garderobe. Akten zu sonstigen Aufträgen bleiben sieben Jahre. Schweißerbescheinigungen und Verfahrensprüfungen bleiben, solange sie gelten, und danach noch zehn Jahre. Die elektronische Ablage wird täglich gesichert. Vernichtet wird nur nach Freigabe der kaufmännischen Leitung, durch einen Aktenvernichtungsdienst mit Bestätigung.

!! 8.4 Interne Audits
Jeder Bereich wird mindestens einmal in drei Jahren intern auditiert, das Schweißen und die werkseigene Produktionskontrolle jährlich. Auditiert wird nie die eigene Arbeit. Den Auditplan erstellt die Qualitätsmanagerin im Dezember für das Folgejahr.

!! 8.5 Managementbewertung
Im ersten Quartal bewertet die Geschäftsführung das System anhand von Kennzahlen, Auditergebnissen, Reklamationen, Unfällen, Lieferantenbewertung und dem Stand der Maßnahmen. Das Ergebnis sind Ziele und Maßnahmen für das laufende Jahr.

!! 8.6 Vorschläge
Verbesserungsvorschläge können formlos beim Vorgesetzten oder im Briefkasten beim Schwarzen Brett abgegeben werden. Jeder Vorschlag bekommt binnen vier Wochen eine Antwort. Umgesetzte Vorschläge werden mit 50 bis 500 EUR prämiert.
""", fusszeile="Achleitner Metallbau GmbH · QM-Handbuch Rev. 7 · gültig ab 01.02.2024", titel="QM-Handbuch")


def _aa(nr: str, titel: str, rev: str, datum: str, zweck: str, gilt: str, wer: str, ablauf: list[str],
        doku: str, mitgeltend: str, zusatz: list[str] | None = None) -> str:
    z = [KOPF, "", f"# Arbeitsanweisung AA-{nr}: {titel}", "",
         f">> Revision {rev} vom {datum} · erstellt: S. Zmugg · freigegeben: Ing. T. Wurzinger", "",
         "## 1 Zweck", zweck, "", "## 2 Geltungsbereich", gilt, "", "## 3 Zuständigkeit", wer, "", "## 4 Ablauf"]
    z += [f"4.{i} {a}" for i, a in enumerate(ablauf, 1)]
    z += [""] + (zusatz or [])
    z += ["## 5 Aufzeichnungen", doku, "", "## 6 Mitgeltende Unterlagen", mitgeltend]
    return "\n".join(z)


AA = Q + "Arbeitsanweisungen/"

dok(AA + "AA-01_Wareneingang_Stahl.pdf", "pdf", _aa(
    "01", "Wareneingangsprüfung von Stahl und Halbzeug", "3", "01.02.2024",
    "Es soll sichergestellt sein, dass nur Material in die Fertigung kommt, das der Bestellung entspricht und für das die verlangten Bescheinigungen vorliegen.",
    "Alle Anlieferungen von Trägern, Blechen, Rohren, Hohlprofilen und Stabstahl an beiden Standorten.",
    "Lagerist oder die Person, die die Ware übernimmt. Bei Abweichungen entscheidet der Einkauf, bei Material für tragende Bauteile gemeinsam mit der Schweißaufsicht.",
    ["Lieferschein mit der Bestellung vergleichen: Werkstoff, Abmessung, Stückzahl, Länge. Die Bestellnummer steht am Lieferschein.",
     "Sichtkontrolle beim Abladen: Transportschäden, starke Narben, Walzfehler, Dopplungen an Blechkanten, verbogene Träger. Rostgrad schlechter als C wird nicht angenommen.",
     "Stichprobe der Maße: an jedem zehnten Stab oder Blech Dicke und Breite mit dem Messschieber, bei Trägern die Höhe und Flanschbreite. Geradheit bei Trägern über 8 m mit der Schnur.",
     "Kennzeichnung prüfen: Schmelzennummer und Werkstoff müssen am Material stehen (Stempel, Farbsignierung oder Etikett) und zur Bescheinigung passen.",
     "Bescheinigung prüfen: Für tragende Teile Abnahmeprüfzeugnis 3.1 nach EN 10204, für untergeordnete Teile Werkszeugnis 2.2. Fehlt das Zeugnis, kommt das Material in das rot markierte Sperrregal.",
     "Material einlagern: S235 erhält keine Farbmarkierung, S355 eine gelbe Stirnseite, Edelstahl wird ausschließlich im Edelstahlregal mit Kunststoffauflagen gelagert.",
     "Lieferschein mit Datum und Kurzzeichen abzeichnen und noch am selben Tag in das Fach des Einkaufs legen. Die Zeugnisse scannt das Sekretariat und legt sie unter der Schmelzennummer ab."],
    "Abgezeichneter Lieferschein, Zeugnisse, bei Abweichungen das Formular F-07 Mängelrüge an den Lieferanten (binnen zwei Arbeitstagen, mit Fotos).",
    "QM-Handbuch Kapitel 5, AA-02, Formular F-07, Liste der freigegebenen Lieferanten."), fusszeile="AA-01 Rev. 3 · Seite gilt nur am Tag des Ausdrucks")

dok(AA + "AA-02_Kennzeichnung_Zuschnitt.docx", "docx", _aa(
    "02", "Kennzeichnung und Rückverfolgbarkeit beim Zuschnitt", "2", "02.05.2022",
    "Jedes tragende Teil soll bis zur Schmelze des Vormaterials zurückverfolgt werden können, wie es die EN 1090-2 ab EXC2 verlangt.",
    "Zuschnitt an Bandsäge, Plasmaanlage, Schere und Brennschneider für alle Aufträge, auf deren Zuschnittliste die Spalte Charge vorgesehen ist.",
    "Der Mitarbeiter am Zuschnitt. Die Arbeitsvorbereitung stellt die Zuschnittliste bereit, der Werkstattleiter kontrolliert stichprobenweise.",
    ["Vor dem ersten Schnitt die Schmelzennummer vom Stab oder Blech ablesen und in die Zuschnittliste eintragen.",
     "Jedes abgeschnittene Teil sofort mit Auftragsnummer, Positionsnummer und den letzten vier Stellen der Schmelzennummer beschriften. Verwendet wird der weiße Lackstift, bei Teilen, die verzinkt werden, der zinkfeste Signierstift oder ein Schlagstempel mit runden Kanten (keine scharfkantigen Stempel an Zugstäben).",
     "Wird ein Stab aufgebraucht und ein neuer aus einer anderen Schmelze begonnen, eine neue Zeile in der Zuschnittliste beginnen.",
     "Das Reststück wieder beschriften, bevor es ins Restelager kommt: Werkstoff, Schmelze, Länge. Reste unter 300 mm kommen in den Schrott.",
     "Reste, deren Kennzeichnung nicht mehr lesbar ist, bekommen einen blauen Farbpunkt und dürfen nur noch für nicht tragende Teile verwendet werden.",
     "Bei Plasmazuschnitt schreibt die Anlage die Positionsnummer mit dem Markierbrenner. Die Schmelze der Blechtafel wird am Schachtelplan vermerkt, der Plan kommt zur Zuschnittliste.",
     "Die ausgefüllte Zuschnittliste geht mit dem Laufzettel zur Arbeitsvorbereitung zurück."],
    "Zuschnittliste mit Schmelzennummern und Kurzzeichen, Schachtelpläne. Ablage in der Auftragsakte.",
    "QM-Handbuch Kapitel 5.4, AA-01."), autor="Sandra Zmugg")

dok(AA + "AA-03_Schweisszusaetze_Lagerung.docx", "docx", _aa(
    "03", "Lagerung und Rücktrocknung von Schweißzusätzen", "4", "11.09.2023",
    "Feuchte Schweißzusätze verursachen Poren und wasserstoffbedingte Risse. Die Anweisung regelt Lagerung, Ausgabe und Rücktrocknung.",
    "Stabelektroden, Massivdrähte, Fülldrähte, WIG-Stäbe und Schutzgase in der Werkstatt und auf Montage.",
    "Ausgabe durch den Werkstattleiter oder die Vorarbeiter. Jeder Schweißer ist für die Zusätze an seinem Platz verantwortlich.",
    ["Lagerung im Zusatzwerkstofflager neben dem Meisterbüro: trocken, mindestens 18 Grad, höchstens 60 Prozent Luftfeuchte. Das Hygrometer wird jeden Montag abgelesen und in die Liste an der Tür eingetragen.",
     "Ausgabe nach dem Grundsatz: Was zuerst kam, geht zuerst hinaus. Auf jeder Packung steht das Eingangsdatum.",
     "Basische Stabelektroden werden vor Gebrauch zwei Stunden bei 350 Grad im Trockenofen rückgetrocknet und danach im beheizten Köcher bei 120 Grad am Arbeitsplatz gehalten. Sie dürfen höchstens dreimal rückgetrocknet werden. Rutilelektroden werden nicht rückgetrocknet.",
     "Vakuumverpackte Elektroden dürfen ohne Rücktrocknung verschweißt werden, wenn die Packung unbeschädigt war und innerhalb einer Schicht aufgebraucht wird.",
     "Drahtspulen bleiben bis zum Einsatz in der Originalverpackung. Über das Wochenende und im Betriebsurlaub wird die Spule mit einer Haube abgedeckt oder ausgebaut und ins Lager gebracht.",
     "Fülldraht ist besonders empfindlich: Angebrochene Spulen kommen über Nacht ins Lager. Draht mit Flugrost wird nicht verwendet.",
     "Auf Montage werden Elektroden nur im Köcher mitgenommen. Was am Abend übrig ist und im Freien offen lag, wird in der Werkstatt rückgetrocknet oder entsorgt.",
     "Die Charge des verwendeten Zusatzes wird bei EXC2-Aufträgen am Laufzettel eingetragen."],
    "Liste Raumklima, Trocknungsbuch am Ofen (Datum, Type, Charge, Zahl der Trocknungen), Chargen am Laufzettel.",
    "QM-Handbuch Kapitel 6.4, Datenblätter der Hersteller, Schweißanweisungen."), autor="Sandra Zmugg")

dok(AA + "AA-04_Sichtpruefung_Schweissnaehte.pdf", "pdf", _aa(
    "04", "Sichtprüfung von Schweißnähten", "3", "02.05.2022",
    "Alle Schweißnähte werden vor der Oberflächenbehandlung zu 100 Prozent sichtgeprüft. Die Anweisung legt fest, wie geprüft wird und was zulässig ist.",
    "Alle Schweißnähte an tragenden Bauteilen. Für Geländer und untergeordnete Teile gilt sie sinngemäß.",
    "Der Schweißer prüft die eigene Naht. Die Abnahme macht ein Sichtprüfer mit Qualifikation (derzeit Hodžić, Reinisch, Zmugg). Bei Unklarheiten entscheidet die Schweißaufsicht.",
    ["Naht und 20 mm daneben reinigen: Schlacke, Spritzer und Silikatinseln entfernen. Nicht überschleifen, bevor geprüft ist.",
     "Beleuchtung mindestens 500 Lux an der Prüfstelle, Betrachtungsabstand höchstens 600 mm, Winkel nicht flacher als 30 Grad. In Ecken und Kästen die Handlampe und den Spiegel verwenden.",
     "Nahtdicke von Kehlnähten mit der Schweißnahtlehre an mindestens drei Stellen je Naht messen. Sollmaß laut Zeichnung, Unterschreitung ist nicht zulässig.",
     "Bewertung nach EN ISO 5817: Für EXC2 gilt Bewertungsgruppe C, für die Unregelmäßigkeiten Einbrandkerbe, Schweißgutüberlauf, Zündstelle und offener Endkraterlunker gilt Gruppe D.",
     "Nicht zulässig sind in jedem Fall: Risse, Bindefehler, nicht aufgefüllte Endkrater an tragenden Nähten, Oberflächenporen an Teilen, die verzinkt werden.",
     "Einbrandkerben bis 0,5 mm Tiefe sind bei Blechdicken über 3 mm zulässig, wenn der Übergang weich ist. Tiefere Kerben werden nachgeschweißt und verschliffen.",
     "Fehlerhafte Stellen mit gelber Kreide markieren, nach der Reparatur erneut prüfen. Reparaturen an tragenden Nähten am Laufzettel vermerken.",
     "Geprüfte Bauteile am Laufzettel mit Kurzzeichen, Datum und Ergebnis abzeichnen. Erst dann geht das Teil zur Verzinkerei oder in die Beschichtung."],
    "Laufzettel, bei Aufträgen mit Prüfplan zusätzlich das Sichtprüfprotokoll F-09.",
    "QM-Handbuch Kapitel 7.1, EN ISO 17637, EN ISO 5817, EN 1090-2 Tabelle zu Abnahmekriterien."), fusszeile="AA-04 Rev. 3 · Seite gilt nur am Tag des Ausdrucks")

dok(AA + "neu (2).docx", "docx", _aa(
    "05", "Vorbereitung von Bauteilen für das Feuerverzinken", "2", "17.04.2023",
    "Bauteile sollen so gebaut und vorbereitet sein, dass sie in der Verzinkerei gefahrlos getaucht werden können und ohne Fehlstellen zurückkommen.",
    "Alle Bauteile, die zur Verzinkerei Obersteier oder zu einem anderen Lohnverzinker gehen.",
    "Konstruktion: Projektleiter und Arbeitsvorbereitung (Löcher in der Zeichnung). Ausführung: Schlosser. Kontrolle vor dem Verladen: Werkstattleiter.",
    ["Hohlprofile und geschlossene Kästen brauchen an jedem Ende Zulauf- und Entlüftungsöffnungen, diagonal gegenüber und so nahe an der Ecke wie möglich. Fehlen sie, kann das Bauteil im Zinkbad explodieren. Die Verzinkerei weist solche Teile zurück.",
     "Lochgrößen als Richtwert: Rohr oder Profil bis 40 mm Durchmesser 10 mm, bis 80 mm 14 mm, bis 120 mm 20 mm, darüber je Ende zwei Löcher mit 20 mm. Kopf- und Fußplatten werden in den Ecken ausgeklinkt.",
     "Überlappungen und Laschen über 100 cm² Kontaktfläche umlaufend dicht schweißen oder mit einer Entlastungsbohrung versehen.",
     "Schweißnähte sauber von Schlacke befreien, Spritzer entfernen. Trennspray auf Silikonbasis ist verboten, es gibt graue Fehlstellen. Erlaubt ist nur das Spray aus dem blauen Kanister.",
     "Alte Farbe, Lackstift, Fett und Aufkleber entfernen. Beschriftet wird nur mit dem zinkfesten Signierstift oder einem eingeschlagenen Kennzeichen.",
     "Größte Abmessungen beachten: Der Kessel des Verzinkers misst 12,5 m Länge, 1,6 m Breite und 2,8 m Tiefe, das höchste Stückgewicht beträgt 6 t. Längere Teile nur nach Rücksprache (Doppeltauchung).",
     "Gewinde und Passflächen, die zinkfrei bleiben sollen, mit der Abdeckpaste bestreichen und am Lieferschein vermerken.",
     "Anhängelöcher oder Ösen vorsehen. Lange, schlanke Teile wie Geländerholme auf Verzug hinweisen und gebündelt anliefern.",
     "Auf dem Lieferschein an die Verzinkerei stehen: Auftragsnummer, Stückzahl, geschätztes Gewicht, Norm EN ISO 1461 und Sonderwünsche (zum Beispiel für spätere Beschichtung nicht passivieren)."],
    "Durchschlag des Lieferscheins an die Verzinkerei, Wiegeschein und Werksbescheinigung der Verzinkerei bei der Rücklieferung.",
    "QM-Handbuch Kapitel 6.6, EN ISO 1461, EN ISO 14713-2, Merkblatt der Verzinkerei."), autor="Sandra Zmugg", nn=True)

dok(AA + "AA-06_Pulverbeschichtung.pdf", "pdf", _aa(
    "06", "Vorbehandlung und Pulverbeschichtung", "5", "22.04.2024",
    "Die Beschichtung soll haften, die verlangte Schichtdicke haben und optisch der Bestellung entsprechen.",
    "Pulverbeschichtung von Stahl, verzinktem Stahl und Aluminium am Standort Bahnhofstraße.",
    "Vorarbeiter Pulverbeschichtung. Die Prüfungen macht der Beschichter selbst, die Qualitätsmanagerin prüft stichprobenweise einmal im Monat.",
    ["Teile bei der Übernahme auf Beschädigungen, Zinkspitzen und Schweißspritzer kontrollieren. Zinkspitzen und Tropfnasen werden von der Schlosserei abgearbeitet, nicht in der Beschichtung.",
     "Vorbehandlung Stahl schwarz: entfetten, strahlen auf Sa 2½, binnen vier Stunden beschichten.",
     "Vorbehandlung verzinkter Stahl: Sweepen mit nichtmetallischem Strahlmittel bei höchstens 3 bar, danach entstauben. Zwischen Sweepen und Beschichten dürfen höchstens zwölf Stunden liegen. Vor dem Pulvern 20 Minuten bei 200 Grad ausgasen lassen, sonst entstehen Bläschen.",
     "Vorbehandlung Aluminium: chromfreie Konversionsschicht im Sprühverfahren, mit vollentsalztem Wasser nachspülen, trocknen.",
     "Aufhängen: Kontaktstellen an nicht sichtbaren Flächen, Gehänge monatlich entlacken, Erdung prüfen.",
     "Pulverauftrag laut Auftragszettel (Farbton, Glanzgrad, Struktur). Für Außenbauteile nur Fassadenqualität. Bei Duplex auf Zink zuerst Epoxid-Grundierung, angelieren, dann Decklack.",
     "Einbrennen nach Datenblatt des Pulvers, üblich sind 10 Minuten bei 190 Grad Objekttemperatur. Dickwandige Teile über 8 mm brauchen länger, die Objekttemperatur wird mit dem Anlegefühler kontrolliert. Seit April 2024 wird die Ofentemperatur vierteljährlich mit dem Datenlogger an sechs Stellen vermessen.",
     "Prüfung je Charge: Schichtdicke an fünf Stellen (Soll 60 bis 120 Mikrometer einschichtig, Duplex mindestens 140), Gitterschnitt an einem Probeblech (Kennwert 0 oder 1), Sichtprüfung aus drei Metern Abstand im Tageslicht.",
     "Verpacken erst nach vollständigem Abkühlen, mit Vlies oder Schaumfolie, nie mit Luftpolsterfolie direkt auf der Fläche (Abdrücke)."],
    "Chargenprotokoll Pulverbeschichtung F-14 mit Pulvercharge, Ofenprogramm, Schichtdicken und Gitterschnitt.",
    "QM-Handbuch Kapitel 6.6, Datenblätter Lackwerk Südsteiermark, EN 13438, EN ISO 2409."), fusszeile="AA-06 Rev. 5 · Seite gilt nur am Tag des Ausdrucks")

dok(AA + "AA-07_HV-Verschraubung.docx", "docx", _aa(
    "07", "Anziehen vorgespannter Schraubverbindungen", "2", "16.10.2023",
    "Planmäßig vorgespannte Verbindungen sollen die geforderte Vorspannkraft sicher erreichen. Angewendet wird das kombinierte Verfahren nach EN 1090-2.",
    "Alle Verbindungen, die in der Zeichnung als vorgespannt gekennzeichnet sind, in der Werkstatt und auf Montage. Verwendet werden Garnituren HV 10.9 der Klasse K1, feuerverzinkt, aus einer Lieferung je Verbindung.",
    "Der Obermonteur oder der von ihm bestimmte Monteur. Kontrolle und Protokoll: Obermonteur. Die Schweißaufsicht prüft die Protokolle stichprobenweise.",
    ["Garnituren bis zum Einbau in der Originalverpackung und trocken lagern. Nicht nachschmieren, keine Teile verschiedener Hersteller mischen. Scheiben mit der Fase zum Schraubenkopf beziehungsweise zur Mutter.",
     "Kontaktflächen müssen sauber sein, frei von Öl, Farbe und Zinkpickeln. Klaffungen über 2 mm mit Futterblechen ausgleichen.",
     "Erster Schritt: Alle Schrauben eines Anschlusses von der Mitte nach außen mit dem Voranziehmoment anziehen. Der Drehmomentschlüssel muss kalibriert sein (Plakette beachten).",
     "Lage von Mutter und Schraube mit einem durchgehenden Farbstrich markieren.",
     "Zweiter Schritt: um den Weiterdrehwinkel weiterdrehen. Bei Klemmlängen unter dem Zweifachen des Durchmessers 60 Grad, bis zum Sechsfachen 90 Grad, bis zum Zehnfachen 120 Grad.",
     "Jede zehnte Schraube, mindestens aber zwei je Anschluss, kontrolliert der Obermonteur am Farbstrich. Überdrehte oder gelöste Garnituren werden ausgebaut und nicht wiederverwendet.",
     "Fertig angezogene Anschlüsse mit einem grünen Punkt kennzeichnen."],
    "Montageprotokoll Verschraubung F-16 mit Anschluss, Schraubengröße, Charge, Moment, Winkel, Schlüsselnummer und Unterschrift.",
    "QM-Handbuch Kapitel 8.1, EN 1090-2 Abschnitt 8, EN 14399-4, Prüfmittelliste.",
    zusatz=["!! Voranziehmomente für HV 10.9, Klasse K1",
            "| Gewinde | Voranziehmoment | Vorspannkraft |",
            "| M12 | 75 Nm | 59 kN |", "| M16 | 190 Nm | 110 kN |", "| M20 | 340 Nm | 172 kN |",
            "| M24 | 600 Nm | 247 kN |", "| M27 | 940 Nm | 321 kN |", ""]), autor="Sandra Zmugg")

# --- Schweißer-Prüfungsbescheinigungen (Serie, Scans) ------------------------
PRUEFSTELLE = [">> Prüfstelle für Schweißtechnik Steiermark-Süd", ">> akkreditierte Prüf- und Inspektionsstelle",
               ">> Technologiepark 4, 8020 Graz · Tel. 0316 555 73 20", ">> pruefstelle@schweisstechnik-sued.example"]


def _schweisser(nr: str, name: str, geb: str, kennz: str, bezeichnung: str, zeilen: list[tuple[str, str, str]],
                pruefstueck: str, ergebnisse: list[tuple[str, str]], datum: str, gueltig: str, pruefer: str,
                hinweis: str) -> str:
    z = list(PRUEFSTELLE) + ["", "# Schweißer-Prüfungsbescheinigung", "", "!! nach EN ISO 9606-1", "",
                             f">> Bescheinigung Nr. {nr}",
                             f"Bezeichnung: {bezeichnung}", "",
                             f"Name des Schweißers: {name}", f"Geburtsdatum: {geb}", f"Kennzeichen (Stempel): {kennz}",
                             "Arbeitgeber: Achleitner Metallbau GmbH, Industriestraße 8, 8472 Sankt Veit am Forst",
                             f"Prüfstück: {pruefstueck}", "",
                             "| Merkmal | Prüfstück | Geltungsbereich |"]
    z += [f"| {a} | {b} | {c} |" for a, b, c in zeilen]
    z += ["", "| Prüfung | Ergebnis |"] + [f"| {a} | {b} |" for a, b in ergebnisse]
    z += ["", f"Datum der Prüfung: {datum}", f"Gültig bis: {gueltig}", hinweis, "",
          "Die Bescheinigung bleibt nur gültig, wenn die Schweißaufsicht des Arbeitgebers alle sechs Monate bestätigt, dass der Schweißer im Geltungsbereich gearbeitet hat.",
          "", f"Prüfer: {pruefer}", "Graz, " + datum]
    return "\n".join(z)


SP = Q + "Schweissen/Pruefbescheinigungen/"
_ERG_BW = [("Sichtprüfung", "bestanden"), ("Durchstrahlungsprüfung", "bestanden"), ("Biegeprüfung", "bestanden")]

dok(SP + "Pruefbescheinigung_Reinisch_135.pdf", "scan", _schweisser(
    "9606-22-1187", "Christoph Reinisch", "23.08.1986", "CR", "EN ISO 9606-1 135 P BW FM1 S s12 PF ss nb",
    [("Schweißprozess", "135 (MAG, Massivdraht)", "135, 138"),
     ("Produktform", "Blech", "Blech, Rohr ab 500 mm Durchmesser"),
     ("Nahtart", "Stumpfnaht (BW)", "Stumpfnähte, Kehlnähte"),
     ("Schweißzusatz", "FM1, Massivdraht G3Si1", "FM1, FM2"),
     ("Schweißgutdicke", "12 mm", "ab 3 mm"),
     ("Schweißposition", "PF (steigend)", "PA, PB, PC, PF"),
     ("Nahtausführung", "einseitig ohne Badsicherung", "alle außer mit Formiergas")],
    "Blech S355J2+N, 300 x 250 x 12 mm, V-Naht", _ERG_BW, "14.11.2022", "13.11.2024",
    "Ing. Walter Stoiser", "Verlängerung um zwei Jahre durch den Prüfer nach Abschnitt 9.3 b möglich."),
    stempel="BESTANDEN|Prüfstelle Steiermark-Süd", stempel_pos=(0.55, 0.9))

dok(SP + "Pruefbescheinigung_Kowald_135_Kehlnaht.pdf", "scan", _schweisser(
    "9606-22-1188", "Stefan Kowald", "02.12.1991", "SK", "EN ISO 9606-1 135 P FW FM1 S t10 PB ml",
    [("Schweißprozess", "135 (MAG, Massivdraht)", "135, 138"),
     ("Produktform", "Blech", "Blech, Rohr ab 500 mm Durchmesser"),
     ("Nahtart", "Kehlnaht (FW)", "nur Kehlnähte"),
     ("Schweißzusatz", "FM1, Massivdraht G3Si1", "FM1, FM2"),
     ("Werkstoffdicke", "10 mm", "ab 3 mm"),
     ("Schweißposition", "PB (horizontal)", "PA, PB"),
     ("Nahtausführung", "mehrlagig", "einlagig, mehrlagig")],
    "T-Stoß S355J2+N, 2 Bleche 200 x 150 x 10 mm, a = 7 mm",
    [("Sichtprüfung", "bestanden"), ("Bruchprüfung", "bestanden"), ("Makroschliff (2 Stück)", "bestanden")],
    "14.11.2022", "13.11.2024", "Ing. Walter Stoiser",
    "Stumpfnähte sind durch diese Prüfung nicht abgedeckt. Verlängerung um zwei Jahre durch den Prüfer nach Abschnitt 9.3 b möglich."),
    stempel="BESTANDEN|Prüfstelle Steiermark-Süd", stempel_pos=(0.55, 0.9))

dok(SP + "scan_0052.pdf", "scan", _schweisser(
    "9606-22-1189", "Manfred Trummer", "17.05.1974", "MT", "EN ISO 9606-1 111 P BW FM1 B s10 PE ss nb",
    [("Schweißprozess", "111 (Lichtbogenhandschweißen)", "111"),
     ("Produktform", "Blech", "Blech, Rohr ab 500 mm Durchmesser"),
     ("Nahtart", "Stumpfnaht (BW)", "Stumpfnähte, Kehlnähte"),
     ("Schweißzusatz", "FM1, Umhüllung basisch (B)", "FM1, FM2, alle Umhüllungen außer Zellulose"),
     ("Schweißgutdicke", "10 mm", "ab 3 mm"),
     ("Schweißposition", "PE (Überkopf)", "PA, PB, PC, PD, PE"),
     ("Nahtausführung", "einseitig ohne Badsicherung", "alle")],
    "Blech S355J2+N, 300 x 250 x 10 mm, V-Naht", _ERG_BW, "15.11.2022", "14.11.2024",
    "Ing. Walter Stoiser",
    "Der Schweißer wird überwiegend auf Baustellen eingesetzt. Verlängerung um zwei Jahre durch den Prüfer nach Abschnitt 9.3 b möglich."),
    guete="schlecht", nn=True)

dok(SP + "scan_0053.pdf", "scan", _schweisser(
    "9606-24-0263", "Milan Jovanović", "09.01.1989", "MJ", "EN ISO 9606-1 141 T BW FM5 S s3,9 D60,3 H-L045 ss nb",
    [("Schweißprozess", "141 (WIG)", "141, 142, 143, 145"),
     ("Produktform", "Rohr", "Rohr, Blech"),
     ("Nahtart", "Stumpfnaht (BW)", "Stumpfnähte, Kehlnähte"),
     ("Schweißzusatz", "FM5, Stab W 19 12 3 L (nichtrostend, austenitisch)", "FM5"),
     ("Schweißgutdicke", "3,9 mm", "3 bis 7,8 mm"),
     ("Rohraußendurchmesser", "60,3 mm", "ab 30,2 mm"),
     ("Schweißposition", "H-L045 (Rohr 45 Grad geneigt, steigend)", "alle außer fallend"),
     ("Nahtausführung", "einseitig ohne Badsicherung, mit Formiergas", "alle")],
    "Rohr 1.4404, 60,3 x 3,9 mm, Länge 2 x 125 mm",
    [("Sichtprüfung", "bestanden"), ("Durchstrahlungsprüfung", "bestanden"), ("Biegeprüfung (4 Proben)", "bestanden")],
    "21.03.2024", "20.03.2027", "Dipl.-Ing. Renate Fasching",
    "Gültigkeit drei Jahre nach Abschnitt 9.3 a, danach Wiederholungsprüfung."),
    stempel="BESTANDEN|Prüfstelle Steiermark-Süd", stempel_pos=(0.55, 0.9), nn=True)

dok(SP + "Pruefbescheinigung_Hodzic_136.pdf", "scan", _schweisser(
    "9606-23-0514", "Elvir Hodžić", "30.06.1966", "EH", "EN ISO 9606-1 136 P BW FM1 R s20 PA ss mb",
    [("Schweißprozess", "136 (MAG, Fülldraht)", "136, 138"),
     ("Produktform", "Blech", "Blech, Rohr ab 500 mm Durchmesser"),
     ("Nahtart", "Stumpfnaht (BW)", "Stumpfnähte, Kehlnähte"),
     ("Schweißzusatz", "FM1, Fülldraht rutil (R)", "FM1, FM2, Fülldraht R und P"),
     ("Schweißgutdicke", "20 mm", "ab 3 mm, unbegrenzt"),
     ("Schweißposition", "PA (Wannenlage)", "PA"),
     ("Nahtausführung", "einseitig mit Badsicherung (Keramik)", "einseitig mit Badsicherung, beidseitig")],
    "Blech S355J2+N, 350 x 300 x 20 mm, V-Naht mit keramischer Badsicherung",
    [("Sichtprüfung", "bestanden"), ("Ultraschallprüfung", "bestanden"), ("Biegeprüfung (Seitenbiegeproben)", "bestanden")],
    "09.05.2023", "08.05.2025", "Ing. Walter Stoiser",
    "Verlängerung um zwei Jahre durch den Prüfer nach Abschnitt 9.3 b möglich."),
    stempel="BESTANDEN|Prüfstelle Steiermark-Süd", stempel_pos=(0.55, 0.9))

dok(Q + "Schweissen/WPS_Uebersicht.xlsx", "xlsx", blaetter=[
    ("Schweißanweisungen", [
        ["Übersicht der freigegebenen Schweißanweisungen (WPS), geführt von der Schweißaufsicht, Stand 14.06.2024"],
        [],
        ["WPS-Nr.", "Prozess", "Nahtart", "Grundwerkstoff", "Dicke mm", "Position", "Zusatz", "Schutzgas", "Grundlage (WPQR)", "Rev.", "Anmerkung"],
        ["WPS-135-01", 135, "Kehlnaht a3 bis a6, einlagig", "S235, S355", "3 bis 20", "PA, PB", "G3Si1, 1,0 mm", "M21 (18 % CO2)", "WPQR-2015-03", 4, "Standard Halle 1"],
        ["WPS-135-02", 135, "Kehlnaht a7 bis a10, mehrlagig", "S235, S355", "8 bis 40", "PA, PB, PF", "G3Si1, 1,2 mm", "M21 (18 % CO2)", "WPQR-2015-03", 4, ""],
        ["WPS-135-03", 135, "Stumpfnaht V, einseitig", "S235, S355", "6 bis 24", "PA, PF", "G3Si1, 1,2 mm", "M21 (18 % CO2)", "WPQR-2015-04", 3, "Wurzel pendelnd steigend"],
        ["WPS-135-04", 135, "Stumpfnaht DV, beidseitig", "S355", "16 bis 50", "PA", "G3Si1, 1,2 mm", "M21 (18 % CO2)", "WPQR-2018-01", 2, "ab 30 mm vorwärmen 100 Grad"],
        ["WPS-136-01", 136, "Stumpfnaht V mit Keramik", "S355", "10 bis 40", "PA", "T 46 4 P M 1, 1,2 mm", "M21 (18 % CO2)", "WPQR-2019-02", 2, "Binderstöße"],
        ["WPS-136-02", 136, "Kehlnaht a5 bis a8", "S355", "8 bis 40", "PB, PF", "T 46 4 P M 1, 1,2 mm", "M21 (18 % CO2)", "WPQR-2019-02", 2, "Montage mit Windschutz"],
        ["WPS-111-01", 111, "Kehlnaht a3 bis a6", "S235, S355", "3 bis 30", "alle außer PG", "E 42 4 B 42 H5, 3,2 mm", "", "WPQR-2012-01", 5, "Baustelle, Elektroden rückgetrocknet"],
        ["WPS-111-02", 111, "Stumpfnaht V", "S235, S355", "5 bis 20", "PA, PC, PF, PE", "E 42 4 B 42 H5, 2,5 und 3,2 mm", "", "WPQR-2012-01", 5, "Baustelle"],
        ["WPS-141-01", 141, "Stumpfnaht I und V, Rohr", "1.4301, 1.4404", "1,5 bis 8", "alle", "W 19 12 3 L, 1,6 und 2,4 mm", "I1 (Argon), Formiergas N2/H2", "WPQR-2021-01", 2, "Handläufe, Pavillon"],
        ["WPS-141-02", 141, "Kehlnaht a2 bis a4", "1.4301, 1.4404", "1,5 bis 10", "PA, PB, PF", "W 19 12 3 L, 1,6 mm", "I1 (Argon)", "WPQR-2021-01", 2, ""],
        ["WPS-135-05", 135, "Kehlnaht a3 bis a5, Schwarz-Weiß-Verbindung", "S235 an 1.4301", "3 bis 12", "PA, PB", "G 23 12 L Si, 1,0 mm", "M12 (2,5 % CO2)", "WPQR-2022-02", 1, "nur nach Freigabe Schweißaufsicht"],
        ["WPS-783-01", 783, "Bolzenschweißen mit Hubzündung, Kopfbolzen 19 und 22 mm", "S235, S355", "ab 8", "PA", "Kopfbolzen SD1 mit Keramikring", "", "WPQR-2020-01", 1, "Verbunddecken, Arbeitsprüfung je Schicht"],
    ]),
    ("Schweißer", [
        ["Schweißerliste mit Kennzeichen, halbjährliche Bestätigung durch die Schweißaufsicht"],
        [],
        ["Name", "Kennzeichen", "Prozesse", "letzte Bestätigung", "nächste Bestätigung"],
        ["Reinisch Christoph", "CR", "135", "13.05.2024", "13.11.2024"],
        ["Kowald Stefan", "SK", "135 (nur Kehlnaht)", "13.05.2024", "13.11.2024"],
        ["Trummer Manfred", "MT", "111", "14.05.2024", "14.11.2024"],
        ["Jovanović Milan", "MJ", "141", "neu 21.03.2024", "20.09.2024"],
        ["Hodžić Elvir", "EH", "136", "08.05.2024", "08.11.2024"],
    ]),
], autor="Thomas Wurzinger")

# --- Auditbericht (lang, 6 Seiten) --------------------------------------------
CERT = [">> CertAlpin Zertifizierungs GmbH", ">> Managementsysteme · Produktzertifizierung Bau",
        ">> Schillerplatz 12, 4020 Linz", ">> Tel. 0732 555 61 0 · audit@certalpin.example"]
dok(Q + "Audit/Auditbericht_Ueberwachung_2024.pdf", "pdf", "\n".join(CERT) + """

# Auditbericht

!! 1. Überwachungsaudit ISO 9001:2015 und laufende Überwachung der werkseigenen Produktionskontrolle nach EN 1090-1

| Angabe | Inhalt |
| Organisation | Achleitner Metallbau GmbH, Industriestraße 8, 8472 Sankt Veit am Forst |
| Weiterer Standort | Bahnhofstraße 31 (Lager, Pulverbeschichtung) |
| Auftragsnummer | CA-24-03318 |
| Zertifikate | Q-11872 (ISO 9001), 2917-CPR-0466 (EN 1090-1, bis EXC2), S-0466-3 (EN ISO 3834-3) |
| Audittage | 18. und 19. Juni 2024 |
| Leitender Auditor | Dipl.-Ing. Bernhard Oitzinger |
| Fachexperte Schweißtechnik | Ing. Helga Mairhofer |
| Ansprechperson im Betrieb | Sandra Zmugg (Qualitätsmanagement) |
| Berichtsdatum | 24. Juni 2024 |

## 1 Zusammenfassung
Das Audit wurde planmäßig an zwei Tagen an beiden Standorten und auf einer Baustelle durchgeführt. Das Managementsystem ist wirksam eingeführt und wird von der Geschäftsführung sichtbar getragen. Die werkseigene Produktionskontrolle erfüllt die Anforderungen der EN 1090-1 für die Ausführungsklasse EXC2.
Es wurden keine Hauptabweichungen, zwei Nebenabweichungen und sechs Hinweise festgestellt. Das Auditteam empfiehlt die Aufrechterhaltung aller drei Zertifikate unter der Voraussetzung, dass die Korrekturmaßnahmen zu den Nebenabweichungen fristgerecht nachgewiesen werden.
Die Abweichung aus dem Vorjahr (fehlende Chargenangabe auf Zuschnittlisten) wurde geprüft und ist wirksam behoben.
===
## 2 Auditumfang und Ablauf
!! Erster Tag, 18. Juni 2024
| Zeit | Thema | Gesprächspartner |
| 08:00 | Eröffnung, Änderungen seit dem letzten Audit | Geschäftsführung, QM |
| 08:30 | Kontext, Ziele, Managementbewertung, Risiken | G. Achleitner, Mag. Achleitner-Roth |
| 10:00 | Auftragsabwicklung, Vertragsprüfung, Arbeitsvorbereitung | Dipl.-Ing. Lesjak, D. Pölzl |
| 11:30 | Beschaffung, Lieferanten, Wareneingang | J. Feldhofer |
| 13:00 | Fertigung Halle 1 und 2, Schweißen, Zusatzwerkstoffe | Ing. Wurzinger, E. Hodžić |
| 15:30 | Prüfmittel, Fehlerlenkung | S. Zmugg |

!! Zweiter Tag, 19. Juni 2024
| Zeit | Thema | Gesprächspartner |
| 07:30 | Baustelle Landesklinikum Murfeld, Fluchtstiege Trakt C | A. Gschier |
| 10:00 | Standort Bahnhofstraße, Pulverbeschichtung, Lager | F. Wippel |
| 12:30 | Personal, Kompetenz, Schulung | M. Stradner, S. Zmugg |
| 13:30 | Interne Audits, Korrekturmaßnahmen, Dokumentenlenkung | S. Zmugg |
| 15:00 | Abschlussgespräch | Geschäftsführung, Führungskräfte |

!! Stichproben
Eingesehen wurden die Auftragsakten P-2023-041 (Fußgängersteg), P-2024-015 (Lagerhalle, Stahltragwerk) und P-2024-022 (Fluchtstiege), jeweils von der Vertragsprüfung bis zur Leistungserklärung beziehungsweise bis zum aktuellen Stand. Dazu neun Schweißanweisungen, fünf Schweißer-Prüfungsbescheinigungen, die Prüfmittelliste, 14 Werkstoffzeugnisse, die Lieferantenbewertung vom Jänner 2024 und die Protokolle von zwei internen Audits.

!! Nicht auditiert
Die Bereiche Buchhaltung und IT-Betrieb wurden in diesem Jahr nicht betrachtet. Sie sind für das Rezertifizierungsaudit vorgesehen.
===
## 3 Positive Feststellungen
Die Rückverfolgbarkeit vom fertigen Bauteil zur Schmelze war in allen drei geprüften Aufträgen lückenlos. Bei der Lagerhalle konnte für eine zufällig gewählte Stütze (Position 114) innerhalb von vier Minuten das Abnahmeprüfzeugnis vorgelegt werden.
Die Schweißaufsicht ist fachlich sehr gut aufgestellt und in der Werkstatt präsent. Die Schweißanweisungen hängen an den Arbeitsplätzen und sind den Schweißern bekannt.
Der Umgang mit dem Beinahe-Unfall vom Mai (eingerissene Rundschlinge) ist vorbildlich dokumentiert: Ursache, Sofortmaßnahme, Unterweisung und Nachkontrolle sind nachvollziehbar.
Die Fehlersammelliste wird konsequent geführt und monatlich ausgewertet. Die Ursachen der Nacharbeit an den Geländern der Wohnanlage wurden analysiert, die daraus abgeleitete Regel (Fertigung erst nach Naturmaß) ist in die Checkliste der Projektleiter übernommen.
Auf der Baustelle Landesklinikum lagen die Montageanweisung, die Protokolle der vorgespannten Verschraubungen und die Nachweise der Anschlagmittel vollständig vor. Der Obermonteur konnte das kombinierte Vorspannverfahren sicher erklären.
Am Standort Bahnhofstraße wurde nach dem Temperaturproblem am Einbrennofen eine vierteljährliche Ofenvermessung eingeführt. Das ist eine angemessene und wirksame Reaktion.

## 4 Nebenabweichungen
!! NA-1: Prüfmittelüberwachung (ISO 9001 Abschnitt 7.1.5, EN 1090-2 Abschnitt 12)
Feststellung: Das Schichtdickenmessgerät PM-031 in der Pulverbeschichtung trug eine Plakette mit dem Prüftermin 03/2024. Die Kalibrierung war zum Audittag seit knapp drei Monaten überfällig. Das Gerät wurde in dieser Zeit für die Freigabe von 23 Chargen verwendet. In der Prüfmittelliste war der Termin korrekt eingetragen, eine Erinnerung ist nicht erfolgt.
Verlangt: Kalibrierung nachholen, Bewertung der seit März gemessenen Chargen, systematische Terminüberwachung (nicht nur Liste, sondern Vorwarnung).

!! NA-2: Wirksamkeit von Schulungen (ISO 9001 Abschnitt 7.2)
Feststellung: Für sieben von zwölf eingesehenen Schulungen des Jahres 2023 fehlt die im Handbuch festgelegte Beurteilung durch den Vorgesetzten binnen drei Monaten. Betroffen sind unter anderem die Sichtprüferschulung und der Kurs für Ladungssicherung.
Verlangt: Beurteilungen nachholen, Ablauf so ändern, dass die Beurteilung nicht vergessen werden kann.
===
## 5 Hinweise und Verbesserungspotenziale
Hinweise sind keine Abweichungen. Sie müssen nicht beantwortet werden, werden aber beim nächsten Audit angesprochen.

!! H-1 Trocknungsbuch
Im Trocknungsbuch für basische Elektroden fehlt bei vier Einträgen seit Jänner die Angabe, zum wievielten Mal getrocknet wurde. Die Begrenzung auf drei Trocknungen ist so nicht nachweisbar.

!! H-2 Reststücke
Im Restelager lagen zwei Blechreste S355 ohne lesbare Schmelzennummer und ohne den vorgesehenen blauen Punkt. Sie wurden während des Audits gekennzeichnet.

!! H-3 Lieferantenbewertung
Die Verzinkerei wurde trotz dokumentierter Lieferverzüge im ersten Quartal mit der Note 2 für Termintreue bewertet, weil die Bewertung im Jänner erfolgte. Es wird empfohlen, bei auffälligen Lieferanten unterjährig nachzubewerten.

!! H-4 Dokumentenlenkung
Am Schweißplatz 5 hing die Schweißanweisung WPS-135-03 noch in Revision 2 statt in der gültigen Revision 3. Inhaltlich betrifft die Änderung nur die Schreibweise des Schutzgases. Der Aushang wurde sofort getauscht.

!! H-5 Datensicherung der Auftragsakten
Die elektronischen Auftragsakten sind für den Nachweis der Rückverfolgbarkeit unverzichtbar. Nach Auskunft wurde die Wiederherstellung aus der Sicherung zuletzt vor mehr als zwei Jahren erprobt. Eine regelmäßige Probe-Rücksicherung wird empfohlen.

!! H-6 Leistungserklärungen
Die Leistungserklärung LE-2024-009 zum Fußgängersteg nennt als Bezugsdokument die Statik mit dem Index B, ausgeführt wurde laut Akte Index C. Es handelt sich um einen Schreibfehler, die Erklärung sollte berichtigt und dem Kunden neu übermittelt werden.
===
## 6 Fristen und weiteres Vorgehen
Für beide Nebenabweichungen sind innerhalb von 60 Kalendertagen ab dem Abschlussgespräch, das ist bis spätestens 18. August 2024, eine Ursachenanalyse, die Korrektur und die Korrekturmaßnahme samt Nachweisen an die Zertifizierungsstelle zu übermitteln (per Mail an den leitenden Auditor). Die Nachweise werden am Schreibtisch geprüft, ein Nachaudit vor Ort ist nicht vorgesehen. Werden die Nachweise nicht fristgerecht erbracht, kann die Zertifizierungsstelle die Zertifikate aussetzen.

Das nächste Audit ist das Rezertifizierungsaudit für ISO 9001, verbunden mit der laufenden Überwachung nach EN 1090-1. Es ist für Mai 2025 mit einem Umfang von drei Audittagen geplant. Der Termin wird drei Monate vorher abgestimmt. Schwerpunkte laut Auditprogramm: IT-Betrieb und Datensicherung, Buchhaltung und Einkauf, Montage, neue Plasmaschneidanlage (sofern in Betrieb).

Dieser Bericht beruht auf Stichproben. Es können daher Schwächen bestehen, die nicht festgestellt wurden. Der Bericht ist vertraulich und bleibt Eigentum der Zertifizierungsstelle. Die Organisation darf ihn an Kunden und Behörden nur vollständig weitergeben.

Linz, 24. Juni 2024

Dipl.-Ing. Bernhard Oitzinger
Leitender Auditor

Verteiler: Geschäftsführung, Qualitätsmanagement
""", fusszeile="CertAlpin Zertifizierungs GmbH · Auditbericht CA-24-03318 · vertraulich")

dok(Q + "Audit/Massnahmenliste_2024.xlsx", "xlsx", blaetter=[("Maßnahmen", [
    ["Maßnahmenliste Qualitätsmanagement 2024, geführt von S. Zmugg, Stand 30.09.2024"],
    [],
    ["Nr.", "Datum", "Quelle", "Feststellung", "Ursache", "Maßnahme", "Wer", "Termin", "Status", "Wirksamkeit geprüft"],
    ["M-24-01", "15.01.2024", "internes Audit Einkauf", "Bestellungen an die Verzinkerei ohne Normangabe", "alte Textvorlage", "Vorlage Bestellung um EN ISO 1461 ergänzt", "Feldhofer", "31.01.2024", "erledigt", "ja, 02.05.2024"],
    ["M-24-02", "04.03.2024", "Begehung Sicherheitsfachkraft", "Elektroverteiler Halle 1 verstellt", "Platzmangel bei Anlieferung", "Fläche gelb schraffiert, Unterweisung", "Hodžić", "08.03.2024", "erledigt", "ja, 06.06.2024"],
    ["M-24-03", "02.04.2024", "Fehlersammelliste", "2 Chargen Geländer mit mangelhafter Haftung", "Ofentemperatur hinten zu niedrig, Umluftklappe verstellt", "Klappe eingestellt, vierteljährliche Ofenvermessung mit Datenlogger", "Wippel", "30.04.2024", "erledigt", "ja, 15.07.2024"],
    ["M-24-04", "06.05.2024", "Beinahe-Unfall", "Rundschlinge an Flanschkante eingerissen", "kein Kantenschutz, Vorschädigung nicht erkannt", "alle Schlingen geprüft (6 ausgeschieden), Kantenschoner beim Kranschalter, Unterweisung", "Trummer", "31.05.2024", "erledigt", "ja, 02.09.2024"],
    ["M-24-05", "13.05.2024", "Fehlersammelliste", "14 Geländerfelder Sonnleiten zu lang", "Fertigung nach Plan statt nach Naturmaß", "Checkliste Projektleiter: Fertigungsfreigabe Geländer erst nach Naturmaß", "Prettenthaler", "31.05.2024", "erledigt", "offen, Prüfung 12/2024"],
    ["M-24-06", "19.06.2024", "Überwachungsaudit NA-1", "Schichtdickenmessgerät PM-031 überfällig", "Termin nur in Liste, keine Erinnerung", "Gerät am 27.06. kalibriert, 23 Chargen anhand der Rückstellbleche nachgemessen (alle in Ordnung), Kalendererinnerung 6 Wochen vor jedem Termin", "Zmugg", "31.07.2024", "erledigt, Nachweis am 02.08. an Zertifizierer", "offen, Prüfung 01/2025"],
    ["M-24-07", "19.06.2024", "Überwachungsaudit NA-2", "Wirksamkeit von 7 Schulungen nicht beurteilt", "Schulungsblatt bleibt nach dem Kurs in der Personalstelle liegen", "Beurteilungen nachgeholt, Schulungsblatt geht mit Termin an den Vorgesetzten, Personalstelle mahnt", "Stradner, Zmugg", "31.07.2024", "erledigt, Nachweis am 02.08. an Zertifizierer", "offen, Prüfung 01/2025"],
    ["M-24-08", "19.06.2024", "Überwachungsaudit H-1", "Trocknungsbuch: Zahl der Trocknungen fehlt", "Spalte wird übersehen", "neues Formblatt mit Pflichtspalte, Unterweisung der Schweißer", "Hodžić", "31.08.2024", "erledigt", ""],
    ["M-24-09", "19.06.2024", "Überwachungsaudit H-5", "Rücksicherung lange nicht erprobt", "kein fester Termin", "Probe-Rücksicherung zweimal jährlich, erstmals im Oktober", "Pölzl", "31.10.2024", "offen", ""],
    ["M-24-10", "19.06.2024", "Überwachungsaudit H-6", "LE-2024-009 nennt falschen Index der Statik", "Schreibfehler", "Leistungserklärung berichtigt und der Gemeinde neu übermittelt", "Lesjak", "05.07.2024", "erledigt", ""],
    ["M-24-11", "14.08.2024", "Störung", "Serverausfall 12. und 13.08., kein Zugriff auf Zeichnungen", "Netzteil defekt, kein Ersatzteil lagernd", "zweites Netzteil nachgerüstet, Tablets mit lokaler Kopie der Zeichnungen in der Werkstatt", "Pölzl", "30.09.2024", "in Arbeit", ""],
    ["M-24-12", "09.10.2024", "Arbeitsunfall", "Schnittverletzung beim Entgraten von Plasmateilen", "ungeeignete Handschuhe", "Schnittschutzhandschuhe Stufe D beim Plasmatisch, Aushang", "Hodžić", "11.10.2024", "erledigt", ""],
])], autor="Sandra Zmugg")

dok(Q + "Mappe2.xlsx", "xlsx", blaetter=[("2024", [
    ["Fehlersammelliste Fertigung und Montage 2024 (Nacharbeit über 0,5 Stunden)"],
    ["Stundensatz für die Bewertung: 62,00 EUR"],
    [],
    ["lfd. Nr.", "Datum", "Auftrag", "Bauteil", "Fehler", "entdeckt bei", "Ursache", "Nacharbeit Std.", "Material EUR", "Kosten EUR"],
    [1, "11.01.2024", "P-2023-041", "Geländerpfosten Steg", "Fußplatten spiegelverkehrt gebohrt (6 Stück)", "Zusammenbau", "Zeichnung falsch gelesen", 5, 84.00, 394.00],
    [2, "29.01.2024", "Kleinauftrag", "Kellerabgang Fam. Draxler", "Handlauf 40 mm zu kurz", "Montage", "Messfehler beim Aufmaß", 3.5, 46.00, 263.00],
    [3, "20.02.2024", "P-2024-015", "Stütze Pos. 131", "Kopfplatte um 90 Grad verdreht angeschweißt", "Endkontrolle", "Heftfehler", 4, 0.00, 248.00],
    [4, "07.03.2024", "P-2024-015", "Binder Pos. 207", "Bohrbild Firststoß um 8 mm versetzt", "Montage", "Anschlag an der Bohranlage verstellt", 9, 35.00, 593.00],
    [5, "26.03.2024", "P-2024-007", "Geländer Haus 1, 2 Chargen", "Beschichtung besteht Gitterschnitt nicht", "Prüfung Beschichtung", "Ofentemperatur zu niedrig", 31, 612.00, 2534.00],
    [6, "18.04.2024", "P-2024-022", "Podest 2", "Gitterrost-Auflager 5 mm zu hoch", "Selbstprüfung", "Maßkette nicht beachtet", 2.5, 0.00, 155.00],
    [7, "03.05.2024", "P-2024-007", "Geländer Haus 2, 14 Felder", "Feldlänge 35 mm zu groß", "Montage", "Fertigung nach Plan statt Naturmaß", 118, 2484.00, 9800.00],
    [8, "22.05.2024", "P-2024-022", "Wange links, Lauf 3", "Einbrandkerben über 0,5 mm auf 400 mm Länge", "Sichtprüfung", "Stromstärke zu hoch", 3, 0.00, 186.00],
    [9, "12.06.2024", "Kleinauftrag", "Einfahrtstor Hr. Wallner", "Verzug nach dem Verzinken, Tor klemmt", "Montage", "einseitige Blechfüllung", 14, 120.00, 988.00],
    [10, "04.07.2024", "P-2024-015", "Vordach Achse 3", "Entwässerungsbohrungen im Hohlprofil vergessen", "Verzinkerei (Rückweisung)", "Löcher fehlen in der Zeichnung", 6, 0.00, 372.00],
    [11, "25.07.2024", "P-2024-033", "Fassadenpfosten, 3 Stück", "Fremdrost durch Schleifstaub", "Endkontrolle", "neben Schwarzstahl gelagert", 7.5, 95.00, 560.00],
    [12, "10.09.2024", "P-2024-033", "Riegel Pos. 44 bis 51", "Glasfalz 2 mm zu schmal", "Zusammenbau", "falsches Dichtungsprofil angenommen", 11, 210.00, 892.00],
    [13, "02.10.2024", "P-2024-015", "Anschlussbleche, 40 Stück", "Plasmaschnitt mit starkem Bart", "Zuschnitt", "Düse verschlissen, Schneidhöhe falsch", 4.5, 0.00, 279.00],
    [14, "21.10.2024", "Kleinauftrag", "Balkongeländer Fr. Hirzer", "Farbton RAL 7016 glatt statt Feinstruktur", "Übergabe", "Auftragszettel unvollständig", 12, 340.00, 1084.00],
    [],
    ["Summe bis 31.10.2024", "", "", "", "", "", "", 231, 4026.00, 18348.00],
])], autor="Sandra Zmugg", nn=True)

dok(Q + "Pruefmittelliste.xlsx", "xlsx", blaetter=[("Prüfmittel", [
    ["Prüfmittelliste, geführt vom Qualitätsmanagement, Stand 01.07.2024"],
    ["Kalibrierung extern durch Messtechnik Rauch GmbH, wenn nicht anders angegeben"],
    [],
    ["PM-Nr.", "Bezeichnung", "Hersteller, Type", "Seriennr.", "Messbereich", "Standort", "Intervall Monate", "letzte Kalibrierung", "nächste Kalibrierung", "Status"],
    ["PM-003", "Referenzmaßband Stahl 30 m", "Metrica, Klasse I", "R-30177", "0 bis 30 m", "QM-Büro", 60, "10/2021", "10/2026", "in Ordnung"],
    ["PM-007", "Messschieber digital 150 mm", "Präzisa D150", "A19-20441", "0 bis 150 mm", "Halle 1, Zuschnitt", 24, "09/2023", "09/2025", "in Ordnung"],
    ["PM-012", "Messschieber 300 mm", "Präzisa W300", "B17-08812", "0 bis 300 mm", "Halle 1, Meisterbüro", 24, "02/2024", "02/2026", "in Ordnung"],
    ["PM-015", "Schweißnahtlehre", "Kombilehre a-Maß", "ohne", "a 3 bis 15 mm", "Hodžić", 36, "05/2022", "05/2025", "in Ordnung"],
    ["PM-018", "Drehmomentschlüssel", "Torkmaster 340", "TM-66105", "60 bis 340 Nm", "Montagelager", 12, "03/2024", "03/2025", "in Ordnung"],
    ["PM-019", "Drehmomentschlüssel", "Torkmaster 1000", "TM-70233", "200 bis 1000 Nm", "Montagelager", 12, "03/2024", "03/2025", "in Ordnung"],
    ["PM-024", "Kontaktthermometer", "Thermofix K2", "K2-5519", "-50 bis 800 Grad", "Halle 1, Schweißplatz 1", 24, "06/2023", "06/2025", "in Ordnung"],
    ["PM-027", "Winkelmesser digital", "Angulus 200", "AG-1173", "0 bis 360 Grad", "Halle 2", 24, "09/2023", "09/2025", "in Ordnung"],
    ["PM-031", "Schichtdickenmessgerät", "Coatcheck F5", "CC-48830", "0 bis 1500 Mikrometer", "Bahnhofstraße", 12, "06/2024", "06/2025", "in Ordnung, war überfällig (Audit NA-1)"],
    ["PM-033", "Datenlogger Ofentemperatur, 6 Kanäle", "Ovenlog 6", "OL-2290", "bis 400 Grad", "Bahnhofstraße", 24, "04/2024", "04/2026", "neu"],
    ["PM-036", "Erdungsmessgerät (Ohmmeter)", "Megatest 500", "MT-9034", "bis 200 Megaohm", "Bahnhofstraße", 24, "11/2023", "11/2025", "in Ordnung"],
    ["PM-040", "Schweißstromquelle MAG, Platz 1", "Arcus Puls 450", "AP-450-3318", "30 bis 450 A", "Halle 1", 12, "01/2024", "01/2025", "validiert"],
    ["PM-041", "Schweißstromquelle MAG, Platz 2", "Arcus Puls 450", "AP-450-3319", "30 bis 450 A", "Halle 1", 12, "01/2024", "01/2025", "validiert"],
    ["PM-046", "Schweißstromquelle WIG, Platz 6", "Arcus TIG 300 AC/DC", "AT-300-1027", "5 bis 300 A", "Halle 2", 12, "01/2024", "01/2025", "validiert"],
    ["PM-050", "Nivelliergerät", "Optima NL 32", "NL-55120", "", "Montagelager", 24, "08/2022", "08/2024", "überfällig, gesperrt bis zur Prüfung"],
    ["PM-052", "Rotationslaser", "Optima RL 400", "RL-40991", "", "Montagebus 2", 24, "08/2023", "08/2025", "in Ordnung"],
    ["PM-055", "Gitterschnittprüfer", "Crosscut 2 mm", "ohne", "", "Bahnhofstraße", 0, "", "", "nur Sichtkontrolle der Schneiden"],
])], autor="Sandra Zmugg")

dok(Q + "Managementbewertung_2023.pptx", "pptx", folien=[
    ("Managementbewertung für das Jahr 2023", ["Sitzung am 22. Februar 2024", "Teilnehmer: Geschäftsführung, QM, technische Leitung, Werkstattleitung", "Vorbereitung: Sandra Zmugg"]),
    ("Kennzahlen 2023 gegenüber Ziel", [
        "Nacharbeit: 2,6 % der Fertigungsstunden (Ziel 2,0 %) – nicht erreicht",
        "Termintreue: 89 % (Ziel 92 %) – nicht erreicht, Hauptgrund Verzinkung",
        "Kundenreklamationen: 17 (Ziel höchstens 12) – nicht erreicht",
        "Meldepflichtige Arbeitsunfälle: 4 (Ziel höchstens 2) – nicht erreicht",
        "Weiterbildung: 1,1 Tage je Mitarbeiter (Ziel 1,5) – nicht erreicht"]),
    ("Reklamationen nach Art", [
        "Oberfläche und Beschichtung: 7",
        "Maßabweichung bei Geländern: 4",
        "Terminverzug: 3",
        "Montageschäden an fremden Gewerken: 2",
        "Sonstiges: 1",
        "Kosten der Reklamationen gesamt: rund 21.400 EUR"]),
    ("Audits 2023", [
        "Rezertifizierung ISO 9001 im Juni 2023: bestanden, 1 Nebenabweichung (Chargen auf Zuschnittlisten)",
        "Vier interne Audits durchgeführt: Schweißen, Montage, Einkauf, Pulverbeschichtung",
        "11 Maßnahmen aus internen Audits, davon 9 abgeschlossen"]),
    ("Arbeitssicherheit", [
        "4 meldepflichtige Unfälle, 37 Ausfalltage",
        "Zwei Unfälle beim Abladen auf Baustellen, einer am Winkelschleifer, ein Sturz von der Leiter",
        "9 Beinahe-Unfälle gemeldet (2022: 3) – die Meldekultur wird besser",
        "Neue Absaugarme für die Schweißplätze 3 und 4 genehmigt"]),
    ("Lieferanten", [
        "23 Lieferanten bewertet, Durchschnittsnote 1,9",
        "Ein Lieferant für Schrauben gesperrt (falsche Chargenpapiere)",
        "Verzinkerei: Qualität gut, Termine kritisch – Gespräch im März"]),
    ("Beschlüsse und Ziele 2024", [
        "Nacharbeit höchstens 2,0 %, Termintreue mindestens 92 %",
        "Reklamationen höchstens 12, Unfälle höchstens 2",
        "Schulungsbudget auf 38.000 EUR erhöht, Sichtprüferkurs für zwei weitere Mitarbeiter",
        "Naturmaß vor Geländerfertigung als feste Regel prüfen",
        "QM-Handbuch Revision 7 freigegeben"]),
], autor="Sandra Zmugg")

dok(Q + "Formulare/F-11_Reklamationsaufnahme.docx", "docx", KOPF + """

# F-11 Reklamationsaufnahme

>> Formular Rev. 2 vom 01.02.2024

Dieses Blatt füllt aus, wer die Reklamation entgegennimmt, auch am Telefon. Es geht am selben Tag an den zuständigen Projektleiter und in Kopie an das Qualitätsmanagement.

| Feld | Eintrag |
| Reklamation Nr. (vergibt QM) | |
| Datum, aufgenommen von | |
| Kunde, Ansprechperson, Telefon | |
| Auftrag oder Projekt, Lieferdatum | |
| Was wird beanstandet? (Worte des Kunden) | |
| Wo genau? (Bauteil, Achse, Geschoß) | |
| Fotos vorhanden? | ja / nein |
| Gefahr in Verzug? (Absturz, lose Teile) | ja / nein, wenn ja sofort Projektleiter und Obermonteur anrufen |
| Was erwartet der Kunde? | Nachbesserung / Austausch / Preisnachlass / Klärung |
| Zugesagter Rückruf bis | |

!! Vom Projektleiter auszufüllen
| Feld | Eintrag |
| Berechtigt? | ja / nein / teilweise, Begründung |
| Ursache | |
| Sofortmaßnahme | |
| Erledigt am, durch | |
| Kosten (Stunden, Material, Fremdleistung) | |
| Kunde verständigt am | |
| Korrekturmaßnahme nötig? | ja (Nr. in der Maßnahmenliste) / nein |

Hinweis: Der Kunde bekommt binnen fünf Arbeitstagen eine Antwort, zumindest einen Zwischenbescheid. Zusagen über Kostenübernahmen macht nur der Projektleiter.
""", autor="Sandra Zmugg")

# ===========================================================================
# IT
# ===========================================================================
dok(IT + "IT-Betriebshandbuch.pdf", "pdf", KOPF + """

# IT-Betriebshandbuch

>> Version 3.2 vom 30.09.2024 · Verfasser: Dominik Pölzl
>> Verteiler: Geschäftsführung, IT-Dienstleister (nur diese)

## Wozu dieses Handbuch
Dieses Handbuch beschreibt, wie die EDV der Achleitner Metallbau GmbH aufgebaut ist und wie sie betrieben wird. Es soll eine fachkundige Person in die Lage versetzen, den Betrieb aufrechtzuerhalten, wenn der IT-Verantwortliche ausfällt. Es enthält keine Kennwörter. Diese liegen im versiegelten Notfallkuvert (siehe Kapitel 7).

## 1 Zuständigkeiten
| Aufgabe | Zuständig | Vertretung |
| Tagesbetrieb, Benutzer, Arbeitsplätze, Drucker | Dominik Pölzl | Netzwerk Sattler IT-Service e.U. |
| Server, Firewall, Datensicherung (Einrichtung, Störungen) | Netzwerk Sattler IT-Service e.U., Herr Sattler | dessen Techniker Herr Brus |
| Branchensoftware FerroPlan (Aufträge, Kalkulation, Zeiterfassung) | Hotline des Herstellers | D. Pölzl |
| Stahlbau-CAD und Lizenzserver | D. Pölzl | Dipl.-Ing. K. Lesjak |
| Telefonanlage | Netzwerk Sattler IT-Service e.U. | |
| Freigabe von Anschaffungen über 500 EUR | Mag. S. Achleitner-Roth | G. Achleitner |

Der Dienstleister ist werktags von 07:30 bis 17:00 Uhr unter 03453 555 620 erreichbar. Laut Betreuungsvereinbarung beginnt er bei einem Stillstand des Servers binnen vier Stunden mit der Behebung, bei sonstigen Störungen am nächsten Werktag.
===
## 2 Netzwerk und Server
!! 2.1 Standorte
Beide Standorte hängen an Glasfaseranschlüssen der Energie Murfeld (Industriestraße 300/100 Mbit/s, Bahnhofstraße 100/50 Mbit/s). Die Bahnhofstraße ist über einen ständig aufgebauten verschlüsselten Tunnel zwischen den beiden Firewalls angebunden. Fällt der Tunnel aus, kann dort weitergearbeitet werden, soweit keine Daten vom Server gebraucht werden. Die Etikettendrucker im Lager drucken dann nicht.

!! 2.2 Netzbereiche
| Bereich | Adressen | Zweck |
| Büro | 192.168.10.0/24 | Arbeitsplätze, Drucker |
| Server | 192.168.20.0/24 | Server, Speicher, Verwaltung |
| Maschinen | 192.168.30.0/24 | Plasmaanlage, Bohranlage, Säge, vom Büro nur über den Übergaberechner erreichbar |
| Telefonie | 192.168.40.0/24 | Telefonanlage und Apparate |
| Gäste | 192.168.90.0/24 | WLAN für Besucher und Privatgeräte, nur Internet |
| Bahnhofstraße | 192.168.110.0/24 | alle Geräte am zweiten Standort |

!! 2.3 Server
Im Serverraum (Bürotrakt, Erdgeschoß, neben dem Kopierer, versperrt) steht ein Server AMB-SRV01, Baujahr 2021, mit zwei Netzteilen seit August 2024. Darauf laufen vier virtuelle Maschinen:
| Name | Aufgabe |
| AMB-DC01 | Anmeldung, Benutzerverwaltung, Namensauflösung, Druckdienste |
| AMB-FS01 | Dateiablage: Laufwerk P (Projekte), Laufwerk Q (QM), Laufwerk V (Verwaltung), Laufwerk S (Scans) |
| AMB-APP01 | FerroPlan mit Datenbank |
| AMB-LIC01 | Lizenzserver für das Stahlbau-CAD und Übergabedienst für NC-Programme |

Daneben steht ein Netzwerkspeicher AMB-NAS01 (vier Platten, 32 TB nutzbar) ausschließlich für Sicherungen. Server, Speicher, Firewall und der zentrale Switch hängen an einer unterbrechungsfreien Stromversorgung mit 1.500 VA, die rund 25 Minuten überbrückt und dann den Server geordnet herunterfährt. Die Batterie wurde im März 2023 getauscht und ist alle vier Jahre fällig.

!! 2.4 WLAN
Fünf Sendestationen in der Industriestraße (Büro zwei, je Halle eine, Meisterbüro eine), zwei in der Bahnhofstraße. Das interne WLAN ist nur für Firmengeräte, die Anmeldung erfolgt mit einem Gerätezertifikat. Das Gäste-WLAN hat einen Zugangscode, der am Monatsersten wechselt und am Empfang aufliegt.
===
## 3 Arbeitsplätze und Benutzer
!! 3.1 Geräte
Derzeit sind 19 Arbeitsplatzrechner und 9 Notebooks in Verwendung, dazu 6 Tablets (Montage und Werkstatt). Das Verzeichnis führt die IT als Tabelle. Rechner der Technik sind Arbeitsstationen mit Grafikkarte und zwei Bildschirmen, sie werden nach fünf Jahren getauscht, Bürorechner nach sechs.
Auf allen Geräten ist die Festplatte verschlüsselt. Die Wiederherstellungsschlüssel liegen im Verzeichnisdienst und zusätzlich ausgedruckt im Notfallkuvert.

!! 3.2 Eintritt
Die Personalstelle meldet neue Mitarbeiter im Büro spätestens eine Woche vor dem ersten Arbeitstag mit dem Formular IT-01: Name, Abteilung, Vorgesetzter, benötigte Laufwerke und Programme. Die IT legt das Konto an, richtet Postfach und Durchwahl ein und übergibt das Gerät am ersten Tag mit einer halbstündigen Einweisung. Werkstattmitarbeiter bekommen kein persönliches Konto, sie nutzen die Terminals der Zeiterfassung mit ihrem Chip.

!! 3.3 Austritt
Am letzten Arbeitstag sperrt die IT das Konto um 17:00 Uhr. Das Postfach wird 90 Tage aufgehoben und an den Vorgesetzten umgeleitet, danach gelöscht. Geräte, Chip und Schlüssel werden gegen Unterschrift zurückgenommen. Das Diensthandy wird zurückgesetzt, die Rufnummer bleibt bei der Firma.

!! 3.4 Rechte
Zugriffsrechte werden über Gruppen vergeben, nie an einzelne Personen. Das Laufwerk V ist nur für Geschäftsführung, Buchhaltung und Personal sichtbar, der Unterordner Lohn nur für die Personalstelle und die kaufmännische Leitung. Auf Laufwerk P darf die Technik schreiben, alle anderen lesen. Änderungen an Rechten verlangt der Vorgesetzte per Mail, die IT legt die Mail im Ordner Berechtigungen ab.
Administratorrechte am eigenen Rechner hat niemand. Programme installiert die IT.
===
## 4 Datensicherung
!! 4.1 Was gesichert wird
Gesichert werden alle vier virtuellen Maschinen vollständig sowie die Konfiguration der Firewalls und der Telefonanlage. Lokale Daten auf Arbeitsplatzrechnern werden nicht gesichert. Wer Dateien am Desktop ablegt, tut das auf eigenes Risiko.

!! 4.2 Ablauf
| Stufe | Wann | Wohin | Aufbewahrung |
| Tägliche Sicherung | Montag bis Samstag, 22:00 Uhr | Netzwerkspeicher AMB-NAS01 | 30 Tage |
| Stündliche Schnappschüsse der Dateiablage | 07:00 bis 18:00 Uhr | am Server selbst | 14 Tage |
| Wochensicherung | Freitag, 23:30 Uhr | externe Festplatte, verschlüsselt, fünf Platten im Wechsel (Aufkleber A bis E) | 5 Wochen |
| Monatssicherung | erster Samstag im Monat | Rechenzentrum des Dienstleisters in Graz, verschlüsselte Übertragung | 12 Monate |
| Jahressicherung | erster Arbeitstag im Jänner | eigene Festplatte, Bankschließfach Volksbank Murfeld | 10 Jahre |

Die externe Platte der Wochensicherung steckt die kaufmännische Leitung am Montag in der Früh ab und nimmt sie mit nach Hause in ihren privaten Tresor. Dafür bringt sie die älteste Platte zurück und steckt sie an. Ist sie verhindert, übernimmt das der IT-Verantwortliche und verwahrt die Platte im Tresor des Standorts Bahnhofstraße. Zwei Platten dürfen nie gleichzeitig im Bürogebäude liegen.

!! 4.3 Kontrolle
Das Sicherungsprogramm schickt jeden Morgen einen Bericht an die IT und an den Dienstleister. Bleibt der Bericht aus oder meldet er einen Fehler, wird noch am selben Tag nachgesehen. Zweimal jährlich (April und Oktober) wird eine Probe-Rücksicherung gemacht: eine vollständige virtuelle Maschine auf den Testrechner und zehn zufällig gewählte Dateien. Das Ergebnis wird protokolliert.

!! 4.4 Wiederherstellung einzelner Dateien
Versehentlich gelöschte oder überschriebene Dateien der letzten 14 Tage kann jeder selbst über die Vorgängerversionen im Dateimanager zurückholen. Für Älteres bitte ein Mail an die IT mit Pfad und ungefährem Datum.
===
## 5 E-Mail, Internet, Telefon, Drucker
!! 5.1 E-Mail
Die Postfächer liegen bei einem gehosteten Dienst in einem Rechenzentrum in der EU, nicht am eigenen Server. Jedes Postfach fasst 50 GB. Sammeladressen (office, einkauf, buchhaltung, personal, montage, lager, qm) werden an mehrere Personen zugestellt. Anhänge über 25 MB werden nicht verschickt, dafür gibt es den Austauschordner mit Verfallsdatum.
Eingehende Mails laufen über einen Filter gegen Schadsoftware und unerwünschte Werbung. Zurückgehaltene Nachrichten stehen in einer täglichen Übersicht. Ausführbare Dateien und Office-Dateien mit Makros werden immer blockiert, Pläne von Kunden in gepackten Archiven gibt die IT nach Sichtung frei.

!! 5.2 Internet
Die Firewall sperrt bekannte Schadseiten sowie Glücksspiel und Ähnliches. Private Nutzung in den Pausen ist geduldet. Fernwartung durch Maschinenhersteller wird nur für den jeweiligen Termin freigeschaltet und läuft ausschließlich in den Bereich Maschinen.

!! 5.3 Zugriff von außen
Von zu Hause und von der Baustelle wird über den verschlüsselten Fernzugang gearbeitet, mit Firmennotebook und einer zweiten Bestätigung am Diensthandy. Private Rechner sind nicht zugelassen. Die Anleitung dazu ist ein eigenes Dokument.

!! 5.4 Telefon
Die Telefonanlage ist eine Software-Anlage auf einem eigenen kleinen Rechner im Serverschrank mit 30 Nebenstellen. Außerhalb der Bürozeiten läuft die Ansage, nach 17:00 Uhr werden Anrufe auf der Hauptnummer nach der Ansage auf das Handy des Werkstattleiters umgeleitet, am Wochenende auf jenes des Geschäftsführers.

!! 5.5 Drucker und Plotter
Zwei Multifunktionsgeräte im Büro (Erdgeschoß und Obergeschoß), eines im Meisterbüro, eines in der Bahnhofstraße, ein Großformatdrucker A0 in der Technik. Gescannt wird auf das Laufwerk S in den Ordner des jeweiligen Geräts. Dieser Ordner wird nicht automatisch geleert. Das Sekretariat räumt ihn monatlich auf und legt die Scans in die richtigen Akten. Verbrauchsmaterial bestellt das Sekretariat über das Portal des Leasinggebers.
===
## 6 Programme und Maschinen
!! 6.1 Wichtige Programme
| Programm | Zweck | Arbeitsplätze | Wartung |
| FerroPlan | Angebote, Aufträge, Stücklisten, Zeiterfassung, Nachkalkulation | 14 gleichzeitige Benutzer | Wartungsvertrag, Updates zweimal jährlich |
| Stahlbau-CAD (3D) | Konstruktion, Werkstattzeichnungen, NC-Daten | 4 Netzwerklizenzen | Wartungsvertrag |
| 2D-CAD | Geländer, Details, Pläne von Architekten | 6 | Mietlizenzen |
| Schachtelprogramm der Plasmaanlage | Schneidpläne | 1 (Arbeitsvorbereitung) | über den Maschinenhersteller |
| Statik-Vorbemessung | überschlägige Nachweise | 2 | Mietlizenz |
| Buchhaltung und Lohn | läuft beim Steuerberater, Zugriff über dessen Portal | 3 | keine eigene |
| Büropaket | Text, Tabellen, Mail | alle | Mietlizenzen |

!! 6.2 Aktualisierungen
Sicherheitsaktualisierungen für Arbeitsplätze werden am zweiten Mittwoch im Monat ab 18:00 Uhr verteilt. Die Rechner bleiben an diesem Abend eingeschaltet und starten in der Nacht neu. Der Server wird am darauffolgenden Samstag vom Dienstleister aktualisiert, davor wird eine zusätzliche Sicherung gezogen. FerroPlan wird nie im Dezember und nie während der Lohnabrechnung aktualisiert.

!! 6.3 Maschinen
Die Plasmaschneidanlage, die Bohr-Säge-Anlage und die Bandsäge mit Längenanschlag haben eigene Steuerungsrechner im Bereich Maschinen. Diese Rechner haben keinen Internetzugang und keinen Virenschutz des Büros, sie bekommen Programme nur über den Übergabedienst: Die Arbeitsvorbereitung legt NC-Programme in den Ordner Übergabe, der Dienst prüft die Dateiendung und kopiert sie auf die Maschine. Speichersticks an den Maschinen sind verboten, die Anschlüsse sind verplombt.
Von jeder Steuerung gibt es ein Abbild der Festplatte auf dem Netzwerkspeicher. Es wird nach jeder Änderung durch den Hersteller neu gezogen.

!! 6.4 Zeiterfassung
Vier Terminals (Halle 1, Halle 2, Büro, Bahnhofstraße) buchen Kommen, Gehen und Auftragszeiten in FerroPlan. Bei einem Ausfall des Servers speichern die Terminals bis zu 10.000 Buchungen und übertragen sie später nach.
===
## 7 Notfälle
!! 7.1 Notfallkuvert
Im Tresor des Sekretariats liegt ein versiegeltes Kuvert mit den Verwaltungskennwörtern für Server, Firewall, Netzwerkspeicher, Telefonanlage und Mail-Dienst sowie den Wiederherstellungsschlüsseln. Es darf von der Geschäftsführung geöffnet werden, wenn der IT-Verantwortliche nicht erreichbar ist. Nach jeder Öffnung werden alle enthaltenen Kennwörter geändert und ein neues Kuvert angelegt. Die IT erneuert das Kuvert jedenfalls halbjährlich.

!! 7.2 Reihenfolge beim Wiederanlauf
Nach einem Ausfall wird in dieser Reihenfolge gestartet und geprüft: 1. Firewall und Switch, 2. Server und AMB-DC01, 3. AMB-FS01, 4. AMB-APP01, 5. AMB-LIC01, 6. Telefonanlage, 7. Tunnel zur Bahnhofstraße, 8. Drucker und Terminals. Erst wenn die Anmeldung und die Dateiablage laufen, werden die Mitarbeiter verständigt.

!! 7.3 Verdacht auf Schadsoftware
Wer eine verdächtige Meldung sieht, auf einen zweifelhaften Anhang geklickt hat oder Dateien mit fremden Endungen vorfindet: Netzwerkkabel ziehen oder WLAN ausschalten, Gerät eingeschaltet lassen, sofort die IT anrufen. Nicht selbst aufräumen, nichts löschen. Die IT trennt bei begründetem Verdacht den Server vom Netz und verständigt den Dienstleister und die kaufmännische Leitung. Über eine Meldung an die Datenschutzbehörde entscheidet die Geschäftsführung binnen 72 Stunden.

!! 7.4 Ausfall der Internetleitung
Fällt die Leitung in der Industriestraße länger als 30 Minuten aus, schaltet die IT die Firewall auf den Mobilfunk-Ersatzweg um (Stick in der Firewall, Datenvolumen 100 GB im Monat). Telefonie läuft darüber nicht stabil, die Hauptnummer wird in diesem Fall beim Anbieter auf das Handy des Empfangs umgeleitet.

!! 7.5 Ausmusterung von Geräten
Ausgeschiedene Rechner, Notebooks, Tablets und Handys gehen ausnahmslos über die IT. Datenträger werden ausgebaut und gesammelt. Einmal im Jahr holt ein zertifizierter Betrieb die Datenträger ab und zerkleinert sie vor Ort im Fahrzeug, das Vernichtungsprotokoll mit den Seriennummern wird im Ordner IT abgelegt. Die Geräte ohne Datenträger können Mitarbeiter um 30 EUR für die Kaffeekassa erwerben, der Rest geht zum Altstoffsammelzentrum. Kopierer und Multifunktionsgeräte haben ebenfalls Festplatten: Bei der Rückgabe an den Leasinggeber wird die Löschung schriftlich bestätigt.

!! 7.6 Wichtige Nummern
| Stelle | Nummer |
| Dominik Pölzl | 0664 555 40 23 |
| Netzwerk Sattler IT-Service e.U. | 03453 555 620, Notfall 0664 555 62 62 |
| Hotline FerroPlan | 0732 555 19 19 |
| Energie Murfeld, Störung Glasfaser | 03453 555 800 |
""", fusszeile="Achleitner Metallbau GmbH · IT-Betriebshandbuch 3.2 · vertraulich, nicht weitergeben", titel="IT-Betriebshandbuch")

dok(IT + "Inventar_Hardware.xlsx", "xlsx", blaetter=[("Geräte", [
    ["Geräteverzeichnis IT, Stand 30.09.2024"],
    [],
    ["Inv.-Nr.", "Art", "Bezeichnung", "Benutzer / Ort", "Anschaffung", "Garantie bis", "Tausch geplant", "Anmerkung"],
    ["IT-001", "Server", "AMB-SRV01, 2 Prozessoren, 256 GB RAM", "Serverraum", "06/2021", "06/2026", 2027, "zweites Netzteil 08/2024 nachgerüstet"],
    ["IT-002", "Netzwerkspeicher", "AMB-NAS01, 4 x 16 TB", "Serverraum", "06/2021", "06/2024", 2027, "Platte 3 getauscht 02/2024"],
    ["IT-003", "USV", "1.500 VA, Rack", "Serverraum", "03/2019", "", 2027, "Batterie neu 03/2023"],
    ["IT-004", "Firewall", "Industriestraße", "Serverraum", "11/2022", "11/2025", 2027, ""],
    ["IT-005", "Firewall", "Bahnhofstraße", "Büro Vorarbeiter", "11/2022", "11/2025", 2027, ""],
    ["IT-011", "Arbeitsstation", "Tower, 2 x 27 Zoll", "Lesjak", "02/2022", "02/2025", 2027, "CAD"],
    ["IT-012", "Arbeitsstation", "Tower, 2 x 27 Zoll", "Prettenthaler", "02/2022", "02/2025", 2027, "CAD"],
    ["IT-013", "Arbeitsstation", "Tower, 2 x 27 Zoll", "Pölzl", "09/2023", "09/2026", 2028, "CAD, Schachtelprogramm"],
    ["IT-014", "Arbeitsstation", "Tower, 2 x 24 Zoll", "Wurzinger", "05/2020", "abgelaufen", 2025, "wird im Jänner getauscht"],
    ["IT-021", "PC", "Mini-PC, 2 x 24 Zoll", "Kaltenegger", "10/2021", "abgelaufen", 2027, ""],
    ["IT-022", "PC", "Mini-PC, 2 x 24 Zoll", "Stradner", "10/2021", "abgelaufen", 2027, "Blickschutzfolie"],
    ["IT-023", "PC", "Mini-PC, 24 Zoll", "Temmel, Empfang", "03/2019", "abgelaufen", 2025, "langsam, Tausch beantragt"],
    ["IT-024", "PC", "Mini-PC, 24 Zoll", "Feldhofer", "10/2021", "abgelaufen", 2027, ""],
    ["IT-025", "PC", "Mini-PC, 24 Zoll", "Meisterbüro Halle 1", "04/2020", "abgelaufen", 2026, "staubgeschütztes Gehäuse"],
    ["IT-026", "PC", "Mini-PC, 22 Zoll", "Wippel, Bahnhofstraße", "04/2020", "abgelaufen", 2026, ""],
    ["IT-031", "Notebook", "14 Zoll", "Achleitner G.", "01/2024", "01/2027", 2028, ""],
    ["IT-032", "Notebook", "14 Zoll", "Achleitner-Roth", "01/2024", "01/2027", 2028, ""],
    ["IT-033", "Notebook", "15 Zoll, robust", "Gschier", "06/2022", "06/2025", 2026, "Displaydeckel verkratzt"],
    ["IT-034", "Notebook", "14 Zoll", "Zmugg", "03/2023", "03/2026", 2027, ""],
    ["IT-041", "Tablet", "10 Zoll mit Schutzhülle", "Montagepartie 1", "05/2023", "05/2025", 2026, ""],
    ["IT-042", "Tablet", "10 Zoll mit Schutzhülle", "Montagepartie 2", "05/2023", "05/2025", 2026, "Display gesprungen 07/2024, repariert"],
    ["IT-043", "Tablet", "10 Zoll mit Schutzhülle", "Montagepartie 3", "05/2023", "05/2025", 2026, ""],
    ["IT-045", "Tablet", "12 Zoll, Wandhalterung", "Halle 1, Zeichnungen", "09/2024", "09/2026", 2028, "lokale Kopie der Zeichnungen"],
    ["IT-046", "Tablet", "12 Zoll, Wandhalterung", "Halle 2, Zeichnungen", "09/2024", "09/2026", 2028, "lokale Kopie der Zeichnungen"],
    ["IT-051", "Multifunktionsgerät", "A3 Farbe", "Büro Erdgeschoß", "07/2022", "Leasing bis 06/2027", 2027, ""],
    ["IT-052", "Multifunktionsgerät", "A3 Farbe", "Büro Obergeschoß", "07/2022", "Leasing bis 06/2027", 2027, ""],
    ["IT-053", "Multifunktionsgerät", "A4 schwarzweiß", "Meisterbüro", "07/2022", "Leasing bis 06/2027", 2027, ""],
    ["IT-055", "Großformatdrucker", "A0, 5 Farben", "Technik", "02/2018", "abgelaufen", 2025, "Druckkopf 2023 getauscht"],
    ["IT-061", "Zeiterfassungsterminal", "mit Chipleser", "Halle 1", "01/2020", "", 2028, ""],
    ["IT-062", "Zeiterfassungsterminal", "mit Chipleser", "Halle 2", "01/2020", "", 2028, ""],
])], autor="Dominik Pölzl")

dok(IT + "netz_notizen.txt", "txt", """NETZ - eigene Notizen (dp), zuletzt 03.10.2024
=============================================

Patchfeld Serverschrank (von oben):
 Feld A 1-24  -> Buero EG (Dosen E01-E24), A7 = Empfang, A8 = Kopierer EG
 Feld B 1-24  -> Buero OG (Dosen O01-O24), B19/B20 = Technik Plotter
 Feld C 1-12  -> Halle 1 (C1 Meisterbuero, C2 Terminal, C3 WLAN, C4 Tablet-Halterung, C5-C8 frei)
 Feld C 13-24 -> Halle 2 (C13 Plasma, C14 Bohr-Saege-Anlage, C15 Bandsaege, C16 Terminal, C17 WLAN, C18 Tablet)
 LWL 1/2      -> Halle 2 Unterverteiler (seit 2021, Kupfer war zu lang - 104 m!)

Switch-Ports mit Sonderbehandlung:
 Port 41-44 = Maschinennetz (VLAN 30), NICHT umstecken
 Port 45    = Telefonanlage
 Port 47    = NAS
 Port 48    = Uplink Firewall

Offene Punkte:
 - Dose O14 (Kaltenegger) hat Wackelkontakt, Elektriker fragen
 - WLAN Halle 2 hinten beim Plasma schwach -> evtl. sechste Sendestation, Angebot Sattler ca. 480,-
 - Tunnel Bahnhofstr. bricht bei Gewitter ab (2x im Juli), Sattler meint Ueberspannungsschutz am Modem dort fehlt
 - alter Switch im Lager Bahnhofstr. ist nur 100 Mbit, tauschen wenn Budget
 - Gaeste-WLAN Code fuer Oktober an Empfang gegeben am 01.10.
 - Drucker Meisterbuero: feste Adresse .53 vergeben, vorher immer Chaos nach Stromausfall
 - USV Selbsttest am 01.10. ok, Restlaufzeit 24 min bei 61 % Last

Beschriftung fehlt noch: Feld C komplett, Dosen Halle 2
""")

dok(IT + "Anleitung_Fernzugang.docx", "docx", KOPF + """

# Anleitung: Arbeiten von zu Hause und von der Baustelle

>> Stand 12.02.2024, D. Pölzl

Diese Anleitung gilt für alle, die ein Firmennotebook haben. Private Rechner dürfen nicht mit dem Firmennetz verbunden werden.

## Was Sie brauchen
Ihr Firmennotebook, Ihr Diensthandy mit der Bestätigungs-App und eine Internetverbindung (WLAN zu Hause, Hotspot des Diensthandys oder das Netz des Bauherrn).

## Verbindung aufbauen
1. Notebook einschalten und wie gewohnt anmelden.
2. Rechts unten in der Taskleiste auf das Symbol mit dem Schloss klicken und „Verbinden“ wählen.
3. Am Diensthandy erscheint eine Anfrage mit einer zweistelligen Zahl. Tippen Sie die Zahl an, die auch am Notebook angezeigt wird. Bestätigen Sie nie eine Anfrage, die Sie nicht selbst ausgelöst haben, und melden Sie eine solche sofort der IT.
4. Nach etwa zehn Sekunden wird das Schloss grün. Die Laufwerke P, Q und S sind jetzt erreichbar, FerroPlan startet wie im Büro.

## Was unterwegs anders ist
Große Modelle aus dem Stahlbau-CAD laden über die Leitung sehr langsam. Kopieren Sie das Modell vorher im Büro in den Ordner „Unterwegs“ und spielen Sie es danach zurück. Bitte dem Projektleiter Bescheid geben, damit nicht zwei Personen am selben Modell arbeiten.
Drucken geht nur auf den Bürodruckern. Was Sie von zu Hause drucken, liegt am nächsten Tag im Büro im Ausgabefach.
Die Verbindung trennt sich nach zehn Stunden oder nach 30 Minuten ohne Tätigkeit von selbst.

## Häufige Probleme
| Problem | Lösung |
| Schloss bleibt grau, Meldung „Server nicht erreichbar“ | Internetverbindung prüfen, im Hotel-WLAN zuerst die Anmeldeseite im Browser öffnen |
| Keine Anfrage am Handy | Handy hat kein Netz oder die App wurde nach einem Handytausch nicht neu eingerichtet: IT anrufen |
| Laufwerke fehlen nach dem Verbinden | einmal trennen und neu verbinden, sonst das Skript „Laufwerke verbinden“ am Desktop ausführen |
| FerroPlan meldet „keine freie Lizenz“ | alle 14 Lizenzen sind belegt, später versuchen oder im Büro anrufen, wer abmelden kann |
| Notebook verloren oder gestohlen | sofort die IT anrufen (auch am Wochenende, 0664 555 40 23), das Gerät wird gesperrt |

## Regeln
Das Notebook wird nicht an Familienmitglieder verliehen. Im Zug und im Gasthaus auf fremde Blicke achten. Im Auto bleibt das Notebook nie sichtbar liegen, über Nacht gar nicht.
""", autor="Dominik Pölzl")

dok(IT + "Kennwortregeln_2024.docx", "docx", KOPF + """

# Regeln für Kennwörter und Anmeldung

>> gültig ab 01.03.2024 · Rundschreiben der IT an alle mit Benutzerkonto

Liebe Kolleginnen und Kollegen,

nach der Beratung durch unseren IT-Dienstleister stellen wir die Kennwortregeln um. Die wichtigste Neuerung zuerst: Der erzwungene Wechsel alle 90 Tage entfällt. Dafür müssen die Kennwörter länger sein.

## Was ab 1. März gilt
Das Kennwort für die Anmeldung am Rechner hat mindestens 14 Zeichen. Am einfachsten ist ein Satz aus vier oder fünf Wörtern, den nur Sie kennen. Sonderzeichen und Ziffern sind erlaubt, aber nicht mehr vorgeschrieben.
Gewechselt wird nur noch, wenn ein Verdacht besteht, dass das Kennwort bekannt geworden ist, oder wenn die IT dazu auffordert.
Nach zehn falschen Eingaben wird das Konto für 15 Minuten gesperrt.
Das Kennwort der Firma wird nirgends sonst verwendet, auch nicht bei Lieferantenportalen.
Kennwörter werden nicht auf Zetteln am Bildschirm oder unter der Tastatur notiert und nicht per Mail verschickt. Wer sich viele Zugänge merken muss, bekommt von der IT den Kennworttresor eingerichtet.
Kennwörter werden nicht weitergegeben, auch nicht an Vorgesetzte, die Urlaubsvertretung oder die IT. Für Vertretungen gibt es Stellvertreterrechte im Postfach.

## Zweite Bestätigung
Für den Fernzugang, das Mail-Postfach im Browser und das Portal des Steuerberaters ist zusätzlich die Bestätigung am Diensthandy nötig. Wer kein Diensthandy hat, bekommt einen kleinen Codegenerator für den Schlüsselbund.

## Bildschirmsperre
Wer den Platz verlässt, sperrt den Bildschirm (Windows-Taste und L). Nach acht Minuten ohne Eingabe sperrt der Rechner von selbst. Am Empfang und in der Personalstelle sind es drei Minuten.

## Was die IT nie tut
Die IT fragt nie am Telefon oder per Mail nach Ihrem Kennwort. Auch der Dienstleister, die Bank und der Steuerberater tun das nicht. Wer danach fragt, ist ein Betrüger. Bitte auflegen und der IT Bescheid geben.

Bei Fragen: Durchwahl 23.

Dominik Pölzl
""", autor="Dominik Pölzl")

dok(IT + "Protokoll_Ruecksicherungstest_2024-10.pdf", "pdf", KOPF + """

# Protokoll Probe-Rücksicherung

>> Durchgeführt am Samstag, 19.10.2024, 08:00 bis 12:40 Uhr
>> Teilnehmer: D. Pölzl, Hr. Brus (Netzwerk Sattler IT-Service e.U.)

## Anlass
Halbjährlicher Test laut IT-Betriebshandbuch Kapitel 4.3 und Maßnahme M-24-09 aus dem Überwachungsaudit (Hinweis H-5). Der letzte dokumentierte Test war im März 2022.

## Umfang
| Nr. | Test | Quelle | Ergebnis | Dauer |
| 1 | Vollständige Wiederherstellung AMB-APP01 (FerroPlan mit Datenbank) auf den Testrechner | Tagessicherung vom 18.10., Netzwerkspeicher | erfolgreich, Anmeldung und Auftragsliste geprüft | 1 h 52 min |
| 2 | Vollständige Wiederherstellung AMB-FS01 (Dateiablage, 1,9 TB) | Wochenplatte C vom 11.10. | erfolgreich, aber sehr langsam über USB | 3 h 35 min |
| 3 | Zehn zufällig gewählte Dateien aus Laufwerk P | Tagessicherung vom 02.10. | 10 von 10 lesbar, Prüfsummen gleich | 12 min |
| 4 | Einzelne Datei aus der Monatssicherung im Rechenzentrum | Monatssicherung vom 05.10. | erfolgreich | 9 min |
| 5 | Abbild der Steuerung Plasmaanlage starten (virtuell) | Abbild vom 27.09. | startet, Lizenzstecker fehlt erwartungsgemäß | 20 min |

## Feststellungen
Die Wochenplatte B ließ sich zunächst nicht einbinden: Das Kennwort der Verschlüsselung im Notfallkuvert war veraltet (Stand vor dem Plattentausch im Jänner). Mit dem aktuellen Kennwort aus dem Kennworttresor der IT funktionierte es. Das Kuvert wurde noch am selben Tag erneuert.
Die Wiederherstellung der Dateiablage von der externen Platte dauert länger als ein halber Arbeitstag. Im Ernstfall wäre das Büro mindestens einen Tag ohne Projektlaufwerk.
Die Sicherung der Telefonanlage war seit Juni nicht mehr gelaufen (abgelaufenes Zertifikat am Speicher). Der Fehler wurde in den täglichen Berichten nicht angezeigt.

## Maßnahmen
| Nr. | Maßnahme | Wer | Bis |
| 1 | Notfallkuvert nach jeder Kennwortänderung sofort erneuern, Punkt in die Checkliste aufnehmen | Pölzl | erledigt 19.10. |
| 2 | Wochenplatten durch schnellere Laufwerke (SSD, 4 TB) ersetzen, Angebot einholen | Sattler | 15.11.2024 |
| 3 | Sicherung der Telefonanlage in den Tagesbericht aufnehmen | Sattler | 31.10.2024 |
| 4 | Nächster Test | Pölzl, Sattler | April 2025 |

Gesamtergebnis: bestanden mit Auflagen.

D. Pölzl
""", fusszeile=AM["fuss"])

dok(IT + "Stoerungsbericht_Server_2024-08.pdf", "pdf", KOPF + """

# Störungsbericht: Ausfall des Servers am 12. und 13. August 2024

>> erstellt am 14.08.2024 von D. Pölzl für die Geschäftsführung

## Was passiert ist
Am Montag, 12.08.2024, um 05:52 Uhr ist der Server AMB-SRV01 ausgefallen. Der Betrieb war wegen des Betriebsurlaubs geschlossen, im Haus war nur die Notbesetzung für die Montage am Landesklinikum. Herr Gschier wollte um 06:30 Uhr Zeichnungen der Fluchtstiege ausdrucken und konnte sich nicht anmelden. Er hat mich um 06:41 Uhr am Handy erreicht (Urlaub in Kroatien).

## Verlauf
| Zeit | Ereignis |
| Mo 05:52 | Server schaltet ab, die USV meldet keinen Stromausfall |
| Mo 06:41 | Anruf Gschier, Ferndiagnose nicht möglich, weil auch der Fernzugang über den Server läuft |
| Mo 07:35 | Störung an den Dienstleister gemeldet |
| Mo 10:50 | Techniker Brus vor Ort: Netzteil defekt, Brandgeruch, Hauptplatine unbeschädigt |
| Mo 11:30 | Ersatznetzteil beim Hersteller bestellt, Lieferung per Express am Dienstag zugesagt |
| Di 13:10 | Netzteil eingelangt und eingebaut |
| Di 14:05 | Server und alle vier virtuellen Maschinen laufen, Dateisystem geprüft, keine Datenverluste |
| Di 14:30 | Terminals der Zeiterfassung haben 212 gepufferte Buchungen nachgetragen |

Ausfalldauer: 32 Stunden 13 Minuten.

## Auswirkungen
Kein Zugriff auf Zeichnungen, Stücklisten und FerroPlan. Die Notbesetzung hat am Montag mit den Papierplänen im Baucontainer gearbeitet. Zwei Detailzeichnungen (Anschluss Podest 4) fehlten, die Montage dieses Podests wurde auf Mittwoch verschoben. Das Büro war nur am Dienstagvormittag besetzt, Frau Temmel konnte keine Bestellungen erfassen. Mail und Telefon waren nicht betroffen.
Daten sind keine verloren gegangen. Die Sicherung vom Samstag war vollständig.

## Ursache
Der Server hatte seit der Anschaffung nur ein Netzteil. Der zweite Schacht war leer, ein Ersatzteil lag nicht auf Lager. Das Netzteil ist nach drei Jahren und zwei Monaten ohne Vorwarnung ausgefallen, vermutlich begünstigt durch die Temperatur im Serverraum (am Wochenende bis 34 Grad, die Klimaanlage war wegen des Betriebsurlaubs auf Sparbetrieb gestellt).

## Kosten
Ersatznetzteil mit Expresszuschlag 412,00 EUR, zweites Netzteil 338,00 EUR, Technikereinsatz 6,5 Stunden zu 118,00 EUR sind 767,00 EUR, zusammen 1.517,00 EUR netto. Dazu ein verlorener Montagetag für ein Podest.

## Was wir ändern
Das zweite Netzteil ist seit 21.08. eingebaut, die beiden hängen an getrennten Stromkreisen.
Die Klimaanlage im Serverraum bleibt auch im Betriebsurlaub auf 24 Grad.
Die Überwachung des Servers schickt Warnungen künftig auch per SMS an mich und an den Dienstleister, und zwar über das Mobilfunknetz.
Für die Werkstatt kommen zwei Tablets mit einer lokalen Kopie der freigegebenen Zeichnungen (bis 30.09.).
Der Fernzugang bekommt einen zweiten Weg direkt über die Firewall, damit bei einem Serverausfall wenigstens die Diagnose von außen möglich ist.
""", fusszeile=AM["fuss"])

dok(IT + "Dokument4.docx", "docx", """
# NC-Programme an die Maschinen schicken

Kurzanleitung für die Arbeitsvorbereitung und die Bediener, D. Pölzl, 14.10.2024

## Plasmaanlage
1. Im Schachtelprogramm den Schneidplan fertigstellen und mit „Ausgabe NC“ speichern. Der Dateiname beginnt mit der Auftragsnummer, dann die Blechdicke, dann eine laufende Nummer, zum Beispiel P-2024-015_10mm_03.
2. Die Datei landet von selbst im Ordner Übergabe/Plasma. Nach spätestens einer Minute steht sie an der Maschine in der Liste „Neue Programme“.
3. Der Bediener wählt das Programm, kontrolliert Blechdicke und Werkstoff in der Kopfzeile und fährt die Kontur im Probelauf ohne Lichtbogen ab.
4. Nach dem Schneiden verschiebt die Steuerung das Programm in „Erledigt“. Dort wird es nach 60 Tagen gelöscht.

## Bohr-Säge-Anlage
1. Im Stahlbau-CAD die Bauteile markieren und „NC-Daten erzeugen“ wählen. Es entsteht eine Datei je Bauteil mit der Positionsnummer als Namen.
2. Die Dateien in den Ordner Übergabe/Bohranlage/Auftragsnummer kopieren.
3. An der Maschine den Auftrag über „Import“ einlesen. Die Steuerung meldet Bauteile, deren Profil nicht im Magazin angelegt ist.
4. Vor dem ersten Teil: Probebohrung in ein Reststück und Lochabstand nachmessen.

## Wenn nichts ankommt
Zuerst prüfen, ob die Datei im richtigen Unterordner liegt und die richtige Endung hat. Der Übergabedienst kopiert nur bekannte Endungen, alles andere bleibt liegen und wird nach einer Stunde in den Ordner „Abgelehnt“ verschoben.
Leuchtet am Übergaberechner im Meisterbüro die rote Lampe im Programmfenster, ist der Dienst stehen geblieben: Fenster schließen, das Symbol „Übergabe starten“ doppelt anklicken.
Speichersticks an den Maschinen sind verboten. Die Anschlüsse sind verplombt, bitte nicht aufbrechen. Wenn es wirklich nicht anders geht, kommt die IT mit dem geprüften Stick.

## Programme vom Hersteller
Aktualisierungen der Steuerung spielt nur der Techniker des Herstellers ein, per Fernwartung oder vor Ort. Die IT schaltet den Zugang für den vereinbarten Termin frei und zieht danach ein neues Abbild der Steuerung.
""", autor="Dominik Pölzl", nn=True)

dok(IT + "Softwarelizenzen.xlsx", "xlsx", blaetter=[("Lizenzen", [
    ["Übersicht Software, Lizenzen und Wartungsverträge, Stand 01.10.2024"],
    [],
    ["Programm", "Hersteller / Anbieter", "Lizenzart", "Anzahl", "Kosten pro Jahr EUR netto", "Verlängerung", "Kündigungsfrist", "Zuständig"],
    ["FerroPlan Branchenlösung", "FerroPlan Software GmbH", "Kauf mit Wartungsvertrag, 14 gleichzeitige Benutzer", 14, 9240.00, "01.01.", "3 Monate", "Pölzl"],
    ["Stahlbau-CAD 3D", "Steelmodel Systems", "Netzwerklizenz mit Wartung", 4, 11600.00, "01.04.", "3 Monate", "Pölzl"],
    ["2D-CAD", "Planwerk Software", "Miete je Benutzer", 6, 2520.00, "15.09.", "1 Monat", "Pölzl"],
    ["Schachtelprogramm Plasma", "Brightforge Tooling Ltd.", "Kauf, 1 Platz, Updates im ersten Jahr frei", 1, 0.00, "Wartung ab 10/2025: 890,00", "", "Pölzl"],
    ["Statik-Vorbemessung", "Framecalc", "Miete je Benutzer", 2, 1180.00, "01.03.", "1 Monat", "Lesjak"],
    ["Büropaket mit Postfach", "gehosteter Dienst", "Miete je Benutzer", 26, 3744.00, "monatlich", "monatlich", "Pölzl"],
    ["Virenschutz Arbeitsplätze und Server", "über Netzwerk Sattler", "Miete je Gerät", 30, 1080.00, "01.07.", "3 Monate", "Sattler"],
    ["Sicherungsprogramm", "über Netzwerk Sattler", "Miete je Server", 1, 960.00, "01.07.", "3 Monate", "Sattler"],
    ["Speicherplatz Rechenzentrum (Monatssicherung)", "Netzwerk Sattler", "4 TB", 1, 1440.00, "01.07.", "3 Monate", "Sattler"],
    ["Kennworttresor", "gehosteter Dienst", "Miete je Benutzer", 12, 432.00, "01.03.", "1 Monat", "Pölzl"],
    ["PDF-Bearbeitung", "Kauf", "Dauerlizenz", 8, 0.00, "", "", "Pölzl"],
    ["Normen-Abonnement Stahlbau und Schweißen", "Normungsinstitut", "Abonnement, 1 Zugang", 1, 1350.00, "01.01.", "3 Monate", "Zmugg"],
    [],
    ["Summe pro Jahr", "", "", "", 33546.00],
])], autor="Dominik Pölzl")

# ===========================================================================
# Fuhrpark
# ===========================================================================
dok(F + "Fahrzeugliste.xlsx", "xlsx", blaetter=[
    ("Fahrzeuge", [
        ["Fahrzeugliste Achleitner Metallbau GmbH, Stand 04.11.2024, geführt vom Sekretariat"],
        [],
        ["Kennzeichen", "Art", "Marke, Type", "Erstzulassung", "Nutzer", "km-Stand 31.10.2024", "nächste § 57a", "Vignette", "Tankkarte Nr.", "Anmerkung"],
        ["MU 412 AM", "Lkw 18 t mit Ladekran", "Granit 1833 K", "05/2018", "Montage (Fahrer Edlinger jun.)", 214380, "05/2025", "GO-Box", "7001", "Ladekran 14 mt, Kranprüfung jährlich im Mai"],
        ["MU 815 CK", "Pritsche 3,5 t Doppelkabine", "Tauro P35", "03/2020", "Montagepartie 3", 131950, "03/2025", "ja", "7002", "Anhängerkupplung 3,5 t"],
        ["MU 236 DX", "Kastenwagen lang", "Tauro K35", "09/2021", "Montagepartie 1 (Gschier)", 98420, "09/2025", "ja", "7003", "Werkstatteinrichtung, Dachträger"],
        ["MU 237 DX", "Kastenwagen lang", "Tauro K35", "09/2021", "Montagepartie 2", 104870, "09/2025", "ja", "7004", "Werkstatteinrichtung, Dachträger"],
        ["MU 590 EL", "Kastenwagen mittel", "Tauro K30", "02/2023", "Service und Kleinaufträge", 41260, "02/2026", "ja", "7005", "erste Begutachtung nach 3 Jahren"],
        ["MU 77 GA", "Pkw elektrisch", "Nordwind e6", "06/2023", "G. Achleitner", 38110, "06/2026", "ja", "Ladekarte L-01", "Wandladestation Hof, 11 kW"],
        ["MU 301 FB", "Pkw Kombi Diesel", "Nordwind Tourer 2.0", "04/2022", "K. Lesjak", 71630, "04/2025", "ja", "7006", ""],
        ["MU 302 FB", "Pkw Kombi Diesel", "Nordwind Tourer 2.0", "04/2022", "M. Prettenthaler", 79905, "04/2025", "ja", "7007", "Steinschlag Windschutzscheibe 09/2024 repariert"],
        ["MU 303 FB", "Pkw Kombi Diesel", "Nordwind Tourer 2.0", "04/2022", "T. Wurzinger", 58240, "04/2025", "ja", "7008", ""],
        ["MU 648 BT", "Anhänger Tieflader 3,5 t", "Hubert TL 35", "07/2019", "Montage", "", "07/2025", "", "", "für Minibagger und Hebebühne"],
        ["MU 649 BT", "Anhänger Langmaterial 2,7 t", "Hubert LM 27", "07/2019", "Montage", "", "07/2025", "", "", "Ladelänge 8,2 m"],
        ["ohne", "Dieselstapler 3,5 t", "Hublift D35", "2016", "Halle 1 und Hof", "8.940 Betriebsstunden", "Prüfung 04/2025", "", "Hoftank", "neue Gabelzinken 04/2024"],
        ["ohne", "Elektrostapler 1,6 t", "Hublift E16", "2021", "Bahnhofstraße", "2.310 Betriebsstunden", "Prüfung 04/2025", "", "", ""],
    ]),
    ("Reifen", [
        ["Reifeneinlagerung bei Reifen Kollmann, Murfeld"],
        [],
        ["Kennzeichen", "Sommerreifen", "Winterreifen", "eingelagert", "Profil Winter mm", "Wechsel Herbst 2024"],
        ["MU 815 CK", "225/65 R16 C", "225/65 R16 C", "Sommer", 5.5, "22.10.2024"],
        ["MU 236 DX", "235/65 R16 C", "235/65 R16 C", "Sommer", 4.0, "22.10.2024, neue Winterreifen bestellt"],
        ["MU 237 DX", "235/65 R16 C", "235/65 R16 C", "Sommer", 6.0, "23.10.2024"],
        ["MU 590 EL", "215/65 R16 C", "215/65 R16 C", "Sommer", 7.5, "23.10.2024"],
        ["MU 77 GA", "235/50 R19", "235/55 R18", "Sommer", 6.5, "29.10.2024"],
        ["MU 301 FB", "225/50 R17", "215/55 R17", "Sommer", 5.0, "29.10.2024"],
        ["MU 302 FB", "225/50 R17", "215/55 R17", "Sommer", 4.5, "30.10.2024"],
        ["MU 303 FB", "225/50 R17", "215/55 R17", "Sommer", 6.0, "30.10.2024"],
    ]),
], autor="Roswitha Temmel")

SCHOEGGL = [">> Kfz-Technik Schöggl GmbH", ">> Ermächtigte Begutachtungsstelle gemäß § 57a KFG",
            ">> Gewerbering 17, 8470 Murfeld · Tel. 03453 555 318"]


def _gutachten(nr: str, kennz: str, art: str, marke: str, fin: str, ez: str, km: str, datum: str,
               maengel: list[tuple[str, str, str]], ergebnis: str, plakette: str, schluss: str) -> str:
    z = list(SCHOEGGL) + ["", "# Gutachten gemäß § 57a Abs. 4 KFG 1967", "", "!! Wiederkehrende Begutachtung",
                          "", f">> Gutachten Nr. {nr}", f">> Datum der Begutachtung: {datum}", "",
                          "Zulassungsbesitzer: Achleitner Metallbau GmbH, Industriestraße 8, 8472 Sankt Veit am Forst",
                          f"Kennzeichen: {kennz}", f"Fahrzeugart: {art}", f"Marke und Type: {marke}",
                          f"Fahrgestellnummer: {fin}", f"Erstzulassung: {ez}", f"Kilometerstand: {km}", "",
                          "| Prüfbereich | Feststellung | Bewertung |"]
    z += [f"| {a} | {b} | {c} |" for a, b, c in maengel]
    z += ["", f"!! Gesamtergebnis: {ergebnis}", plakette, "", schluss, "",
          "Geeignete Person: Karl Schöggl jun., Kfz-Technikermeister", "Murfeld, " + datum]
    return "\n".join(z)


BG = F + "Begutachtung/"
dok(BG + "Gutachten_57a_Lkw_Ladekran_2024.pdf", "pdf", _gutachten(
    "S-2024-01877", "MU 412 AM", "Lastkraftwagen N3 mit Ladekran", "Granit 1833 K", "ZGR18K33J0E555412", "14.05.2018",
    "201.744 km", "08.05.2024",
    [("Bremsanlage", "Bremswerte Betriebsbremse 54 %, Feststellbremse 22 %, Druckluftanlage dicht", "in Ordnung"),
     ("Lenkung", "kein unzulässiges Spiel", "in Ordnung"),
     ("Achsen, Räder, Reifen", "Reifen Hinterachse innen links 4 mm Profil", "in Ordnung, Hinweis"),
     ("Fahrgestell und Aufbau", "seitlicher Unterfahrschutz rechts angerostet, Halterung fest", "leichter Mangel"),
     ("Motor und Antrieb", "leichter Ölfilm am Differential der Hinterachse, nicht tropfend", "leichter Mangel"),
     ("Abgas", "Trübungswert 0,31 1/m (Grenzwert 1,5)", "in Ordnung"),
     ("Beleuchtung", "alle Leuchten in Funktion, Einstellung korrekt", "in Ordnung"),
     ("Fahrtschreiber", "Prüfung des Kontrollgeräts gültig bis 11/2025", "in Ordnung"),
     ("Geschwindigkeitsbegrenzer", "eingestellt auf 89 km/h, plombiert", "in Ordnung")],
    "Das Fahrzeug entspricht den Erfordernissen der Verkehrs- und Betriebssicherheit (leichte Mängel).",
    "Begutachtungsplakette ausgegeben, Lochung 05/2025.",
    "Die leichten Mängel sind ehestens zu beheben, eine Nachprüfung ist nicht erforderlich. Die Prüfung des Ladekrans ist nicht Gegenstand dieses Gutachtens."),
    fusszeile="Kfz-Technik Schöggl GmbH · Begutachtungsstelle Nr. ST-0612")

dok(BG + "scan_0102.pdf", "scan", _gutachten(
    "S-2024-01105", "MU 815 CK", "Lastkraftwagen N1, Pritsche mit Doppelkabine", "Tauro P35", "ZTAP35D2L0A555815", "12.03.2020",
    "118.206 km", "14.03.2024",
    [("Bremsanlage", "Bremsscheiben Vorderachse 23,1 mm (Mindestmaß 24,0 mm), Beläge vorne 3 mm", "schwerer Mangel"),
     ("Lenkung", "Spurstangenkopf links mit leichtem Spiel", "leichter Mangel"),
     ("Achsen, Räder, Reifen", "in Ordnung", "in Ordnung"),
     ("Fahrgestell und Aufbau", "Bordwandverschluss hinten rechts schwergängig", "Hinweis"),
     ("Motor und Antrieb", "dicht", "in Ordnung"),
     ("Abgas", "Trübungswert 0,22 1/m", "in Ordnung"),
     ("Beleuchtung", "Kennzeichenleuchte ohne Funktion", "leichter Mangel"),
     ("Anhängevorrichtung", "Kugelkopf 49,6 mm, Steckdose in Funktion", "in Ordnung")],
    "Das Fahrzeug entspricht NICHT den Erfordernissen der Verkehrs- und Betriebssicherheit (schwerer Mangel).",
    "Keine Begutachtungsplakette ausgegeben.",
    "Der schwere Mangel ist zu beheben. Das Fahrzeug ist binnen vier Wochen zur Nachprüfung vorzuführen. Bis dahin darf es nur für Fahrten zur Werkstätte verwendet werden. Nachprüfung am 21.03.2024 nach Tausch von Bremsscheiben und Belägen vorne: bestanden, Plakette mit Lochung 03/2025 ausgegeben."),
    stempel="NACHPRÜFUNG|21.03.2024 bestanden", stempel_pos=(0.5, 0.9), nn=True)

dok(BG + "scan_0103.pdf", "scan", _gutachten(
    "S-2024-03962", "MU 236 DX", "Lastkraftwagen N1, Kastenwagen", "Tauro K35", "ZTAK35H3M0B555236", "20.09.2021",
    "96.512 km", "17.09.2024",
    [("Bremsanlage", "Bremswerte gleichmäßig, Scheiben und Beläge ausreichend", "in Ordnung"),
     ("Lenkung", "in Ordnung", "in Ordnung"),
     ("Achsen, Räder, Reifen", "Sommerreifen 5 bis 6 mm", "in Ordnung"),
     ("Fahrgestell und Aufbau", "Dachträger fest verschraubt, Trennwand vorhanden", "in Ordnung"),
     ("Motor und Antrieb", "dicht", "in Ordnung"),
     ("Abgas", "Trübungswert 0,18 1/m", "in Ordnung"),
     ("Beleuchtung", "in Ordnung", "in Ordnung"),
     ("Ausrüstung", "Warndreieck, Verbandzeug und Warnwesten vorhanden", "in Ordnung")],
    "Das Fahrzeug entspricht den Erfordernissen der Verkehrs- und Betriebssicherheit (ohne Mängel).",
    "Begutachtungsplakette ausgegeben, Lochung 09/2025.",
    "Empfehlung ohne Einfluss auf das Ergebnis: Die Werkstatteinrichtung im Laderaum ist schwer beladen, das tatsächliche Gewicht sollte auf einer Brückenwaage kontrolliert werden."),
    guete="schlecht", nn=True)

dok(BG + "Gutachten_57a_Tieflader_2024.pdf", "pdf", _gutachten(
    "S-2024-02790", "MU 648 BT", "Anhänger O2, Tieflader mit Auffahrrampen", "Hubert TL 35", "WHUTL35B9K0555648", "03.07.2019",
    "kein Wegstreckenzähler", "02.07.2024",
    [("Bremsanlage", "Auflaufbremse spricht gleichmäßig an, Abreißseil vorhanden", "in Ordnung"),
     ("Achsen, Räder, Reifen", "Reifen aus 2019, beginnende Rissbildung an den Flanken", "leichter Mangel"),
     ("Fahrgestell und Aufbau", "Auffahrrampen und Sicherungen in Ordnung, Zurrösen vollzählig", "in Ordnung"),
     ("Zugeinrichtung", "Zugkugelkupplung mit Verschleißanzeige im grünen Bereich", "in Ordnung"),
     ("Beleuchtung", "linke Umrissleuchte hinten ohne Funktion, Stecker korrodiert", "leichter Mangel"),
     ("Stützrad", "in Ordnung", "in Ordnung")],
    "Das Fahrzeug entspricht den Erfordernissen der Verkehrs- und Betriebssicherheit (leichte Mängel).",
    "Begutachtungsplakette ausgegeben, Lochung 07/2025.",
    "Die Reifen sollten vor der nächsten Begutachtung erneuert werden."),
    fusszeile="Kfz-Technik Schöggl GmbH · Begutachtungsstelle Nr. ST-0612")

# --- Fuhrparkordnung (lang, 5 Seiten) -----------------------------------------
dok(F + "Fuhrparkordnung_2023.pdf", "pdf", KOPF + """

# Fuhrparkordnung

!! Regeln für alle, die ein Firmenfahrzeug lenken

>> Fassung vom 02.10.2023, gültig ab 01.11.2023
>> ersetzt die Dienstanweisung Kraftfahrzeuge aus 2017

## 1 Für wen das gilt
Diese Ordnung gilt für alle Fahrzeuge, die auf die Achleitner Metallbau GmbH zugelassen sind, samt Anhängern, und für alle Personen, die sie lenken. Für die drei Pkw, die bestimmten Personen zur Verfügung stehen, gelten zusätzlich die Vereinbarungen im jeweiligen Dienstvertrag. Wo diese Ordnung und der Vertrag einander widersprechen, geht der Vertrag vor.

## 2 Wer fahren darf
Ein Firmenfahrzeug darf lenken, wer bei uns beschäftigt ist, die nötige Lenkberechtigung besitzt und in der Fahrerliste des Sekretariats eingetragen ist. Leiharbeiter fahren nur mit schriftlicher Zustimmung des Obermonteurs. Betriebsfremde, auch Familienangehörige, fahren nicht, ausgenommen bei den persönlich zugeteilten Pkw laut Vertrag.
Das Sekretariat kontrolliert den Führerschein im Original zweimal im Jahr, im Jänner und im Juli, und vermerkt das in der Fahrerliste. Wer den Schein abgeben muss, ein Fahrverbot oder eine Nachschulung bekommt, meldet das unaufgefordert am nächsten Arbeitstag.
Für die Kombination Pritsche oder Kastenwagen mit dem Tieflader (zusammen über 3,5 t) ist die Klasse BE nötig. Den Lkw mit Ladekran fahren nur die zwei Mitarbeiter mit Klasse C, Fahrerqualifizierungsnachweis und Kranschein.

## 3 Alkohol, Medikamente, Handy
Am Steuer eines Firmenfahrzeugs gilt null Promille, auch auf der Heimfahrt von einer Firmenfeier. Wer Medikamente nimmt, die müde machen, sagt es dem Vorgesetzten und fährt nicht. Telefoniert wird nur über die Freisprecheinrichtung, Nachrichten tippen ist während der Fahrt verboten.
===
## 4 Übernahme und tägliche Kontrolle
Vor der ersten Fahrt des Tages macht der Lenker einen Rundgang: Reifen und Radmuttern, Beleuchtung, Spiegel, Scheiben, Flüssigkeitsverlust unter dem Fahrzeug, Ladung und Dachlast gesichert, Anhänger richtig gekuppelt samt Abreißseil und Stecker. Mängel werden vor Fahrtantritt behoben oder dem Obermonteur gemeldet. Mit Mängeln an Bremsen, Lenkung oder Reifen wird nicht gefahren.
In jedem Fahrzeug müssen sein: Zulassungsschein (Kopie genügt nicht), Unfallbericht-Formular, Warndreieck, Verbandzeug, Warnwesten für alle Sitzplätze, Feuerlöscher 2 kg, im Winter Schneeketten bei den Montagebussen und der Pritsche.

## 5 Fahrtenbuch
Für die Montagebusse, die Pritsche und den Lkw wird ein Fahrtenbuch geführt: Datum, Lenker, Abfahrts- und Zielort, Kilometerstand bei Abfahrt und Ankunft, Zweck oder Auftragsnummer. Das Buch liegt im Handschuhfach, die volle Seite wird am Monatsende fotografiert oder im Sekretariat abgegeben. Bei den persönlich zugeteilten Pkw genügt die monatliche Meldung des Kilometerstands.

## 6 Tanken und Laden
Getankt wird am Hoftank in der Industriestraße (Diesel). Die Zapfsäule wird mit dem Fahrzeugchip freigeschaltet, der Kilometerstand ist einzugeben. Der Hoftank ist von 06:00 bis 18:00 Uhr freigegeben. Unterwegs wird mit der Tankkarte des Fahrzeugs bezahlt, ausschließlich Diesel und Scheibenreiniger, keine Getränke, keine Wäsche. Die Karte gehört zum Fahrzeug und bleibt nicht in der Geldtasche des Lenkers. Der Zahlencode wird nicht auf die Karte geschrieben.
Das Elektroauto wird an der Wandladestation im Hof geladen. Mitarbeiter dürfen dort ihre privaten Elektroautos nicht laden, eine zweite Station mit Abrechnung ist für 2025 geplant.
===
## 7 Ladungssicherung
Der Lenker ist für die Sicherung der Ladung verantwortlich, auch wenn andere geladen haben. Grundregeln: schwere Teile nach unten und an die Stirnwand, formschlüssig laden, Lücken mit Paletten oder Kanthölzern füllen. Stahl auf Stahl rutscht: Zwischen Ladefläche und Stahlteilen sowie zwischen den Lagen liegen immer Antirutschmatten oder Kanthölzer. Niederzurren mit mindestens zwei Gurten je Stapel, bei Langmaterial alle 1,5 m.
Zurrgurte mit Einschnitten, beschädigten Nähten oder ohne lesbares Etikett werden ausgeschieden. Für scharfe Kanten gibt es Kantenschoner in jedem Fahrzeug. Geländerfelder werden stehend im A-Bock transportiert und einzeln gegurtet, beschichtete Flächen mit Vlies getrennt.
Ladung darf hinten bis zu einem Meter ohne Kennzeichnung hinausragen, darüber mit der rot-weißen Tafel, bei Dunkelheit mit roter Leuchte. Über 16 m Gesamtlänge oder 2,55 m Breite ist eine Bewilligung nötig. Die holt der Projektleiter ein, nicht der Fahrer.
Gasflaschen werden nur mit geschlossenen Ventilen und Schutzkappe in den belüfteten Flaschenhalterungen transportiert. Die Halterung im Kastenwagen fasst zwei Flaschen. Das orangefarbene Hinweisschild an der Hecktür ist Pflicht.

## 8 Anhänger
Vor jeder Fahrt mit Anhänger: Stützlast prüfen (Schwerpunkt knapp vor der Achse), Kupplung eingerastet und versperrt, Abreißseil in die Öse und nicht um den Kugelhals, Stecker, Stützrad ganz hochgekurbelt. Höchstgeschwindigkeit mit schwerem Anhänger auf Freilandstraßen 70 und auf Autobahnen 80 km/h. Der Tieflader wird nach Gebrauch gereinigt, die Rampen verriegelt.

## 9 Lkw: Lenk- und Ruhezeiten
Für den Lkw gelten die Sozialvorschriften. Die Fahrerkarte wird alle 28 Tage, der Massenspeicher alle 90 Tage vom Sekretariat ausgelesen. Die Fahrer erinnern selbst daran. Fahrten ohne Karte gibt es nicht.
===
## 10 Unfall
Bei einem Unfall: anhalten, Unfallstelle absichern, Erste Hilfe leisten, bei Verletzten Rettung und Polizei rufen. Bei reinem Sachschaden die Daten austauschen und den europäischen Unfallbericht ausfüllen, Fotos von beiden Fahrzeugen, der Endlage und den Kennzeichen machen. Kein Schuldanerkenntnis unterschreiben. Das Sekretariat wird noch am selben Tag verständigt und leitet die Meldung an die Versicherung weiter.
Auch kleine Schäden ohne Fremdbeteiligung (Kratzer, Delle beim Rangieren, Steinschlag) werden binnen zwei Arbeitstagen gemeldet. Wer einen Schaden verschweigt, muss mit Konsequenzen rechnen. Wer ihn meldet, nicht.

## 11 Panne
Die Nummer des Pannendienstes klebt innen an der Sonnenblende. Abschleppen durch Kollegen mit Seil ist bei den Montagebussen wegen des Automatikgetriebes verboten. Ein Ersatzfahrzeug organisiert das Sekretariat, außerhalb der Bürozeit der Obermonteur.

## 12 Strafen
Organmandate, Anonymverfügungen und Strafverfügungen wegen zu schnellen Fahrens, Falschparkens, fehlender Vignette, Telefonierens oder nicht angelegten Gurts trägt der Lenker selbst. Die Firma gibt der Behörde auf Anfrage bekannt, wer gefahren ist, und verrechnet dafür keinen Aufwand. Bezahlt die Firma eine Strafe im Voraus, weil die Frist sonst abläuft, wird der Betrag mit der nächsten Lohnabrechnung einbehalten.
Strafen, die die Firma zu verantworten hat, zahlt die Firma: Überladung auf Anweisung, technische Mängel, die gemeldet und nicht behoben wurden, fehlende Bewilligungen für Sondertransporte. Wer überladen fahren soll, darf und soll die Fahrt ablehnen.

## 13 Haftung für Schäden
Für Schäden am Fahrzeug bei Dienstfahrten gilt das Dienstnehmerhaftpflichtgesetz. Bei einem entschuldbaren Versehen wird nichts verlangt. Bei grober Fahrlässigkeit (zum Beispiel Alkohol, Handy am Steuer, ungesicherte Ladung) kann die Firma den Selbstbehalt der Kaskoversicherung bis zur Höhe von 800 EUR zurückfordern.
===
## 14 Pflege und Sauberkeit
Jedes Fahrzeug hat einen Verantwortlichen laut Fahrzeugliste. Er sorgt dafür, dass das Fahrzeug einmal im Monat innen gereinigt und außen gewaschen wird. Dafür gibt es die Waschkarte der Waschstraße an der Bundesstraße, sie hängt im Schlüsselkasten. Im Winter wird alle zwei Wochen gewaschen, wegen des Streusalzes auch der Unterboden.
Die Montagebusse werden jeden Freitag ausgeräumt: Abfall, Leergut, Reststücke und Verpackungen hinaus, Maschinen und Messgeräte zurück ins Montagelager. Im Fahrzeug wird nicht geraucht.

## 15 Service und Reparaturen
Service und Reparaturen laufen über das Sekretariat. Leuchtet eine Warnlampe oder zeigt die Anzeige ein fälliges Service, bitte am selben Tag melden und nicht warten, bis es dem Nächsten auffällt. Termine in der Werkstätte werden so gelegt, dass das Fahrzeug am Abend gebracht und in der Früh geholt wird.
Niemand bestellt selbst Reparaturen oder Zubehör. Ausgenommen sind Notfälle unterwegs bis 300 EUR (Reifenpanne, Glühbirne, Wischerblätter), die Rechnung lautet auf die Firma.

## 16 Reifen und Winter
Winterreifen sind von 1. November bis 15. April Pflicht, wir wechseln in der zweiten Oktoberhälfte und nach Ostern. Die Termine hängt das Sekretariat aus. Winterreifen werden bei 4 mm Restprofil ersetzt, Sommerreifen bei 3 mm. Eiskratzer, Besen und ein Sack Streusplitt gehören von November bis März in jeden Montagebus.

## 17 Private Nutzung
Montagebusse, Pritsche, Lkw und Anhänger werden nicht privat genutzt. Für einen Umzug oder Ähnliches kann der Geschäftsführer im Einzelfall eine Ausnahme genehmigen. Dann gilt: schriftlich, Kilometer ins Fahrtenbuch, Treibstoff wird ersetzt, 0,50 EUR je Kilometer für die Kaffeekassa. Monteure, die mit dem Bus direkt von zu Hause zur Baustelle fahren, tun das im Auftrag der Firma. Umwege für private Erledigungen sind keine Dienstfahrt.

## 18 Schlussbestimmung
Wer wiederholt gegen diese Ordnung verstößt, verliert die Berechtigung, Firmenfahrzeuge zu lenken. Die Ordnung wird bei der jährlichen Unterweisung besprochen und liegt in jedem Fahrzeug im Handschuhfach.

Sankt Veit am Forst, 02.10.2023
Gerhard Achleitner · Mag. Sabine Achleitner-Roth
""", fusszeile="Achleitner Metallbau GmbH · Fuhrparkordnung · Fassung 02.10.2023", titel="Fuhrparkordnung")

dok(F + "Reifenwechsel_Herbst_2024.docx", "docx", KOPF + """

# Aushang: Winterreifen und Wintercheck 2024

>> Sekretariat, 14.10.2024

Die Winterreifen werden heuer wieder bei Reifen Kollmann in Murfeld montiert. Bitte die Fahrzeuge zum angegebenen Termin bis 07:00 Uhr dort abstellen, der Schlüssel kommt in den Einwurfkasten. Abholung jeweils ab 11:30 Uhr. Die Montagebusse und die Pritsche bitte am Vorabend ausräumen, Dachlast herunter.

| Tag | Fahrzeug | bringt | Anmerkung |
| Dienstag, 22.10. | MU 815 CK (Pritsche) | Partie 3 | |
| Dienstag, 22.10. | MU 236 DX (Bus 1) | Gschier | bekommt vier neue Winterreifen |
| Mittwoch, 23.10. | MU 237 DX (Bus 2) | Partie 2 | |
| Mittwoch, 23.10. | MU 590 EL (Servicebus) | Kowald | |
| Dienstag, 29.10. | MU 77 GA | Hr. Achleitner | |
| Dienstag, 29.10. | MU 301 FB | Fr. Lesjak | |
| Mittwoch, 30.10. | MU 302 FB | Hr. Prettenthaler | |
| Mittwoch, 30.10. | MU 303 FB | Hr. Wurzinger | |

Der Lkw fährt ganzjährig mit Reifen für jede Witterung an der Antriebsachse und braucht keinen Termin.

Beim Wechsel wird gleich der Wintercheck gemacht: Frostschutz, Batterie, Wischerblätter, Beleuchtung. In die Busse kommen wieder Schneeketten, Eiskratzer, Besen und Streusplitt. Wer etwas davon nicht findet, meldet sich bei mir.

Roswitha Temmel
""", autor="Roswitha Temmel")

dok(F + "IMG_2291.jpg", "foto", """
!! FAHRTENBUCH   Kennzeichen: MU 237 DX
Monat: September 2024       Blatt 2

| Tag | Lenker | Fahrt | km Ab | km An |
| 16.9. | Pichler | Firma - Sonnleiten Haus 3 - Firma | 102.318 | 102.372 |
| 17.9. | Pichler | Firma - Sonnleiten - Verzinkerei - Firma | 102.372 | 102.561 |
| 18.9. | Pichler | Firma - Weingut Tschermonegg - Firma | 102.561 | 102.647 |
| 19.9. | Hasler | Firma - Weingut Tschermonegg - Firma | 102.647 | 102.733 |
| 20.9. | Hasler | Firma - Baumarkt Murfeld - Firma | 102.733 | 102.751 |
| 23.9. | Pichler | Firma - Graz Glas Lackner - Tschermonegg | 102.751 | 102.930 |
| 24.9. | Pichler | Tschermonegg - Firma | 102.930 | 102.973 |
| 25.9. | Pichler | Firma - Kernstock Logistik - Firma | 102.973 | 103.021 |
| 26.9. | Hasler | Firma - Kernstock - Firma (2x) | 103.021 | 103.117 |
| 27.9. | Pichler | Firma - Sonnleiten Haus 4 - Firma | 103.117 | 103.171 |

Getankt: 18.9. Hoftank 61 l / 26.9. Hoftank 58 l
Bemerkung: 23.9. Übernachtung, Schiebetür rechts klemmt!
""", pt=11.5, nn=True)

# ===========================================================================
# Werkstatt
# ===========================================================================
dok(W + "Maschinenliste_Wartungsplan.xlsx", "xlsx", blaetter=[
    ("Maschinen", [
        ["Maschinenliste mit Wartungsplan, geführt vom Werkstattleiter, Stand 01.10.2024"],
        [],
        ["Nr.", "Maschine", "Hersteller, Type", "Baujahr", "Standort", "Wartung intern", "Wartung extern", "letzte externe Wartung", "nächste", "Verantwortlich"],
        ["M-01", "Bandsäge mit Längenanschlag", "Kaltschnitt BS 460", 2014, "Halle 2", "wöchentlich: Spänebürste, Bandspannung, Kühlschmierstoff nachfüllen", "jährlich", "11/2023", "11/2024", "Kowald"],
        ["M-02", "Bohr-Säge-Anlage CNC", "Profilmaster 1000", 2017, "Halle 2", "täglich: Späne, Spannbacken; monatlich: Führungen schmieren", "jährlich durch Hersteller", "02/2024", "02/2025", "Kowald"],
        ["M-03", "CNC-Plasmaschneidanlage", "Brightforge PX125, Tisch 3000 x 1500", 2024, "Halle 2", "laut Herstelleranleitung, Schlackewanne wöchentlich leeren", "erste Inspektion nach 500 Betriebsstunden", "Inbetriebnahme 09/2024", "nach Stundenzähler", "Jovanović"],
        ["M-04", "Tafelschere", "Schnittwerk TS 3006", 2009, "Halle 1", "monatlich: Schnittspalt, Schmierplan", "alle 2 Jahre Messer schleifen", "06/2023", "06/2025", "Reinisch"],
        ["M-05", "Abkantpresse 2 m, 80 t", "Biegetec AP 80", 2006, "Halle 1", "monatlich: Hydrauliköl prüfen, Lichtschranke testen", "jährlich Sicherheitsprüfung", "03/2024", "03/2025", "Reinisch"],
        ["M-06", "Profilstahlschere und Lochstanze", "Stanzfix 60", 2011, "Halle 1", "monatlich: Messer, Stempel", "bei Bedarf", "", "", "Reinisch"],
        ["M-07", "Säulenbohrmaschine", "Bohrwerk SB 40", 1998, "Halle 1", "monatlich", "keine", "", "", "Hodžić"],
        ["M-08", "Rohrbiegemaschine", "Rundform RB 76", 2015, "Halle 1", "nach Gebrauch reinigen", "keine", "", "", "Reinisch"],
        ["M-09", "Hallenkran 5 t, Halle 1", "Krantec ELK 5", 2003, "Halle 1", "täglich Sichtkontrolle durch Bediener", "jährliche Prüfung durch Sachkundigen", "04/2024", "04/2025", "Trummer"],
        ["M-10", "Hallenkran 8 t, Halle 2", "Krantec ZLK 8", 2012, "Halle 2", "täglich Sichtkontrolle durch Bediener", "jährliche Prüfung durch Sachkundigen", "04/2024", "04/2025", "Trummer"],
        ["M-11", "Schraubenkompressor 15 kW", "Aerostar SK 15", 2016, "Kompressorraum Halle 1", "wöchentlich: Kondensat, Ölstand", "jährlich oder alle 3.000 Stunden", "05/2024", "05/2025", "Wippel"],
        ["M-12", "Kolbenkompressor 7,5 kW", "Aerostar K 750", 2008, "Bahnhofstraße", "wöchentlich: Kondensat ablassen", "jährlich", "05/2024", "05/2025", "Wippel"],
        ["M-13", "Schweißrauchabsaugung zentral", "Filtair Z 8000", 2019, "Halle 1 und 2", "monatlich: Staubsammelbehälter", "jährlich: Filterwechsel, Luftmengenmessung", "08/2024", "08/2025", "Hodžić"],
        ["M-14", "Pulverkabine mit Rückgewinnung", "Coatline K2", 2020, "Bahnhofstraße", "täglich reinigen, wöchentlich Erdung messen", "jährlich", "01/2024", "01/2025", "Wippel"],
        ["M-15", "Einbrennofen gasbeheizt", "Coatline O 7000", 2020, "Bahnhofstraße", "vierteljährlich Temperaturmessung mit Datenlogger", "jährlich Brennerservice", "04/2024", "04/2025", "Wippel"],
        ["M-16", "Strahlkabine", "Sandmann SK 3", 2020, "Bahnhofstraße", "wöchentlich: Strahlmittel sieben, Schläuche prüfen", "jährlich", "01/2024", "01/2025", "Wippel"],
        ["M-17", "Kappsäge Aluminium", "Alucut 400", 2013, "Halle 2", "monatlich", "keine", "", "", "Kowald"],
        ["M-18", "Trockenofen für Elektroden", "Elektrotherm T 50", 2010, "Zusatzwerkstofflager", "halbjährlich Temperatur mit Kontaktthermometer vergleichen", "keine", "", "", "Hodžić"],
    ]),
    ("Störungen 2024", [
        ["Größere Störungen und Stillstände 2024"],
        [],
        ["Datum", "Maschine", "Störung", "Stillstand Std.", "Behebung", "Kosten EUR netto"],
        ["29.01.2024", "M-01 Bandsäge", "Sägebänder reißen an der Schweißstelle (4 Stück in 3 Wochen)", 6, "Charge reklamiert, anderer Lieferant", 0.00],
        ["01.02.2024", "Hallenheizung Tor 2", "Brennerstörung Dunkelstrahler", 0, "Kundendienst, Zündelektrode getauscht", 286.00],
        ["25.03.2024", "M-15 Einbrennofen", "Temperatur im hinteren Drittel 19 Grad zu niedrig", 16, "Umluftklappe eingestellt", 540.00],
        ["29.04.2024", "M-17 Kappsäge", "Lager der Sägewelle defekt", 8, "Lager intern getauscht", 74.00],
        ["03.06.2024", "Druckluftnetz", "Leckagen an Kupplungen, Druckabfall 2 bar über das Wochenende", 0, "11 Kupplungen und 2 Schläuche getauscht", 318.00],
        ["11.09.2024", "M-02 Bohr-Säge-Anlage", "Längenmesssystem zählt falsch", 11, "Techniker des Herstellers, Messrad getauscht", 1240.00],
        ["01.10.2024", "M-03 Plasmaanlage", "starker Bart am Schnitt", 2, "Düse und Elektrode getauscht, Schneidhöhe neu eingemessen", 96.00],
    ]),
], autor="Elvir Hodžić")

BRIGHTFORGE_FUSS = "Brightforge Tooling Ltd. · Carbrook Works, Sheffield · Registered in England No. 0999123 · Original instructions"
dok(W + "Handbuecher/PX125_Operating_Manual.pdf", "pdf", """
>> Brightforge Tooling Ltd.
>> Carbrook Works, 41 Foundry Lane, Sheffield S9 9ZZ, United Kingdom
>> service@brightforge.example · +44 114 555 0142

# PX125 CNC Plasma Cutting System

!! Operating and Maintenance Manual (short form for operators)

>> Document BF-PX125-OM-EN, Issue 6, March 2024
>> Machine serial number: PX125-24-0387 · Table size 3000 x 1500 mm

## About this manual
This short-form manual covers daily operation, consumables and routine maintenance of the PX125 plasma cutting system with the BF-125 power source and the liquid-cooled machine torch MT-125. It does not replace the full technical manual supplied on the USB card inside the control cabinet. Read it completely before you operate the machine. Keep it at the machine.

## 1 Safety summary
Plasma cutting produces intense ultraviolet light, noise above 100 dB(A), hot metal and fumes. The open-circuit voltage of the power source is 320 V DC and can kill.
Wear shade 5 eye protection for currents up to 60 A and shade 8 above that. Wear hearing protection, flame-resistant clothing and dry gloves without holes.
Never touch the torch body, the workpiece or the water table while the machine is in automatic mode. Do not reach under the gantry.
The downdraft extraction must be running before the arc is started. The machine is interlocked with the extraction fan. Do not bridge the interlock.
Do not cut closed containers, galvanised parts or painted parts on this table unless the extraction and filter have been approved for it. Cutting aluminium over a water table can release hydrogen. Use the dry downdraft configuration only.
People with pacemakers must keep at least 2 m away from the power source and the torch lead while cutting.
Switch off at the main isolator and wait five minutes before opening the power source or the torch lead connections.
===
## 2 Technical data and site requirements
| Item | Value |
| Cutting current | 30 to 125 A, 100 % duty cycle at 40 °C |
| Mains supply | 3 x 400 V, 50 Hz, fuse 63 A slow, earth conductor 16 mm² |
| Recommended pierce capacity, mild steel | 25 mm |
| Maximum edge-start capacity, mild steel | 38 mm |
| Positioning speed | 20 m/min |
| Positioning accuracy | plus or minus 0.2 mm per metre |
| Plasma gas | compressed air or oxygen (mild steel), nitrogen (stainless steel, aluminium) |
| Compressed air | 6.2 to 8.0 bar at the machine, at least 250 litres per minute, oil-free, dew point minus 20 °C or lower |
| Torch coolant | Brightforge BC-30, tank capacity 11 litres |
| Weight of gantry and table, empty | 1,950 kg |
| Floor loading with 25 mm plate | 3,400 kg on eight feet |

!! Compressed air quality
Most cut-quality problems and short consumable life are caused by moist or oily air. The filter unit supplied with the machine has three stages. Drain the first bowl daily if it has no automatic drain. Replace the second-stage element when the indicator turns red. If water is found in the third bowl, stop cutting and have the site air dryer checked.

!! Earthing
The work table is connected to the star point of the power source with the 70 mm² cable supplied. In addition the table frame must be connected to a separate earth rod next to the machine. Poor earthing causes interference with the height control and with other CNC machines nearby.

!! Environment
Ambient temperature 5 to 40 °C. Do not install the control cabinet where grinding dust can enter. Leave 600 mm free behind the power source for cooling air.
===
## 3 Daily start-up and cutting
1. Check the coolant level in the sight glass (between the two marks) and the air pressure at the regulator.
2. Switch on the extraction, then the main isolator, then the control. Wait for the self-test to finish. Reference all axes.
3. Inspect the consumables (section 4). Fit the set that matches the cutting current of the first job. The current is stamped on the nozzle.
4. Load the plate with the crane or forklift. Do not drop the plate on the slats. Make sure the plate lies flat, and clamp the work lead to the table, not to the plate.
5. Select the program from the list of new programs. Check material and thickness in the header against the plate on the table.
6. Run the plate alignment routine: touch two points on the long edge, and the control rotates the program.
7. Run the program in test mode (no arc) for the first part of every new nesting plan.
8. Start the program. Stay at the operator console. Watch the first pierce.
9. After the last cut wait until the gantry has parked. Parts are hot: use tongs or a magnet. Remove small parts that have tipped up before the next program starts, because they are the most common cause of torch collisions.

!! Cut chart for mild steel, air plasma (extract)
| Thickness | Current | Cutting speed | Pierce height | Pierce delay | Kerf width |
| 3 mm | 45 A | 4,300 mm/min | 3.8 mm | 0.2 s | 1.4 mm |
| 6 mm | 65 A | 2,900 mm/min | 3.8 mm | 0.4 s | 1.6 mm |
| 10 mm | 85 A | 2,100 mm/min | 4.5 mm | 0.6 s | 1.9 mm |
| 12 mm | 105 A | 2,000 mm/min | 4.5 mm | 0.7 s | 2.1 mm |
| 15 mm | 125 A | 1,650 mm/min | 5.0 mm | 0.9 s | 2.3 mm |
| 20 mm | 125 A | 1,100 mm/min | 6.0 mm | 1.3 s | 2.5 mm |
| 25 mm | 125 A | 720 mm/min | 6.5 mm | 2.0 s | 2.8 mm |

The values are starting points. A cut that is too slow leaves heavy low-speed dross that is easy to knock off. A cut that is too fast leaves fine, hard dross and a lagging cut angle. Holes should not be smaller than 1.5 times the plate thickness. Use the hole-quality setting in the nesting software for bolt holes.
===
## 4 Consumables
The consumable stack consists of electrode, swirl ring, nozzle, retaining cap and shield. Always use parts of the same current rating. Lubricate the O-rings with a thin film of the silicone grease supplied, never with other grease.

!! When to change
Electrode: Look at the hafnium insert in the tip. A new electrode is flat. Replace the electrode when the pit is deeper than 1.2 mm (use the gauge on the consumable box lid). An electrode that is run to failure will destroy the nozzle and can damage the torch.
Nozzle: Replace when the orifice is no longer round, is nicked, or has grown visibly. As a rule the nozzle is changed together with the electrode.
Swirl ring: Replace when cracked or when the small holes are blocked. Typically lasts five to ten electrode changes.
Shield: Clean off spatter daily. Replace when the centre hole is damaged.
Retaining cap: Replace when the thread is worn or the cap is burnt.

!! Typical life at 125 A, mild steel, 20-second cuts
| Part | Part number | Typical number of pierces |
| Electrode 125 A | BF-220-125E | 900 to 1,100 |
| Nozzle 125 A | BF-220-125N | 900 to 1,100 |
| Shield 125 A | BF-220-125S | 3,000 |
| Swirl ring | BF-220-SR | 6,000 |

Many short cuts with many pierces shorten the life. So does piercing above the recommended thickness, and ramp-down errors, where the arc snaps out at the plate edge instead of being ramped down by the program.

!! Ordering
Order consumables with the part number and the machine serial number. A starter kit for 45, 85 and 125 A is delivered with the machine. Non-genuine parts void the warranty of the torch.
===
## 5 Routine maintenance
| Interval | Task |
| Every shift | Check consumables. Clean the shield. Drain the air filter bowl. Check the coolant level. |
| Weekly | Empty the slag drawers under the table. Wipe the guide rails with a dry cloth and apply a thin film of rail oil. Check the torch lead for cuts and burns. |
| Monthly | Blow out the power source with dry air at low pressure (isolator off). Check the work lead clamp and the earth connections. Test the torch collision sensor by pushing the torch sideways by hand. Check the slats and turn or replace worn ones. |
| Every 6 months | Replace the torch coolant and the coolant filter. Measure the conductivity of the new coolant after one hour of circulation: it must be below 10 microsiemens per centimetre. Never top up with tap water. Clean the coolant flow switch. |
| Every 12 months or 2,000 arc hours | Replace the air filter elements of all three stages. Check the gantry belt tension and the rack-and-pinion backlash. Have the power source inspected and the current output verified by a Brightforge technician or an approved partner. |

!! Coolant
Use only Brightforge BC-30 premixed coolant. It protects down to minus 12 °C. If the workshop can get colder, ask for BC-50. Used coolant contains copper and must be disposed of as chemical waste, not poured into the drain.

!! First inspection
The first inspection after 500 arc hours is included in the purchase price if it is booked within 12 months of commissioning. It includes a firmware update of the control and the height controller.

!! Slats
Worn slats let small parts fall through and cause the plate to sag. Do not weld new slats in place while the machine is switched on.
===
## 6 Troubleshooting
| Code or symptom | Meaning | What to do |
| E-011 | Extraction interlock open | Switch on the extraction. Check the fan contactor. |
| E-017 | Coolant flow too low | Check the level and the filter. Look for kinks in the torch lead. Bleed the pump. |
| E-019 | Coolant temperature too high | Clean the radiator. Check the fan. Reduce the duty cycle. |
| E-023 | Torch collision | Remove the obstacle. Re-seat the torch in the magnetic mount. Reference the Z axis. Inspect the shield. |
| E-031 | Air pressure too low | Check the site supply and the filters. The minimum at the machine is 6.2 bar while the gas is flowing. |
| E-042 | No arc transfer | Check the work lead. Check the consumables. Pierce height may be too high. |
| E-055 | Consumables missing or cap loose | Tighten the retaining cap by hand. Do not use tools. |
| E-061 | Height control lost contact | Clean the plate surface. Check the earthing of the table. |
| Bevelled cut edge on one side | Nozzle orifice worn or torch not square | Change the nozzle. Check squareness with the set-up gauge. |
| Heavy dross at the bottom | Speed too low or current too high | Follow the cut chart. Check the plate thickness. |
| Arc goes out during the cut | Speed too high, worn electrode, or moisture in the air | Slow down. Change the electrode. Check the filter bowls. |
| Parts not to size | Kerf compensation wrong or belt loose | Measure the kerf on a test square of 100 mm. Correct the value in the nesting software. |

## 7 Warranty and service
The warranty period is 24 months from the date of commissioning for the table, the gantry and the control, and 36 months for the power source. The torch and the torch lead are covered for 12 months. Consumables are excluded.
Service hotline: +44 114 555 0142, Monday to Friday 07:00 to 16:00 UK time. Remote support requires an internet connection to the control and the consent of the owner for each session. Have the serial number and the error code ready when you call.
""", fusszeile=BRIGHTFORGE_FUSS, titel="PX125 Operating Manual")

dok(W + "Betriebsanweisung_Winkelschleifer.docx", "docx", KOPF + """

# Betriebsanweisung Winkelschleifer und Trennschleifer

>> Nr. BA-07, Stand 09.01.2024 · Aushang an den Schleifplätzen und in jedem Montagebus

## Anwendungsbereich
Arbeiten mit handgeführten Winkelschleifern (115 bis 230 mm), mit Netz- oder Akkubetrieb, in der Werkstatt und auf Montage.

## Gefahren
Wegfliegende Bruchstücke berstender Scheiben. Rückschlag beim Verkanten. Funkenflug und Brandgefahr. Lärm über 95 dB(A). Staub, bei Edelstahl und verzinktem Material gesundheitsschädlich. Schnittverletzungen durch die nachlaufende Scheibe. Hand-Arm-Vibrationen.

## Schutzmaßnahmen und Verhaltensregeln
Schutzbrille, bei Arbeiten über Kopf und beim Trennen zusätzlich Gesichtsschutz. Gehörschutz, Handschuhe, eng anliegende Kleidung, Sicherheitsschuhe. Bei Edelstahl und Zink Atemschutz FFP3 oder Absaugung.
Die Schutzhaube wird nie abgenommen. Der Zusatzhandgriff ist montiert, gearbeitet wird mit beiden Händen.
Nur Scheiben verwenden, die für die Drehzahl der Maschine zugelassen sind und deren Ablaufdatum (am Metallring) nicht überschritten ist. Trennscheiben nie zum Schruppen verwenden. Scheiben mit Rissen, Ausbrüchen oder nach einem Sturz entsorgen.
Neue Scheibe: 30 Sekunden Probelauf, dabei steht niemand in der Scheibenebene.
Werkstück einspannen oder gegen Verrutschen sichern. Den Trennschnitt so legen, dass sich der Spalt öffnet und die Scheibe nicht klemmt.
Maschine erst ablegen, wenn die Scheibe steht. Vor dem Scheibenwechsel Stecker ziehen oder Akku abnehmen.
Funkenflug weg von Personen, Gasflaschen, Schläuchen und brennbarem Material lenken. Auf Montage in fremden Gebäuden gilt der Freigabeschein für Heißarbeiten.
Maschinen mit 230 mm Scheibe dürfen Lehrlinge erst ab dem zweiten Lehrjahr und nur unter Aufsicht verwenden.
Die tägliche Einsatzzeit am großen Winkelschleifer soll zwei Stunden nicht überschreiten, danach Wechsel der Tätigkeit.

## Verhalten bei Störungen
Bei ungewöhnlichen Vibrationen oder Geräuschen sofort abschalten, Scheibe und Flansch prüfen. Beschädigte Kabel, Schalter oder Hauben: Maschine mit dem roten Anhänger sperren und dem Werkstattleiter geben.

## Erste Hilfe
Fremdkörper im Auge: nicht reiben, Auge abdecken, Ersthelfer, Augenarzt. Schnittwunden: steril abdecken, bei starker Blutung Druckverband, Rettung 144. Jede Verletzung ins Verbandbuch eintragen.

## Instandhaltung
Elektrische Prüfung jährlich (Plakette). Lüftungsschlitze wöchentlich ausblasen. Reparaturen nur durch den Kundendienst.

Freigegeben: E. Hodžić, Werkstattleiter · S. Zmugg, Sicherheitsvertrauensperson
""", autor="Sandra Zmugg")

dok(W + "Gefahrstoffverzeichnis.xlsx", "xlsx", blaetter=[("Verzeichnis", [
    ["Verzeichnis der gefährlichen Arbeitsstoffe, beide Standorte, Stand 05.02.2024"],
    ["Sicherheitsdatenblätter: Ordner im Meisterbüro und am Server unter QM/Arbeitssicherheit. Geführt von S. Zmugg."],
    [],
    ["Nr.", "Produkt", "Verwendung", "Kennzeichnung", "Signalwort", "Lagerort", "übliche Menge", "Schutzmaßnahmen", "Datenblatt vom"],
    [1, "Acetylen, gelöst", "Brennschneiden, Flammrichten", "GHS02, GHS04", "Gefahr", "Gasflaschenlager außen", "6 Flaschen", "Flaschen stehend, Rückschlagsicherung", "03/2023"],
    [2, "Sauerstoff, verdichtet", "Brennschneiden", "GHS03, GHS04", "Gefahr", "Gasflaschenlager außen", "8 Flaschen", "öl- und fettfrei halten", "03/2023"],
    [3, "Mischgas Argon mit 18 % Kohlendioxid", "MAG-Schweißen", "GHS04", "Achtung", "Gasflaschenlager außen, Bündel Halle 1", "2 Bündel, 10 Flaschen", "Lüftung, in Gruben Erstickungsgefahr", "03/2023"],
    [4, "Argon 4.6", "WIG-Schweißen", "GHS04", "Achtung", "Gasflaschenlager außen", "6 Flaschen", "Lüftung", "03/2023"],
    [5, "Formiergas Stickstoff mit 5 % Wasserstoff", "Wurzelschutz Edelstahl", "GHS04", "Achtung", "Gasflaschenlager außen", "2 Flaschen", "Lüftung", "03/2023"],
    [6, "Beizpaste für Edelstahl (Flusssäure, Salpetersäure)", "Entfernen von Anlauffarben", "GHS05, GHS06", "Gefahr", "Giftschrank Halle 2, versperrt", "4 kg", "nur unterwiesene Personen, Säureschutzhandschuhe, Gesichtsschutz, Calciumgluconat-Gel im Verbandskasten", "11/2023"],
    [7, "Zinkstaubfarbe, Spray", "Ausbessern von Fehlstellen nach dem Verzinken", "GHS02, GHS07, GHS09", "Gefahr", "Sicherheitsschrank Halle 2", "48 Dosen", "nicht in der Nähe von Schweißarbeiten", "06/2022"],
    [8, "Kaltzinkfarbe, streichbar", "Ausbessern auf Montage", "GHS02, GHS07, GHS09", "Achtung", "Sicherheitsschrank Halle 2", "20 kg", "Handschuhe, Lüftung", "06/2022"],
    [9, "Nitroverdünnung", "Reinigen, Entfetten", "GHS02, GHS07, GHS08", "Gefahr", "Sicherheitsschrank Halle 2", "60 l", "nur Tagesbedarf am Platz, Lappen in den roten Behälter", "01/2024"],
    [10, "Aceton", "Entfetten vor dem Kleben und Beschichten", "GHS02, GHS07", "Gefahr", "Sicherheitsschrank Halle 2 und Bahnhofstraße", "25 l", "Zündquellen fernhalten, Handschuhe aus Butyl", "01/2024"],
    [11, "Kühlschmierstoff-Konzentrat", "Bandsäge, Bohranlage", "GHS07", "Achtung", "Öllager", "2 Fässer zu 60 l", "Hautschutzplan, Konzentration wöchentlich messen", "09/2022"],
    [12, "Hydrauliköl HLP 46", "Abkantpresse, Schere, Stapler", "keine", "", "Öllager", "200 l", "Auffangwanne", "09/2022"],
    [13, "Dieselkraftstoff", "Hoftank, Stapler", "GHS02, GHS07, GHS08, GHS09", "Gefahr", "Hoftank doppelwandig", "bis 3.000 l", "Bindemittel beim Tank, Leckanzeige monatlich prüfen", "05/2023"],
    [14, "Pulverlack Polyester, Fassadenqualität", "Beschichtung", "keine (Staubexplosionsgefahr beachten)", "", "Pulverlager Bahnhofstraße", "rund 1.200 kg", "Absaugung, Erdung, Staubmaske P2", "04/2024"],
    [15, "Epoxid-Grundierpulver", "Duplex-Grundierung", "GHS07, sensibilisierend", "Achtung", "Pulverlager Bahnhofstraße", "150 kg", "Hautkontakt vermeiden, Handschuhe", "04/2024"],
    [16, "Konversionschemie chromfrei", "Vorbehandlung Aluminium", "GHS05", "Gefahr", "Chemikalienlager Bahnhofstraße", "120 l", "Schutzbrille, Augendusche am Platz", "02/2023"],
    [17, "Alkalischer Entfetter", "Vorbehandlung", "GHS05", "Gefahr", "Chemikalienlager Bahnhofstraße", "200 l", "Schutzbrille, Handschuhe", "02/2023"],
    [18, "Trennspray für Schweißarbeiten, silikonfrei", "Spritzerschutz", "GHS02", "Gefahr", "Zusatzwerkstofflager", "5 Kanister zu 10 l", "nicht einatmen", "08/2023"],
    [19, "Schweißrauch (entsteht bei der Arbeit)", "alle Schweißverfahren", "kein Produkt", "", "", "", "Absaugung an jedem Platz, bei Edelstahl zusätzlich Gebläsehelm", ""],
    [20, "Montagekleber und Dichtstoff auf MS-Polymer-Basis", "Fassade, Glasleisten", "keine", "", "Montagelager", "120 Kartuschen", "Lüftung", "10/2023"],
    [21, "Verbundmörtel Vinylester (Injektionsanker)", "Befestigung auf Montage", "GHS07, GHS09, sensibilisierend", "Achtung", "Montagelager", "60 Kartuschen", "Handschuhe, Ablaufdatum beachten", "10/2023"],
])], autor="Sandra Zmugg")

dok(W + "Dokument7.docx", "docx", KOPF + """

# Regeln für Hallenkrane und Anschlagmittel

>> Stand 10.05.2024, M. Trummer und S. Zmugg · überarbeitet nach dem Vorfall vom 02.05.

## Wer bedienen darf
Die beiden Hallenkrane bedient nur, wer über 18 Jahre alt ist, vom Kranbeauftragten eingeschult wurde und in der Liste beim Kranschalter steht. Lehrlinge ab dem zweiten Lehrjahr dürfen unter Aufsicht eines Facharbeiters anschlagen und fahren.

## Vor der ersten Fahrt am Tag
Funksteuerung auf Beschädigung ansehen, Not-Halt probieren, Haken und Hakensicherung ansehen, Seil auf Drahtbrüche und Quetschungen ansehen, Hubendschalter oben einmal anfahren. Wenn etwas nicht passt: Kran am Hauptschalter abschalten, Schild anhängen, Trummer oder Hodžić holen.

## Anschlagen
Das Gewicht des Teils steht auf der Stückliste oder wird überschlagen: Stahl wiegt rund 8 kg je Millimeter Dicke und Quadratmeter. Im Zweifel die Kranwaage nehmen.
Die Tragfähigkeit steht am Etikett des Anschlagmittels. Ein Anschlagmittel ohne lesbares Etikett wird nicht verwendet. Bei Ketten und Schlingen im Zweistrang verringert der Neigungswinkel die Tragfähigkeit, über 60 Grad zur Senkrechten wird nicht angeschlagen.
An scharfen Kanten immer Kantenschoner unterlegen, bei Rundschlingen und Hebebändern genauso wie bei Ketten. Als scharf gilt jede Kante, deren Radius kleiner ist als die Dicke des Bandes, also praktisch jeder Flansch und jedes gesägte Blech. Die Kantenschoner liegen in der roten Kiste beim Kranschalter.
Lange Teile mit zwei Strängen oder mit der Traverse heben. Bleche nur mit den Blechklemmen, deren Greifbereich zur Blechdicke passt, einzelne Tafeln, nie Pakete.
Lasthebemagnete nur für ebene, saubere Bleche ab 5 mm, nie über Personen und nie für den Transport über weite Strecken.

## Fahren
Niemand steht oder geht unter der Last. Die Last wird nur so hoch gehoben wie nötig und von Hand nur mit dem Führungsseil gelenkt. Schrägziehen und Losreißen festsitzender Teile sind verboten. Beim Wenden großer Teile steht der Bediener auf der Seite, von der sich die Last wegdreht.
Die Last bleibt nie unbeaufsichtigt hängen. Am Abend wird der Haken auf zwei Meter Höhe hochgefahren und der Kran in die Parkposition beim Giebel gestellt.

## Prüfung der Anschlagmittel
| Anschlagmittel | Sichtkontrolle | Prüfung durch Sachkundigen | Ausscheiden bei |
| Rundschlingen, Hebebänder | vor jedem Einsatz | jährlich | Schnitten im Mantel, Hitzeschäden, unleserlichem Etikett, Verfärbung durch Chemikalien |
| Ketten Güteklasse 8 und 10 | vor jedem Einsatz | jährlich, alle drei Jahre mit Rissprüfung | Längung über 5 %, verbogenen Gliedern, Kerben, fehlender Hakensicherung |
| Schäkel, Ringschrauben | vor jedem Einsatz | jährlich | verbogenem Bolzen, beschädigtem Gewinde |
| Blechklemmen, Magnete, Traversen | vor jedem Einsatz | jährlich | abgenutzten Greifbacken, Rissen |

Ausgeschiedene Schlingen werden sofort zerschnitten, damit sie niemand aus dem Container holt. Die Liste aller Anschlagmittel mit Nummer und Prüfdatum führt der Kranbeauftragte.
""", autor="Manfred Trummer", nn=True)

dok(W + "Messprotokoll_Einbrennofen_2024-07.pdf", "pdf", KOPF + """

# Messprotokoll Temperaturverteilung Einbrennofen

>> Standort Bahnhofstraße 31 · Ofen M-15 · Messung Nr. 2/2024

| Angabe | Wert |
| Datum | Dienstag, 09.07.2024 |
| Durchgeführt von | Franz Wippel, Ivana Petrović |
| Messgerät | Datenlogger PM-033 mit sechs Fühlern, Hitzeschutzbox |
| Sollwert am Regler | 190 Grad |
| Beladung | Testgehänge mit sechs Stahlplatten 200 x 100 x 5 mm, sonst leer |
| Verweildauer | 30 Minuten ab Schließen der Tür |

## Ergebnis
| Fühler | Position im Ofen | Zeit bis 180 Grad am Objekt | höchste Temperatur | Zeit über 180 Grad |
| 1 | vorne oben links | 9 min | 193 Grad | 21 min |
| 2 | vorne unten rechts | 11 min | 189 Grad | 19 min |
| 3 | Mitte oben | 9 min | 194 Grad | 21 min |
| 4 | Mitte unten | 10 min | 191 Grad | 20 min |
| 5 | hinten oben rechts | 10 min | 190 Grad | 20 min |
| 6 | hinten unten links | 12 min | 186 Grad | 18 min |

Größter Unterschied zwischen den Fühlern: 8 Grad (zulässig laut interner Vorgabe 10 Grad).

## Bewertung
Die Verteilung ist in Ordnung. Gegenüber der Messung vom 26.03.2024 (hinten unten nur 171 Grad) hat die Einstellung der Umluftklappe durch den Hersteller am 08.04. das Problem behoben. Die Messung Nr. 1 vom 23.04. hatte hinten unten 185 Grad ergeben, der Wert ist also stabil.
Der kälteste Punkt bleibt hinten unten links. Dickwandige Teile werden weiterhin nicht in die hinterste Reihe gehängt, oder das Programm wird um fünf Minuten verlängert.

## Nächste Messung
Oktober 2024, dann mit voller Beladung (Geländerfelder), um den Einfluss der Masse zu sehen.

F. Wippel · gesehen: S. Zmugg, 11.07.2024
""", fusszeile=AM["fuss"])

dok(W + "mail_brightforge_starter_kit.txt", "txt", """From: Olivia Hartwell <o.hartwell@brightforge.example>
To: Juergen Feldhofer <einkauf@achleitner-metallbau.example>
Cc: Dominik Poelzl <d.poelzl@achleitner-metallbau.example>
Date: Tue, 15 Oct 2024 10:42
Subject: RE: PX125-24-0387 - consumables pricing and dross problem

Dear Juergen,

Thank you for your email and the photos. Good to hear that the machine is in daily use now.

1) Dross on the 10 mm connection plates
From the photos this is classic low-speed dross combined with a worn nozzle. Your operator was cutting 10 mm at 125 A with the 125 A set, at 1,400 mm/min. Please use the 85 A consumables for 10 mm and run at about 2,100 mm/min as per the cut chart. The 125 A set is meant for 15 mm and above. Also please re-run the torch height calibration after every nozzle change. Your service report shows it was skipped on 1 October.

2) Consumables pricing
We can offer you our annual consumables agreement. Prices are in EUR, ex works Sheffield, valid until 31 March 2025:

  BF-220-125E  Electrode 125 A      pack of 5    EUR  61.50
  BF-220-125N  Nozzle 125 A         pack of 5    EUR  48.00
  BF-220-085E  Electrode 85 A       pack of 5    EUR  57.00
  BF-220-085N  Nozzle 85 A          pack of 5    EUR  44.50
  BF-220-045E  Electrode 45 A       pack of 5    EUR  55.00
  BF-220-045N  Nozzle 45 A          pack of 5    EUR  42.00
  BF-220-125S  Shield 125 A         each         EUR  23.80
  BF-220-SR    Swirl ring           each         EUR  31.00
  BC-30        Coolant, 10 l can    each         EUR  39.00

With a commitment of EUR 2,500 per year you get 12 % off these prices and free shipping on orders above EUR 300. Delivery is normally five working days to Austria. Customs paperwork is included, as we ship from our EU warehouse in Rotterdam.

3) Spare torch
You asked about a spare machine torch MT-125. List price is EUR 1,180.00. Most customers of your size do not keep one. I would rather suggest a spare torch lead (EUR 640.00), because lead damage from hot parts is the more common failure.

4) 500-hour inspection
Your hour counter was at 61 arc hours on commissioning day plus four weeks, so I expect you will reach 500 hours around May or June next year. Please book six weeks in advance. Our technician Callum Reid will come again.

Please let me know if you would like me to draw up the agreement.

Kind regards
Olivia Hartwell
Customer Support Europe
Brightforge Tooling Ltd., Sheffield
+44 114 555 0142
""")

# ===========================================================================
# Scans: unsortierter Posteingang und Handyfotos
# ===========================================================================
MURTAL = absender("Stahlhandel Murtal GmbH", "Träger · Bleche · Rohre · Zuschnitt", "Muruferstraße 60, 8750 Judenau an der Mur",
                  "Tel. 03572 555 900 · versand@stahlhandel-murtal.example")
dok(S + "scan_0031.pdf", "scan", "\n".join(MURTAL["kopf"] + [""] + EMPF + [
    "", ">> Lieferschein Nr. LS-24-10482", ">> Datum: 02.02.2024", ">> Ihre Bestellung: B-2024-0118 vom 22.01.2024 (Hr. Feldhofer)",
    ">> Kommission: P-2024-015 Kernstock", ">> Tour 4, Lkw mit Kran, Fahrer: Hr. Moitzi", "",
    "# Lieferschein LS-24-10482", "",
    "| Pos. | Bezeichnung | Werkstoff | Stück | Länge mm | kg | Schmelze |",
    "| 1 | HEA 240 | S355J2 | 46 | 7.200 | 19.972 | 418733 |",
    "| 2 | IPE 400 | S355J2 | 14 | 12.100 | 11.231 | 520914 |",
    "| 3 | IPE 400 | S355J2 | 8 | 12.100 | 6.418 | 520921 |",
    "| 4 | HEB 200, Stützen Achse 1 | S355J2 | 6 | 6.400 | 2.354 | 417902 |",
    "| 5 | Rohr 139,7 x 5,0 warmgefertigt | S355J2H | 12 | 6.000 | 1.196 | 73355 |",
    "| 6 | Flachstahl 200 x 20 | S355J2 | 10 | 6.000 | 1.884 | 611408 |",
    "| 7 | Blech 15 x 1.500 x 3.000 | S355J2+N | 4 | | 2.120 | 48213 |",
    "| 8 | Blech 20 x 1.500 x 3.000 | S355J2+N | 2 | | 1.413 | 48377 |",
    "", ">> Gesamtgewicht: 46.588 kg", "",
    "Abnahmeprüfzeugnisse 3.1 nach EN 10204 zu allen Positionen folgen per Post, zu den Positionen 7 und 8 im englischen Original des Walzwerks.",
    "Position 2 und 3: zwei verschiedene Schmelzen, bitte getrennt lagern, die Stäbe der Schmelze 520921 sind stirnseitig weiß markiert.",
    "Rückstand: 4 Stück IPE 400 zu 12.100 mm folgen mit Tour am 06.02.2024.", "",
    "Ware in einwandfreiem Zustand übernommen:", "Datum 02.02.2024, 13:40 Uhr   Unterschrift: Wippel",
    "Vermerk des Empfängers: Pos. 1 ein Stab mit Transportdelle am Flansch (Foto gemacht), sonst in Ordnung."]),
    stempel=EING.format("02. Feb. 2024"), stempel_pos=(0.55, 0.9), fusszeile=MURTAL["fuss"] or "Stahlhandel Murtal GmbH · FN 918273 m · UID ATU91827364 · Es gelten unsere Liefer- und Zahlungsbedingungen", nn=True)

dok(S + "scan_0032.pdf", "scan", """
>> Baltica Steel Plate S.A.
>> Heavy Plate Mill · ul. Hutnicza 200, 80-999 Gdańsk, Poland
>> quality@baltica-plate.example

# INSPECTION CERTIFICATE 3.1

!! according to EN 10204:2004

>> Certificate No. BSP/24/018842
>> Date of issue: 17 January 2024

Purchaser: Stahlhandel Murtal GmbH, Austria · Purchaser order No. 4500118-PL
Product: Hot-rolled heavy plates, normalised rolled, edges trimmed
Steel grade: S355J2+N according to EN 10025-2:2019 · Tolerances: EN 10029 class A · Surface: EN 10163-2 class A, subclass 1
Marking: mill logo, heat number, plate number, grade, hard-stamped and stencilled in white paint

| Item | Heat No. | Plate No. | Dimensions mm | Pieces | Weight kg |
| 1 | 48213 | 48213-07 to -14 | 15 x 1500 x 3000 | 8 | 4,239 |
| 2 | 48377 | 48377-02 to -05 | 20 x 1500 x 3000 | 4 | 2,826 |

!! Chemical composition, ladle analysis, per cent by mass
| Heat No. | C | Si | Mn | P | S | Al | Cu | Cr | Ni | Nb | CEV |
| 48213 | 0.16 | 0.21 | 1.42 | 0.012 | 0.004 | 0.034 | 0.03 | 0.04 | 0.02 | 0.018 | 0.41 |
| 48377 | 0.17 | 0.24 | 1.46 | 0.011 | 0.003 | 0.038 | 0.02 | 0.03 | 0.02 | 0.021 | 0.43 |

!! Tensile test at room temperature, transverse
| Heat No. | Yield strength ReH MPa | Tensile strength Rm MPa | Elongation A5 % |
| 48213 | 412 | 548 | 27 |
| 48377 | 396 | 541 | 26 |
| Required | min. 355 (15 mm), min. 345 (20 mm) | 470 to 630 | min. 20 |

!! Charpy V-notch impact test, longitudinal, test temperature minus 20 °C
| Heat No. | Single values J | Average J | Required average J |
| 48213 | 168 / 151 / 160 | 160 | min. 27 |
| 48377 | 142 / 156 / 149 | 149 | min. 27 |

Ultrasonic testing: not ordered. Visual and dimensional inspection: without objection.

We hereby certify that the products listed above have been manufactured, sampled, tested and inspected in accordance with the order and the standards named, and that they comply with the requirements. This certificate was issued by the authorised inspection representative, who is independent of the manufacturing department. It was generated electronically and is valid without signature.

Authorised inspection representative: mgr inż. Tomasz Wielgosz, Quality Control Department
""", stempel=EING.format("09. Feb. 2024"), stempel_pos=(0.55, 0.9), nn=True)

RAUCH = [">> Messtechnik Rauch GmbH", ">> Kalibrierlabor für Länge, Drehmoment, Schichtdicke und elektrische Größen",
         ">> Messgasse 3, 8055 Graz · Tel. 0316 555 48 80 · labor@messtechnik-rauch.example"]


def _kalibrierschein(nr: str, gegenstand: str, hersteller: str, serie: str, pm: str, datum: str, verfahren: str,
                     kopf: str, werte: list[str], bewertung: str, naechste: str, bemerkung: str) -> str:
    z = list(RAUCH) + ["", "# Kalibrierschein", "", f">> Kalibrierschein Nr. {nr}", f">> Kalibrierdatum: {datum}", "",
                       "Auftraggeber: Achleitner Metallbau GmbH, Industriestraße 8, 8472 Sankt Veit am Forst",
                       f"Gegenstand: {gegenstand}", f"Hersteller und Type: {hersteller}", f"Seriennummer: {serie}",
                       f"Inventarnummer des Auftraggebers: {pm}", f"Kalibrierverfahren: {verfahren}",
                       "Umgebungsbedingungen: Temperatur 20,3 Grad, relative Luftfeuchte 46 %", "",
                       "!! Messergebnisse", kopf] + werte
    z += ["", f"!! Bewertung: {bewertung}", bemerkung, "",
          f"Empfohlene nächste Kalibrierung: {naechste}. Die Festlegung der Frist liegt beim Anwender.",
          "Die Messergebnisse sind auf nationale Normale rückgeführt. Die angegebene Messunsicherheit gilt für eine Überdeckungswahrscheinlichkeit von 95 %.",
          "Dieser Kalibrierschein darf nur vollständig und unverändert weitergegeben werden.", "",
          "Kalibriert von: Jakob Rauch jun.      Freigegeben: Dipl.-Ing. Edith Rauch", "Graz, " + datum]
    return "\n".join(z)


dok(S + "scan_0037.pdf", "scan", _kalibrierschein(
    "K-24-0412", "Messschieber mit Rundskala, Messbereich 0 bis 300 mm", "Präzisa W300", "B17-08812", "PM-012",
    "13.02.2024", "Vergleich mit Parallelendmaßen der Klasse 1 nach Hausverfahren L-03 in Anlehnung an DIN 862",
    "| Prüfmaß mm | Anzeige mm | Abweichung mm | zulässig mm |",
    ["| 0,00 | 0,00 | 0,00 | ± 0,05 |", "| 41,30 | 41,30 | 0,00 | ± 0,05 |", "| 131,40 | 131,42 | + 0,02 | ± 0,05 |",
     "| 243,50 | 243,52 | + 0,02 | ± 0,05 |", "| 300,00 | 300,03 | + 0,03 | ± 0,05 |",
     "| Innenmessung 50,00 | 50,02 | + 0,02 | ± 0,05 |", "| Tiefenmaß 100,00 | 100,01 | + 0,01 | ± 0,05 |"],
    "Das Messmittel hält die zulässigen Abweichungen ein.", "02/2026",
    "Messunsicherheit: 0,02 mm. Die Messflächen für Außenmessung zeigen leichte Gebrauchsspuren, Lichtspalt nicht sichtbar. Feststellschraube ersetzt."),
    stempel=EING.format("19. Feb. 2024"), stempel_pos=(0.56, 0.9), nn=True)

dok(S + "scan_0038.pdf", "scan", _kalibrierschein(
    "K-24-0655", "Drehmomentschlüssel, auslösend, Messbereich 60 bis 340 Nm, Antrieb 1/2 Zoll", "Torkmaster 340", "TM-66105", "PM-018",
    "06.03.2024", "EN ISO 6789-2, je fünf Auslösungen bei 20, 60 und 100 % des Messbereichs, Rechtslauf",
    "| eingestellt Nm | Mittelwert gemessen Nm | Abweichung % | zulässig % |",
    ["| 68 | 69,2 | + 1,8 | ± 4 |", "| 204 | 208,9 | + 2,4 | ± 4 |", "| 340 | 350,5 | + 3,1 | ± 4 |"],
    "Das Messmittel hält die zulässigen Abweichungen ein.", "03/2025",
    "Messunsicherheit: 1,0 %. Die Abweichung am oberen Ende des Messbereichs liegt nahe an der Grenze und hat gegenüber der Kalibrierung 2023 (+ 2,2 %) zugenommen. Bei der nächsten Kalibrierung ist eine Justierung zu erwarten. Der Schlüssel war bei der Anlieferung nicht entspannt (eingestellt auf 190 Nm). Bitte nach Gebrauch immer auf den kleinsten Wert zurückstellen."),
    stempel=EING.format("11. März 2024"), stempel_pos=(0.56, 0.9), nn=True)

dok(S + "scan_0044.pdf", "scan", _kalibrierschein(
    "K-24-1598", "Schichtdickenmessgerät mit Sonde für Stahl und Nichteisenmetalle, 0 bis 1500 Mikrometer", "Coatcheck F5", "CC-48830", "PM-031",
    "27.06.2024", "Vergleich mit zertifizierten Kalibrierfolien auf Nullplatte Stahl und Aluminium, Hausverfahren S-02, je zehn Messungen",
    "| Folie Mikrometer | Mittelwert Anzeige Mikrometer | Abweichung Mikrometer | zulässig Mikrometer |",
    ["| 0 (Nullplatte Stahl) | 0,4 | + 0,4 | ± 2,0 |", "| 49,6 | 51,0 | + 1,4 | ± 3,5 |", "| 98,7 | 101,9 | + 3,2 | ± 5,0 |",
     "| 251 | 256 | + 5 | ± 9,5 |", "| 502 | 512 | + 10 | ± 17 |", "| 98,7 auf Aluminium | 100,8 | + 2,1 | ± 5,0 |"],
    "Das Messmittel hält die zulässigen Abweichungen ein.", "06/2025",
    "Messunsicherheit: 1,5 Mikrometer zuzüglich 1 % vom Messwert. Das Gerät zeigt durchgehend geringfügig zu viel an. Sondenkabel am Knickschutz brüchig, Tausch empfohlen. Eilauftrag, Gerät am 26.06. persönlich überbracht."),
    stempel=EING.format("28. Juni 2024"), stempel_pos=(0.56, 0.9), nn=True)

dok(S + "scan_0045.pdf", "scan", _kalibrierschein(
    "K-24-0077", "Schweißstromquelle MAG mit Drahtvorschubkoffer, 30 bis 450 A", "Arcus Puls 450", "AP-450-3318", "PM-040",
    "16.01.2024", "Validierung nach EN IEC 60974-14 mit Lastwiderstand, Genauigkeitsklasse Standard, vor Ort beim Auftraggeber",
    "| Größe | eingestellt | gemessen | Abweichung | zulässig |",
    ["| Schweißstrom | 100 A | 101,2 A | + 1,2 % | ± 10 % |", "| Schweißstrom | 250 A | 253,1 A | + 1,2 % | ± 10 % |",
     "| Schweißstrom | 400 A | 406,5 A | + 1,6 % | ± 10 % |", "| Schweißspannung | 19,0 V | 19,3 V | + 1,6 % | ± 10 % |",
     "| Schweißspannung | 26,5 V | 26,8 V | + 1,1 % | ± 10 % |", "| Schweißspannung | 34,0 V | 34,6 V | + 1,8 % | ± 10 % |",
     "| Drahtvorschub | 5,0 m/min | 5,1 m/min | + 2,0 % | ± 10 % |", "| Drahtvorschub | 12,0 m/min | 12,3 m/min | + 2,5 % | ± 10 % |"],
    "Die Stromquelle erfüllt die Anforderungen der Genauigkeitsklasse Standard.", "01/2025",
    "Am selben Tag wurden auch die Stromquellen mit den Seriennummern AP-450-3319 und AT-300-1027 validiert (eigene Scheine K-24-0078 und K-24-0079). Massekabel der AP-450-3318 an der Klemme angeschmort, Tausch empfohlen."),
    guete="schlecht", nn=True)

INNUNG = [">> Landesinnung Metalltechnik Steiermark", ">> Fachvertretung der Schlosser, Schmiede und Metallbauer",
          ">> Körblergasse 300, 8010 Graz · metalltechnik@innung-stmk.example"]
dok(S + "scan_0048.pdf", "scan", "\n".join(INNUNG) + """

An alle Mitgliedsbetriebe

>> Graz, im April 2024

# Rundschreiben Nr. 3/2024

!! Neue Grenzwerte für Schweißrauch: Was Betriebe jetzt tun müssen

Sehr geehrte Mitglieder,

mit der Novelle der Grenzwerteverordnung gelten seit Jahresbeginn deutlich strengere Grenzwerte für einige Bestandteile des Schweißrauchs. Viele Betriebe haben uns gefragt, was das praktisch bedeutet. Die wichtigsten Punkte:

!! 1. Mangan
Der Grenzwert für Mangan und seine anorganischen Verbindungen wurde auf 0,05 mg/m³ in der alveolengängigen Fraktion und 0,2 mg/m³ in der einatembaren Fraktion gesenkt. Beim MAG-Schweißen von Baustahl mit Massivdraht wird dieser Wert ohne wirksame Absaugung an der Entstehungsstelle praktisch immer überschritten.

!! 2. Chrom(VI) und Nickel
Beim Schweißen hochlegierter Stähle, vor allem mit Stabelektroden und Fülldraht, entstehen krebserzeugende Chrom(VI)-Verbindungen. Hier gilt das Minimierungsgebot. Zusätzlich zur Absaugung sind in der Regel Gebläsehelme nötig.

!! 3. Messverpflichtung
Arbeitgeber müssen nachweisen, dass die Grenzwerte eingehalten werden. Wer keine Messung einer befugten Stelle vorweisen kann, die nicht älter als drei Jahre ist, sollte heuer messen lassen. Das Arbeitsinspektorat hat für 2024 und 2025 einen Schwerpunkt in Metallbetrieben angekündigt.

!! 4. Förderung
Für die Anschaffung von Absauganlagen, brennerintegrierter Absaugung und Gebläsehelmen gibt es über die Unfallversicherung eine Förderung von 25 % der Kosten, höchstens 7.500 EUR je Betrieb. Anträge sind vor der Bestellung zu stellen. Der Fördertopf für 2024 ist begrenzt.

!! 5. Sammelmessung der Innung
Die Landesinnung hat mit einer akkreditierten Messstelle einen Sondertarif vereinbart: 890 EUR netto je Betrieb für personenbezogene Messungen an zwei Schweißern über eine Schicht samt Bericht. Anmeldung bis 31. Mai 2024 im Innungsbüro.

Ein Merkblatt mit einer Checkliste für die Arbeitsplatzevaluierung liegt bei.

Mit freundlichen Grüßen
KommR Friedrich Zotter, Landesinnungsmeister
Mag. Daniela Hiebler, Geschäftsführerin
""", guete="schlecht", stempel=EING.format("22. April 2024"), stempel_pos=(0.55, 0.9), nn=True)

KAINZ = [">> Befestigungsprofi Kainz e.U.", ">> Verbindungstechnik für Stahl- und Metallbau",
         ">> Gewerbepark Ost 9, 8200 Weizberg · Fax 03172 555 419"]
dok(S + "scan_0051.pdf", "scan", "\n".join(KAINZ + [""] + EMPF) + """
z. H. Einkauf und Montageleitung

>> per Fax an 03453 555 40-99
>> Weizberg, 16.09.2024

# DRINGENDE SICHERHEITSINFORMATION

!! Rücknahme Schwerlastanker SLA-Z M12 x 110, galvanisch verzinkt, Charge 24-0718

Sehr geehrte Damen und Herren,

der Hersteller hat uns heute informiert, dass bei einer Charge der oben genannten Anker ein Fehler in der Wärmebehandlung der Spreizhülse aufgetreten ist. Bei Auszugsversuchen im Werk haben einzelne Stücke bereits bei rund 60 % der charakteristischen Last versagt. Die Hülse reißt dabei ohne Vorankündigung.

Betroffen ist ausschließlich die Charge 24-0718. Die Nummer ist auf dem Etikett der Schachtel und auf dem Bund der Hülse eingeprägt (letzte vier Stellen 0718).

Laut unseren Unterlagen haben Sie aus dieser Charge erhalten:
| Lieferschein | Datum | Menge |
| 24-3381 | 08.08.2024 | 200 Stück |
| 24-3610 | 27.08.2024 | 100 Stück |

!! Was Sie bitte sofort tun
1. Lagerbestand sperren und nicht mehr verwenden. Wir holen die Ware ab und schreiben sie gut.
2. Feststellen, wo Anker aus dieser Charge bereits gesetzt wurden.
3. Bereits gesetzte Anker in tragenden oder absturzsichernden Befestigungen (Geländer, Stiegen, Vordächer) sind zu ersetzen oder durch zusätzliche Befestigungen zu entlasten. Ein Probebelasten allein genügt laut Hersteller nicht.
4. Beiliegendes Antwortblatt bis 23.09.2024 an uns zurückfaxen, auch wenn nichts mehr lagernd ist.

Der Hersteller übernimmt die Kosten für das Ersatzmaterial und einen pauschalen Montageaufwand von 9,50 EUR je getauschtem Anker. Darüber hinausgehende Kosten bitte mit Nachweis bei uns einreichen.

Ersatz aus der einwandfreien Charge 24-0902 ist lagernd und kann morgen zugestellt werden.

Wir bedauern die Unannehmlichkeiten sehr.

Mit freundlichen Grüßen
Herbert Kainz
""", guete="fax", nn=True)

dok(S + "scan_0057.pdf", "scan", """
>> Brightforge Tooling Ltd.
>> Carbrook Works, 41 Foundry Lane, Sheffield S9 9ZZ, United Kingdom
>> service@brightforge.example

# Field Service Report

>> Report No. FSR-24-2291
>> Visit dates: 24 and 25 September 2024

Customer: Achleitner Metallbau GmbH, Industriestrasse 8, 8472 Sankt Veit am Forst, Austria
Machine: PX125 CNC plasma cutting system, serial No. PX125-24-0387, power source BF-125
Type of visit: Installation check, commissioning and operator training
Technician: Callum Reid · Customer contact: Dominik Poelzl

!! Work carried out
Day 1: Checked levelling of table (within 0.5 mm over 3 m). Connected power source, torch lead and gas console. Filled coolant, bled pump. Checked mains supply 63 A and phase rotation. Measured earth rod resistance: 14 ohms, acceptable. Connected extraction interlock to the customer's fan contactor. Updated control firmware to version 4.2.1. Referenced axes, checked squareness of gantry (diagonal difference 0.3 mm).
Day 2: Test cuts in mild steel 6, 10, 15 and 20 mm with air. Cut quality good after adjusting kerf values. Measured test square 100 mm: 100.1 x 99.9 mm. Set up transfer folder for NC programs with customer IT. Trained two operators (Mr Kowald, Mr Jovanovic) and one programmer (Mr Poelzl), six hours in total: start-up, consumables, cut charts, height control, error codes, daily and weekly maintenance.

!! Readings at handover
Arc hours: 3.2 · Pierce count: 418 · Air pressure at machine while flowing: 6.9 bar · Coolant conductivity: 4 microsiemens per centimetre

!! Open items
1. Compressed air is too moist. Dew point measured at the machine was plus 3 °C, required is minus 20 °C or lower. Water was found in the second filter bowl after four hours. The customer must install a dryer of suitable size before the machine goes into regular production. Until then consumable life will be short and warranty claims for the torch cannot be accepted.
2. The extraction volume at the table is at the lower limit, because the existing filter unit also serves the welding bays. Customer to check with the filter supplier.
3. Two slats were bent by the forklift during unloading. Replacement slats will be sent free of charge.
4. The nitrogen line for stainless steel is not yet installed. Cutting of stainless steel was therefore not tested or trained.

!! Acceptance
The machine was handed over in working order with the open items listed above. The warranty period starts on 25 September 2024.

Signed for Brightforge: C. Reid          Signed for the customer: D. Pölzl, E. Hodžić
""", stempel=EING.format("27. Sep. 2024"), stempel_pos=(0.56, 0.9), nn=True)

SOMMERAUER = [">> Drucklufttechnik Sommerauer GmbH", ">> Kompressoren · Aufbereitung · Leitungsbau",
              ">> Ziegeleiweg 12, 8430 Kaindorf an der Lassnitz · Tel. 03452 555 77"]
dok(S + "scan_0060.pdf", "scan", "\n".join(SOMMERAUER) + """

# Wartungsbericht Nr. 24-0519

>> Datum: 14.05.2024 · Monteur: Günther Strohmaier
Kunde: Achleitner Metallbau GmbH, Industriestraße 8 und Bahnhofstraße 31, Sankt Veit am Forst

!! Anlage 1: Schraubenkompressor Aerostar SK 15, Baujahr 2016, Industriestraße
Betriebsstunden gesamt 21.480, davon unter Last 13.910. Enddruck 10 bar.
| Arbeit | erledigt | Anmerkung |
| Öl und Ölfilter gewechselt | ja | 9 Liter |
| Ölabscheiderpatrone gewechselt | ja | Differenzdruck war 0,9 bar, überfällig |
| Ansaugfilter gewechselt | ja | stark verschmutzt, Schleifstaub |
| Keilriemen geprüft und nachgespannt | ja | Risse an der Innenseite, Tausch beim nächsten Termin nötig |
| Kühler ausgeblasen | ja | |
| Sicherheitsventil geprüft | ja | spricht bei 11,2 bar an |
| Kondensatableiter Behälter | nein | elektronischer Ableiter defekt, schaltet nicht. Vorläufig auf Handablass gestellt. Ersatzteil bestellt. |
| Kältetrockner geprüft | ja | Drucktaupunkt plus 9 Grad statt plus 3 Grad, Verflüssiger verschmutzt, gereinigt, danach plus 5 Grad |

!! Anlage 2: Kolbenkompressor Aerostar K 750, Baujahr 2008, Bahnhofstraße
Öl gewechselt, Ansaugfilter gewechselt, Ventilplatte geprüft. Der Behälter (270 Liter) zeigt außen am Boden Rostnarben. Die wiederkehrende Druckbehälterprüfung ist laut Prüfbuch seit 2022 abgelaufen. Bitte umgehend veranlassen.

!! Feststellungen und Empfehlungen
1. Der Kältetrockner in der Industriestraße ist für die heutige Liefermenge zu klein und über zehn Jahre alt. Für Lackier- und Schneidluft reicht die Luftqualität nicht. Angebot für einen neuen Trockner folgt.
2. Leckagemessung über Mittag bei stehender Fertigung: Der Kompressor läuft 11 Minuten je Stunde unter Last. Das entspricht einem Verlust von rund 18 % der Liefermenge. Wir empfehlen eine Ortung mit Ultraschall.
3. Der Kompressorraum ist zu warm (34 Grad bei 22 Grad Außentemperatur). Die Abluftöffnung ist mit Regalen verstellt.
4. Der defekte Kondensatableiter muss bis zum Einbau des Ersatzteils täglich von Hand betätigt werden, sonst gelangt Wasser ins Netz.

Arbeitszeit 5,5 Stunden, Anfahrt 48 km. Verrechnung laut Wartungsvereinbarung.

Unterschrift Monteur: Strohmaier          Unterschrift Kunde: Wippel
""", guete="schlecht", nn=True)

HEBETECHNIK = [">> Prüfzentrum Hebetechnik Süd GmbH", ">> Wiederkehrende Prüfungen von Kranen, Hebezeugen und Toren",
               ">> Puchstraße 410, 8020 Graz · Tel. 0316 555 27 14"]
dok(S + "Posteingang/Pruefbefund_Krane_2024.pdf", "scan", "\n".join(HEBETECHNIK) + """

# Prüfbefund über die wiederkehrende Prüfung von Kranen

>> Befund Nr. HT-24-0733 · Prüftag: 18.04.2024
Betreiber: Achleitner Metallbau GmbH, Industriestraße 8, 8472 Sankt Veit am Forst
Prüfer: Ing. Roland Maierhofer (Sachkundiger)

!! Kran 1: Einträger-Laufkran 5 t, Krantec ELK 5, Baujahr 2003, Fabrik-Nr. 03-1147, Halle 1
| Prüfpunkt | Befund |
| Kranbahn und Schienen | in Ordnung, Puffer vollzählig |
| Kranbrücke, Schweißnähte, Verschraubungen | in Ordnung |
| Laufkatze und Fahrwerk | Spurkranz eines Laufrads einseitig abgenutzt, beobachten |
| Hubwerk, Bremse | Bremsweg in Ordnung, Belagstärke 60 % |
| Tragseil | 2 Drahtbrüche auf 30 Seildurchmesser, zulässig, Ablegereife noch nicht erreicht |
| Lasthaken | Maulweite im Toleranzbereich, Hakensicherung leichtgängig |
| Endschalter Heben, Katzfahrt, Kranfahrt | funktionieren |
| Überlastsicherung | spricht bei 5,4 t an |
| Funksteuerung | Gehäuse gesprungen, Dichtheit nicht mehr gegeben, tauschen |
Ergebnis Kran 1: Weiterbetrieb zulässig. Mangel Funksteuerung bis 31.07.2024 beheben.

!! Kran 2: Zweiträger-Laufkran 8 t, Krantec ZLK 8, Baujahr 2012, Fabrik-Nr. 12-0398, Halle 2
| Prüfpunkt | Befund |
| Kranbahn und Schienen | Schienenstoß Achse C mit Höhenversatz 2 mm, schleifen |
| Kranbrücke, Schweißnähte, Verschraubungen | in Ordnung |
| Laufkatze und Fahrwerk | in Ordnung |
| Hubwerk, Bremse | Bremsbelag Hubwerk auf 40 % abgenutzt, Tausch bis zur nächsten Prüfung, spätestens Oktober 2024 |
| Tragseil | keine Drahtbrüche, geschmiert |
| Lasthaken | in Ordnung |
| Endschalter | Hubendschalter oben schaltet spät, nachgestellt |
| Überlastsicherung | spricht bei 8,7 t an |
| Funksteuerung | in Ordnung |
Ergebnis Kran 2: Weiterbetrieb zulässig. Bremsbelag vormerken.

Die Prüfplaketten wurden an beiden Kranen angebracht (nächste Prüfung 04/2025). Die Eintragungen in die Prüfbücher sind erfolgt. Anschlagmittel waren nicht Gegenstand dieser Prüfung.

Graz, 19.04.2024 · Ing. R. Maierhofer
""", stempel=EING.format("24. April 2024"), stempel_pos=(0.56, 0.9))

dok(S + "Handy/IMG_2304.jpg", "foto", """
!! TELEFONNOTIZ

für: Elvir          von: Roswitha
Tag: Do 24.10.2024, 10:20

Angerufen hat: HBI Lenz, Kommandant FF St. Veit
Tel. 0664 555 12 22

Er möchte mit seiner Mannschaft (ca. 14 Leute) zur Begehung kommen, die du ihm im Frühjahr angeboten hast.

Vorschlag: Samstag 9.11. um 14 Uhr, beide Standorte, zuerst Industriestraße, dann Bahnhofstraße. Dauer ca. 2 Std.

Er will sehen: Gaslager, Acetylen in den Hallen, Pulverofen, PV-Schalter am Dach, Löschwasser beim Bach.

Bitte Lageplan mit Flaschenstandorten herrichten (er hat noch den alten von 2021).

RÜCKRUF bis Mo 28.10. erbeten!

PS: Jause danach? Chef fragen.
""", nn=True)

VERZINK = [">> Verzinkerei Obersteier GmbH", ">> Feuerverzinken nach EN ISO 1461 · Duplex", ">> Werkstraße 2, 8700 Leobenau · Tel. 03842 555 250"]
dok(S + "Handy/IMG_2311.jpg", "foto", "\n".join(VERZINK) + """

!! WIEGESCHEIN / LIEFERSCHEIN Nr. 24-06173
Datum: 21.03.2024   Kunde: Achleitner Metallbau, St. Veit a. F.
Kommission: P-2024-007 Sonnleiten Haus 1, Balkonkonsolen

| Bezeichnung | Stück | kg schwarz | kg verzinkt |
| Konsolen Typ A | 48 | 1.392 | 1.476 |
| Konsolen Typ B | 24 | 912 | 964 |
| Ankerplatten | 72 | 331 | 352 |
| Kleinteile Korb | 1 | 58 | 63 |

Summe verzinkt: 2.855 kg
Zinkannahme: 6,0 %

Vermerk: 3 Konsolen Typ A ohne Entlüftungsbohrung angeliefert, von uns gebohrt (Regie 0,5 Std.)

Übernommen: Hasler, 21.3., 15:10
""", pt=12.0, nn=True)

dok(S + "Handy/IMG_2317.png", "foto", """
>> Altmetall Sommer GmbH
>> Schrottplatz und Containerdienst, Murfeld
>> Tel. 03453 555 904

!! WIEGESCHEIN Nr. 118-2024-3306
Datum: 12.07.2024, 09:48 Uhr
Lieferant: Achleitner Metallbau GmbH
Abholung mit Abrollkipper, Fahrer Zach

| Sorte | Brutto kg | Tara kg | Netto kg | EUR je t |
| Stahlschrott Sorte 1 (blauer Container) | 19.840 | 12.620 | 7.220 | 265,00 |
| Edelstahl V2A/V4A gemischt | 13.110 | 12.620 | 490 | 1.180,00 |
| Aluminium Profile, sauber | 12.905 | 12.620 | 285 | 1.420,00 |

Gutschrift folgt per Post.
Abzug: Stahlschrott enthielt ca. 150 kg verzinktes Material, als Sorte 1 belassen (Kulanz).

Waage geeicht bis 12/2025
""", pt=12.0, nn=True)

dok(S + "scan_0063.pdf", "scan", "\n".join(INNUNG) + """

Bezirksvertrauensmann Murfeld: Ing. Josef Krenn, Krenn Stahl- und Portalbau

>> Murfeld, 23.09.2024

# Einladung zum Herbststammtisch der Metalltechniker im Bezirk Murfeld

Liebe Berufskollegen, liebe Meisterinnen und Meister,

ich lade euch herzlich zu unserem Herbststammtisch ein:

!! Donnerstag, 17. Oktober 2024, 18:30 Uhr
!! Gasthof Kirchenwirt, Hauptplatz 5, Murfeld (Extrazimmer)

Programm:
1. Begrüßung und Bericht aus der Landesinnung (Neuwahl des Ausschusses im Frühjahr 2025)
2. Lehrlingssituation im Bezirk: Heuer haben nur elf junge Leute eine Lehre in Metalltechnik begonnen, vor fünf Jahren waren es 24. Was können wir gemeinsam tun? Vorschlag: gemeinsamer Auftritt bei der Berufsmesse in der Stadthalle am 21. und 22. November, Standkosten 380 EUR je Betrieb.
3. Kurzvortrag von Dipl.-Ing. Ursula Gaisch (Ziviltechnikerin): Was sich mit der neuen Fassung der EN 1090-2 für kleine Betriebe ändert, etwa 30 Minuten mit Fragen
4. Gemeinsame Bestellung von Kalibrierungen: Messtechnik Rauch bietet ab zehn teilnehmenden Betrieben eine Abholtour mit 15 % Nachlass an.
5. Allfälliges, gemütlicher Ausklang

Für das Essen sorgt jeder selbst, die Getränke der ersten Runde übernimmt die Innung.

Damit der Wirt planen kann, bitte ich um Anmeldung bis 10. Oktober unter 0664 555 73 01 oder per Mail an krenn@krenn-portalbau.example.

Mit kollegialen Grüßen
Josef Krenn
""", stempel=EING.format("26. Sep. 2024"), stempel_pos=(0.56, 0.88), nn=True)

dok(S + "scan_0066.pdf", "scan", "\n".join(VERZINK + [""] + EMPF) + """

>> Leobenau, 01.03.2024

# Werksbescheinigung 2.1 und Prüfbericht Schichtdicke

!! Feuerverzinkung nach EN ISO 1461

| Angabe | Inhalt |
| Unser Auftrag | 24-04410 |
| Ihre Kommission | P-2024-015 Kernstock, Stützen HEA 240 und HEB 200 |
| Stückzahl, Gewicht verzinkt | 52 Stück, 23.611 kg |
| Verzinkt am | 27. und 28.02.2024, Kessel 2 |
| Zinkbadtemperatur | 449 Grad |
| Nachbehandlung | keine Passivierung (laut Bestellung, spätere Beschichtung) |

!! Schichtdickenmessung nach EN ISO 2178, magnetisches Verfahren
Geprüft wurden 3 Stützen als Stichprobe, je 5 Referenzflächen mit je 5 Einzelmessungen.
| Stütze | kleinster Mittelwert einer Referenzfläche | Mittelwert des Stücks | gefordert örtlich / mittel |
| Pos. 102 | 96 Mikrometer | 118 Mikrometer | 70 / 85 Mikrometer |
| Pos. 117 | 101 Mikrometer | 124 Mikrometer | 70 / 85 Mikrometer |
| Pos. 139 | 93 Mikrometer | 112 Mikrometer | 70 / 85 Mikrometer |

Die Anforderungen der EN ISO 1461 für Stahlteile über 6 mm Dicke sind erfüllt.

!! Anmerkungen
An 4 Stützen wurden Fehlstellen an den Anhängepunkten mit Zinkstaubfarbe ausgebessert (jeweils unter 10 cm², zulässig).
Die Stützen Pos. 131 bis 134 zeigen im Bereich der Fußplatte eine graue, raue Oberfläche. Ursache ist der Siliziumgehalt des Stahls, kein Mangel im Sinne der Norm.
Die verspätete Auslieferung bitten wir zu entschuldigen. Grund war die behördlich vorgeschriebene Revision von Kessel 2 in KW 8.

Verzinkerei Obersteier GmbH
Qualitätsstelle, i. A. Marlies Köberl
""", guete="fax", nn=True)

PONGRATZ = [">> Elektro Pongratz GmbH", ">> Installationen · Anlagenprüfung · Photovoltaik", ">> Grazer Straße 44, 8470 Murfeld · Tel. 03453 555 366"]
dok(S + "scan_0069.pdf", "scan", "\n".join(PONGRATZ) + """

# Prüfprotokoll ortsveränderliche elektrische Betriebsmittel

>> Protokoll Nr. EP-24-0288 · Prüftage: 15. und 16.01.2024
Auftraggeber: Achleitner Metallbau GmbH, beide Standorte und drei Montagefahrzeuge
Prüfer: Lukas Pongratz, Elektrotechniker · Prüfgerät: Safetytest 3 Nr. 20118, kalibriert bis 08/2024
Prüfumfang: Sichtprüfung, Schutzleiterwiderstand, Isolationswiderstand, Ableitstrom, Funktionsprüfung

!! Zusammenfassung
| Standort | geprüft | bestanden | nicht bestanden |
| Halle 1 | 58 | 55 | 3 |
| Halle 2 | 41 | 40 | 1 |
| Büro | 37 | 37 | 0 |
| Bahnhofstraße | 22 | 21 | 1 |
| Montagebusse (3) | 46 | 42 | 4 |
| Summe | 204 | 195 | 9 |

!! Nicht bestandene Geräte
| Inv.-Nr. | Gerät | Standort | Mangel | Maßnahme |
| W-017 | Winkelschleifer 230 mm | Halle 1 | Anschlussleitung an der Einführung gequetscht, Isolation offen | repariert, Nachprüfung bestanden |
| W-044 | Kabeltrommel 40 m | Halle 1 | Schutzleiterwiderstand 1,4 Ohm | ausgeschieden |
| W-052 | Magnetbohrmaschine | Halle 1 | Ableitstrom 4,8 mA | zum Kundendienst |
| W-103 | Handlampe | Halle 2 | Schutzglas fehlt | ausgeschieden |
| B-009 | Industriesauger Pulverkabine | Bahnhofstraße | Stecker ohne Zugentlastung | repariert, Nachprüfung bestanden |
| M-112 | Kabeltrommel 25 m | Bus 1 | Steckdoseneinsatz gebrochen | ausgeschieden |
| M-118 | Bohrhammer | Bus 2 | Gehäuse gesprungen | ausgeschieden |
| M-131 | Verlängerung 10 m | Bus 2 | Leitung mehrfach geflickt | ausgeschieden |
| M-140 | Baustrahler LED | Bus 3 | Schutzleiterverbindung unterbrochen | repariert, Nachprüfung bestanden |

Alle bestandenen Geräte tragen die grüne Plakette 01/2025, Baustellengeräte die gelbe Plakette 07/2024 (halbjährliche Prüfung).
Hinweis: In den Spinden der Garderobe wurden sechs private Ladegeräte und ein Heizlüfter ohne Plakette vorgefunden. Diese wurden nicht geprüft.
Die Geräteliste mit allen Messwerten wurde als Datei an Frau Zmugg übermittelt.

Murfeld, 17.01.2024 · L. Pongratz
""", stempel=EING.format("22. Jän. 2024"), stempel_pos=(0.56, 0.9), nn=True)

HIRSCHMUGL = [">> Schweißtechnik Hirschmugl KG", ">> Technische Gase · Schweißzusätze · Geräteverleih",
              ">> Industriezeile 5, 8472 Sankt Veit am Forst · Tel. 03453 555 190"]
dok(S + "scan_0072.pdf", "scan", "\n".join(HIRSCHMUGL + [""] + EMPF) + """

>> Lieferschein Nr. G-24-07715
>> Datum: 05.09.2024 · Kundennummer 10233 · Tour Donnerstag

# Lieferschein Gase und Zusatzwerkstoffe

| Artikel | Bezeichnung | geliefert | Leergut retour |
| 4410 | Mischgas M21, Bündel 12 x 50 l | 1 | 1 |
| 4402 | Mischgas M21, Flasche 50 l | 6 | 5 |
| 4120 | Argon 4.6, Flasche 50 l | 3 | 3 |
| 4135 | Formiergas 95/5, Flasche 50 l | 1 | 0 |
| 4601 | Sauerstoff, Flasche 50 l | 4 | 4 |
| 4650 | Acetylen, Flasche 40 l | 2 | 3 |
| 4190 | Stickstoff 5.0, Bündel 12 x 50 l (neu, für Plasmaanlage) | 1 | 0 |
| 7213 | Massivdraht G3Si1, 1,2 mm, Korbspule 18 kg, Charge 2407-1193 | 20 | |
| 7340 | Fülldraht T 46 4 P M 1, 1,2 mm, Spule 16 kg, Charge F-88214 | 4 | |
| 7702 | WIG-Stab W 19 12 3 L, 2,4 mm, Paket 5 kg, Charge W-30177 | 2 | |

Flaschenstand nach dieser Lieferung laut unserem Konto: 31 Flaschen und 3 Bündel in Miete.
Hinweis des Fahrers: Eine Acetylenflasche (Nr. 55-20871) mit beschädigtem Ventilschutz zurückgenommen, bitte Flaschen nur mit Kappe transportieren.
Die Werkszeugnisse 2.2 zu den Chargen der Zusatzwerkstoffe liegen bei.

Übernommen: Reinisch, 05.09.2024
""", stempel=EING.format("05. Sep. 2024"), stempel_pos=(0.56, 0.9), nn=True)

dok(S + "Handy/IMG_2330.jpg", "foto", """
!! ZETTEL AN DER BOHRANLAGE   (Mi 11.9., 6:50)

ACHTUNG - NICHT IN BETRIEB NEHMEN!

Längenmessung zählt falsch:
Träger Pos. 318 sollte 5.840 sein,
gemessen 5.852 !!
Zweiter Versuch: 5.847

Schon 3 Stück IPE 270 verschnitten
(liegen markiert beim Restelager)

Hersteller ist verständigt, Techniker
kommt morgen Do vormittag.

Bis dahin: Sägen auf der Bandsäge,
Löcher anreißen + Magnetbohrer.
Pos. 318 - 331 haben Vorrang (Kernstock
Vordach, Verzinkerei holt Freitag!)

Stefan K.

PS: Dominik sagt, NC-Daten sind in Ordnung,
liegt an der Maschine.
""", nn=True)

# ===========================================================================
# Fragen: (Frage, Pfad relativ zum Korpus, Art)
# ===========================================================================
FRAGEN = [
    # wortgleich
    ("Schlüsselverzeichnis Generalhauptschlüssel Reserve Tresor", O + "Mappe3.xlsx", "wortgleich"),
    ("Fehlersammelliste Einfahrtstor Verzug nach dem Verzinken", Q + "Mappe2.xlsx", "wortgleich"),
    ("Managementbewertung 2023 Reklamationen nach Art Oberfläche und Beschichtung", Q + "Managementbewertung_2023.pptx", "wortgleich"),
    ("Lizenzen Wartungsvertrag FerroPlan Kündigungsfrist Kosten pro Jahr", IT + "Softwarelizenzen.xlsx", "wortgleich"),
    ("Rundschreiben Landesinnung Grenzwert Mangan Schweißrauch Messverpflichtung", S + "scan_0048.pdf", "wortgleich"),
    ("Prüfprotokoll ortsveränderliche elektrische Betriebsmittel nicht bestanden Kabeltrommel", S + "scan_0069.pdf", "wortgleich"),
    # umschrieben
    ("Hebt in den Ferien im August jemand das Telefon ab?", O + "Betriebsurlaub_und_Schliesstage_2024.docx", "umschrieben"),
    ("Darf man beim Lackieren das Handy dabeihaben?", O + "Hausordnung_Standort_Bahnhofstrasse.docx", "umschrieben"),
    ("Wie logge ich mich am Abend vom Wohnzimmer aus ein?", IT + "Anleitung_Fernzugang.docx", "umschrieben"),
    ("Wie oft brauche ich ein neues Passwort?", IT + "Kennwortregeln_2024.docx", "umschrieben"),
    ("Wie teuer kam uns die EDV-Panne im Hochsommer?", IT + "Stoerungsbericht_Server_2024-08.pdf", "umschrieben"),
    ("Wo ist das scharfe Zeug zum Putzen von Niro-Nähten weggesperrt?", W + "Gefahrstoffverzeichnis.xlsx", "umschrieben"),
    ("Welche Dübel müssen wir aus dem Regal nehmen, weil sie brechen können?", S + "scan_0051.pdf", "umschrieben"),
    ("Was hat der Servicemann bei der Pressluft bemängelt?", S + "scan_0060.pdf", "umschrieben"),
    ("Wann schaut die Feuerwehr bei uns vorbei?", S + "Handy/IMG_2304.jpg", "umschrieben"),
    ("Wann ist das nächste Wirtshaustreffen mit der Konkurrenz aus der Gegend?", S + "scan_0063.pdf", "umschrieben"),
    # nummer
    ("Gutachten S-2024-01105", BG + "scan_0102.pdf", "nummer"),
    ("9606-24-0263", SP + "scan_0053.pdf", "nummer"),
    ("Lieferschein LS-24-10482", S + "scan_0031.pdf", "nummer"),
    ("CA-24-03318", Q + "Audit/Auditbericht_Ueberwachung_2024.pdf", "nummer"),
    # tippfehler
    ("kalibrirschein schichtdickenmesgerät coatchek", S + "scan_0044.pdf", "tippfehler"),
    ("prufbefund kran 8t bremsbelag hubwrk", S + "Posteingang/Pruefbefund_Krane_2024.pdf", "tippfehler"),
    ("wartungspln maschienen bandsage kompresor", W + "Maschinenliste_Wartungsplan.xlsx", "tippfehler"),
    ("werksbeschein. verzinkerei schichtdike stutzen kernstok", S + "scan_0066.pdf", "tippfehler"),
    # serie
    ("In welcher Werkstattbesprechung wurde der frühere Arbeitsbeginn wegen der Hitze beschlossen?", BESP + "Werkstattbesprechung_KW23_2024.pdf", "serie"),
    ("Protokoll der Werkstattbesprechung nach dem Beinahe-Unfall mit der eingerissenen Rundschlinge", BESP + "Werkstattbesprechung_KW19_2024.docx", "serie"),
    ("Bei welcher Werkstattbesprechung wurde festgelegt, dass Werkzeug für Edelstahl rot markiert wird?", BESP + "Werkstattbesprechung_KW27_2024.docx", "serie"),
    ("Bis wann gilt die Schweißerprüfung vom Kowald?", SP + "Pruefbescheinigung_Kowald_135_Kehlnaht.pdf", "serie"),
    ("Welcher Schweißer hat die Prüfung für Elektrodenschweißen in Überkopfposition?", SP + "scan_0052.pdf", "serie"),
    ("Arbeitsanweisung: wie groß müssen die Entlüftungslöcher in Hohlprofilen fürs Verzinken sein?", AA + "neu (2).docx", "serie"),
    ("Kalibrierschein vom Drehmomentschlüssel bis 340 Nm", S + "scan_0038.pdf", "serie"),
    ("57a Gutachten Kastenwagen September 2024 ohne Mängel", BG + "scan_0103.pdf", "serie"),
    # lang
    ("Wie heiß darf man einen krummen Träger mit dem Brenner machen?", Q + "QM-Handbuch_Rev7.pdf", "lang"),
    ("Wie kriegen wir die Rolltore auf, wenn kein Saft mehr da ist?", O + "Brandschutzordnung_Notfallplan_2024.pdf", "lang"),
    ("Bis wann wollen die Gutachter unsere Rückmeldung zu ihren zwei Beanstandungen?", Q + "Audit/Auditbericht_Ueberwachung_2024.pdf", "lang"),
    ("Kann ich meinen alten Laptop für daheim haben, wenn er ersetzt wird?", IT + "IT-Betriebshandbuch.pdf", "lang"),
    ("Wer muss blechen, wenn mich ein Radar erwischt?", F + "Fuhrparkordnung_2023.pdf", "lang"),
    # fremdsprache
    ("Wie oft muss bei der Plasmaschneidanlage das Kühlmittel vom Brenner gewechselt werden?", W + "Handbuecher/PX125_Operating_Manual.pdf", "fremdsprache"),
    ("Abnahmeprüfzeugnis vom polnischen Walzwerk für die Bleche 20 mm, Kerbschlagwerte", S + "scan_0032.pdf", "fremdsprache"),
    ("Welche offenen Punkte hat der englische Techniker bei der Inbetriebnahme der Plasmaanlage notiert?", S + "scan_0057.pdf", "fremdsprache"),
]
