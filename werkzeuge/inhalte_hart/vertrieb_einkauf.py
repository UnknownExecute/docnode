"""Vertrieb und Einkauf: Kleinkunden, Lieferanten, Bestellwesen, Marketing.

Ordner im Korpus: ``Kunden/``, ``Lieferanten/``, ``Einkauf/``, ``Marketing/``.
Rechnungen gehören in den Bereich Buchhaltung und kommen hier nicht vor.
Serien: Kleinkundenangebote (AN-2024-…), Reklamationsberichte (REK-2024-…),
Quartalspreislisten des Stahlhandels, Bestellungen beim Stahlhandel (BE-2024-…),
Kundeninformation „Achleitner aktuell“.
"""
from .basis import AM, EMPF, FUSS_AM, KOPF_AM, absender, brief, dok, eur, rechnung

K = "Kunden/"
L = "Lieferanten/"
E = "Einkauf/"
M = "Marketing/"

# --- Lieferanten ------------------------------------------------------------
MURTAL = absender(
    "Stahlhandel Murtal GmbH", "Träger · Bleche · Rohre · Zuschnitt", "Werksgasse 12, 8741 Mürzfelden",
    "Tel. 03577 555 210 · verkauf@stahlhandel-murtal.example",
    fuss="Stahlhandel Murtal GmbH · FN 918273 m · UID ATU91827364 · IBAN AT51 9999 1200 0033 7710 · Es gelten unsere Verkaufs- und Lieferbedingungen")
MURTAL_ANSCHRIFT = ["Stahlhandel Murtal GmbH", "Verkauf Innendienst, Herrn Reinhard Stocker", "Werksgasse 12", "8741 Mürzfelden"]
VERZINK = absender(
    "Verzinkerei Obersteier GmbH", "Feuerverzinken · Duplex · Logistik", "Zinkstraße 2, 8790 Teichwiesen",
    "Tel. 03842 555 730 · auftrag@verzinkerei-obersteier.example",
    fuss="Verzinkerei Obersteier GmbH · FN 827364 v · UID ATU82736455 · IBAN AT73 9999 2400 0061 0092")
HIRSCHMUGL = absender(
    "Schweißtechnik Hirschmugl KG", "Technische Gase · Schweißgeräte · Zusatzwerkstoffe", "Grazer Straße 118, 8430 Lannbach",
    "Tel. 03452 555 66 · office@hirschmugl-schweisstechnik.example",
    fuss="Schweißtechnik Hirschmugl KG · FN 736455 h · UID ATU73645546 · IBAN AT19 9999 3600 0015 8804")
KAINZ = absender(
    "Befestigungsprofi Kainz e.U.", "Schrauben · Dübel · Ankertechnik", "Gewerbepark Süd 5, 8472 Sankt Veit am Forst",
    "Tel. 03453 555 918 · bestellung@befestigungsprofi-kainz.example",
    fuss="Befestigungsprofi Kainz e.U. · Inh. Wolfgang Kainz · UID ATU64554637 · IBAN AT40 9999 4800 0027 3391")
LACKNER = absender(
    "Glas Lackner GmbH", "Isolierglas · Sicherheitsglas · Glasbau", "Glaserweg 9, 8480 Kirchfeld ob Murfeld",
    "Tel. 03476 555 302 · technik@glas-lackner.example",
    fuss="Glas Lackner GmbH · FN 645546 g · UID ATU55463728 · IBAN AT86 9999 6000 0048 1175")
LACKWERK = absender(
    "Lackwerk Südsteiermark GmbH", "Pulverlacke · Nasslacke · Vorbehandlung", "Chemiepark 4, 8431 Oberlamm",
    "Tel. 03452 555 4410 · anwendungstechnik@lackwerk-suedsteiermark.example",
    fuss="Lackwerk Südsteiermark GmbH · FN 554637 l · UID ATU46372819 · IBAN AT27 9999 7200 0090 5526")
BRIGHTFORGE = absender(
    "Brightforge Tooling Ltd.", "Sawing · Drilling · Forming", "Unit 7, Carbrook Works, Sheffield S9 2XX, United Kingdom",
    "Phone +44 114 555 0142 · export@brightforge-tooling.example",
    fuss="Brightforge Tooling Ltd. · Registered in England No. 09995550 · VAT GB 999 5550 14 · IBAN GB29 9999 6016 1331 9268 19")
HOEDL = absender(
    "Kranverleih Hödl GmbH", "Mobilkrane · Ladekrane · Arbeitsbühnen", "Schotterweg 21, 8473 Unterforst",
    "Tel. 03453 555 777 · disposition@kranverleih-hoedl.example",
    fuss="Kranverleih Hödl GmbH · FN 463728 k · UID ATU37281946 · IBAN AT64 9999 8400 0072 6603")

# --- Kleinkunden ------------------------------------------------------------
HIRZBERGER = ["Ingrid und Walter Hirzberger", "Am Kogelfeld 14", "8472 Sankt Veit am Forst"]
DRAXLER = ["Tischlerei Draxler GmbH", "z. Hd. Herrn Christoph Draxler", "Gewerbeweg 3", "8473 Unterforst"]
NEUHOLD = ["Dr. med. Barbara Neuhold", "Ärztin für Allgemeinmedizin", "Hauptplatz 9", "8472 Sankt Veit am Forst"]
SCHANTL = ["Johann Schantl", "Land- und Forstwirt", "Lindegg 22", "8474 Lindegg"]
PFARRE = ["Röm.-kath. Pfarre Sankt Veit am Forst", "z. Hd. Herrn Pfarrer Mag. Alois Kienreich", "Kirchplatz 1", "8472 Sankt Veit am Forst"]
FRUHMANN = ["Bäckerei-Café Fruhmann KG", "z. Hd. Frau Elisabeth Fruhmann", "Marktstraße 17", "8472 Sankt Veit am Forst"]
PAIERL = ["Hotel-Gasthof Kirchenwirt", "Familie Paierl", "Kirchplatz 4", "8472 Sankt Veit am Forst"]
KOLLMANN = ["Kollmann Immobilien Hausverwaltung GmbH", "z. Hd. Frau Mag. Doris Kollmann", "Grazer Straße 40", "8472 Sankt Veit am Forst"]


# ===========================================================================
# Serie 1: Angebote an Klein- und Privatkunden
# ===========================================================================
def angebot(pfad, nr, datum, empf, betreff, vortext, pos, bearbeiter, lieferzeit, hinweise, **opt):
    schluss = [
        "## Ausführung",
        f"Lieferzeit: {lieferzeit} ab Auftragserteilung und Naturmaß. Die Fertigung erfolgt in unserem Werk nach EN 1090-2, Ausführungsklasse EXC2.",
        *hinweise,
        "",
        "## Bedingungen",
        "Alle Preise verstehen sich in Euro. An dieses Angebot halten wir uns sechs Wochen gebunden.",
        "Zahlung: 30 % Anzahlung bei Auftragserteilung, Rest binnen 14 Tagen nach Fertigstellung ohne Abzug.",
        "Baustrom und Bauwasser werden bauseits kostenlos beigestellt. Stemm-, Verputz- und Malerarbeiten sind nicht enthalten, sofern sie nicht ausdrücklich angeführt sind.",
        "Es gelten unsere Allgemeinen Geschäftsbedingungen in der Fassung 01/2023. Die Gewährleistung beträgt drei Jahre ab Übergabe.",
        "",
        "Wir würden uns freuen, den Auftrag für Sie ausführen zu dürfen, und stehen für Rückfragen gerne zur Verfügung.",
        "",
        "Mit freundlichen Grüßen",
        bearbeiter,
    ]
    dok(pfad, "pdf", rechnung(AM, nr, datum, pos, art="Angebot", empf=empf, betreff=betreff, vortext=vortext,
                               nummer_wort="Angebotsnummer", zeilen_kopf=[f"Bearbeitung: {bearbeiter.split(',')[0]}"],
                               schluss=schluss), fusszeile=FUSS_AM, **opt)


PRETT = "Markus Prettenthaler, Projektleitung Geländer und Fassaden"
LESJAK = "Dipl.-Ing. Katrin Lesjak, Projektleitung Stahlbau"

angebot(K + "Hirzberger/Angebot_AN-2024-118_Balkongelaender.pdf", "AN-2024-118", "12.03.2024", HIRZBERGER,
        "Angebot AN-2024-118: Balkongeländer Am Kogelfeld 14",
        "Sehr geehrte Frau Hirzberger, sehr geehrter Herr Hirzberger, vielen Dank für Ihre Anfrage und den freundlichen Empfang bei der Besichtigung am 05.03.2024. Für die Erneuerung des Geländers an Ihrem Balkon im Obergeschoß bieten wir Ihnen an:",
        [("Demontage des bestehenden Holzgeländers samt Entsorgung", 1, "pausch.", 480.00),
         ("Geländer aus Edelstahl 1.4301, Schliff Korn 240, Pfosten Formrohr 40 x 40 mm, Handlauf Rundrohr 42,4 mm, Höhe 1,00 m über Belag", 11.4, "lfm", 385.00),
         ("Füllung aus Verbundsicherheitsglas 2 x 4 mm mit matter Folie, in Klemmhaltern", 9, "Feld", 168.00),
         ("Montage stirnseitig an der Balkonplatte mit Verbundankern M10, inkl. Abdichtung der Bohrlöcher", 1, "pausch.", 1150.00)],
        PRETT, "etwa sechs Wochen",
        ["Die Befestigung erfolgt an der Stirnseite der Betonplatte, damit die Abdichtung und der Fliesenbelag unberührt bleiben.",
         "Edelstahl ist pflegeleicht, aber nicht wartungsfrei. Eine Pflegeanleitung übergeben wir bei der Montage."])

angebot(K + "Tischlerei_Draxler/Angebot_AN-2024-141.pdf", "AN-2024-141", "08.04.2024", DRAXLER,
        "Angebot AN-2024-141: Stahlunterkonstruktion Vordach Betriebsgebäude",
        "Sehr geehrter Herr Draxler, wie am 02.04.2024 bei Ihnen im Betrieb besprochen, bieten wir Ihnen die tragende Unterkonstruktion aus Stahl für das Vordach vor Ihrer Anlieferung an. Die Holzkonstruktion darüber und die Eindeckung führen Sie selbst aus.",
        [("Statische Vorbemessung und Werkstattplanung auf Grundlage Ihres Entwurfs vom 28.03.2024", 1, "pausch.", 620.00),
         ("Stahlrahmen aus HEA 140, S235JR, geschweißt, mit Kopfplatten für den Holzanschluss", 2, "Stk", 1480.00),
         ("Stützen aus Formrohr 120 x 120 x 5 mm mit Fußplatte 250 x 250 x 15 mm", 4, "Stk", 395.00),
         ("Feuerverzinkung nach EN ISO 1461", 1150, "kg", 0.92),
         ("Lieferung und Montage mit Autokran, ein Arbeitstag, zwei Monteure", 1, "pausch.", 1340.00)],
        LESJAK, "etwa fünf Wochen",
        ["Die Fundamente samt Ankerkörben stellt Ihr Baumeister nach unserem Fundamentplan her. Den Plan übermitteln wir binnen einer Woche nach Auftrag.",
         "Die Zufahrt für den Autokran (26 t Gesamtgewicht) muss am Montagetag frei sein."])

angebot(K + "Praxis_Neuhold/Angebot_AN-2024-156.pdf", "AN-2024-156", "23.04.2024", NEUHOLD,
        "Angebot AN-2024-156: Handläufe für den barrierefreien Zugang zur Ordination",
        "Sehr geehrte Frau Dr. Neuhold, besten Dank für Ihre Anfrage. Nach dem Aufmaß am 18.04.2024 bieten wir Ihnen die Handläufe an Rampe und Stiege Ihrer Ordination wie folgt an. Die Ausführung entspricht der ÖNORM B 1600 für barrierefreies Bauen.",
        [("Handlauf aus Edelstahl, Rundrohr 42,4 mm, an Wandkonsolen, beidseitig an der Stiege, Enden 30 cm waagrecht weitergeführt", 7.8, "lfm", 142.00),
         ("Handlauf an der Rampe, zweiholmig in 75 und 90 cm Höhe, auf Pfosten mit Bodenplatte", 6.2, "lfm", 268.00),
         ("Tastbare Handlaufbeschriftung in Brailleschrift und Reliefschrift (Stockwerk, Richtung)", 4, "Stk", 58.00),
         ("Montage an einem ordinationsfreien Nachmittag, inkl. Kleinmaterial", 1, "pausch.", 690.00)],
        PRETT, "etwa vier Wochen",
        ["Die Montage legen wir auf einen Mittwochnachmittag oder Samstag, damit der Ordinationsbetrieb nicht gestört wird.",
         "Für die Förderung barrierefreier Umbauten durch das Land stellen wir Ihnen gerne eine Bestätigung über die normgerechte Ausführung aus."])

angebot(K + "Schantl/Angebot_AN-2024-177.pdf", "AN-2024-177", "14.05.2024", SCHANTL,
        "Angebot AN-2024-177: Maschinenunterstand 12 x 6 m, Lindegg 22",
        "Sehr geehrter Herr Schantl, danke für Ihren Besuch bei uns im Betrieb. Für den geplanten Unterstand für Traktor und Anhänger neben dem Wirtschaftsgebäude bieten wir Ihnen an:",
        [("Stahltragwerk aus IPE 200 und Formrohrstützen 140 x 140 x 5 mm, vier Rahmen, Pultdach mit 8 Grad Neigung", 2850, "kg", 3.45),
         ("Feuerverzinkung nach EN ISO 1461", 2850, "kg", 0.88),
         ("Dacheindeckung aus Trapezblech 35/207, Stahl 0,63 mm, beschichtet in Anthrazit, mit Antikondensvlies", 78, "m²", 24.50),
         ("Dachrinne und Ablaufrohr aus verzinktem Stahlblech", 12, "lfm", 38.00),
         ("Montage mit Autokran, zwei Arbeitstage, drei Monteure", 1, "pausch.", 2380.00)],
        LESJAK, "etwa sieben Wochen",
        ["Die acht Einzelfundamente (80 x 80 x 100 cm) stellen Sie in Eigenleistung her. Die Ankerbolzen liefern wir vorab und setzen sie gemeinsam mit Ihnen ein.",
         "Die Bauanzeige bei der Gemeinde ist Sache des Bauherrn. Die Statik für die Einreichung ist im Preis des Tragwerks enthalten. Schneelast laut Standort: 2,1 kN/m²."])

angebot(K + "Pfarre_Sankt_Veit/Angebot_AN-2024-189.pdf", "AN-2024-189", "03.06.2024", PFARRE,
        "Angebot AN-2024-189: Restaurierung des Friedhofstores",
        "Sehr geehrter Herr Pfarrer Mag. Kienreich, nach der gemeinsamen Besichtigung mit dem Wirtschaftsrat am 27.05.2024 bieten wir die Restaurierung des zweiflügeligen schmiedeeisernen Tores am Haupteingang des Friedhofs an. Das Tor stammt aus der Zeit um 1910 und ist in der Substanz gut erhalten.",
        [("Aushängen der beiden Flügel und Transport in die Werkstatt", 1, "pausch.", 420.00),
         ("Sandstrahlen und Befundung, Fotodokumentation für das Pfarrarchiv", 1, "pausch.", 560.00),
         ("Ergänzung fehlender Zierteile (Lanzenspitzen, Rosetten) in Handschmiedearbeit nach Bestand", 14, "Stk", 46.00),
         ("Erneuerung der Torbänder, neues Kastenschloss mit Drückergarnitur in Schmiedeeisenoptik", 1, "pausch.", 780.00),
         ("Spritzverzinkung und Beschichtung in Eisenglimmer DB 703", 1, "pausch.", 1260.00),
         ("Einhängen, Einrichten und Einstellen der Flügel", 1, "pausch.", 540.00)],
        PRETT, "etwa acht Wochen",
        ["Die Steinpfeiler sind nicht Gegenstand des Angebots. Lose Kloben mörteln wir im Zuge der Montage neu ein.",
         "Als Beitrag zur Erhaltung des Ortsbildes gewähren wir der Pfarre auf die Auftragssumme einen Nachlass von 300,00 EUR netto."])

angebot(K + "Baeckerei_Fruhmann/Angebot_AN-2024-212.pdf", "AN-2024-212", "09.07.2024", FRUHMANN,
        "Angebot AN-2024-212: Windschutz und Pflanztröge für den Gastgarten",
        "Sehr geehrte Frau Fruhmann, vielen Dank für das nette Gespräch bei Kaffee und Topfengolatsche. Für den Gastgarten vor Ihrem Café bieten wir Ihnen an:",
        [("Windschutzelement, Stahlrahmen pulverbeschichtet RAL 7016, Füllung Einscheibensicherheitsglas 8 mm klar, Breite 1,50 m, Höhe 1,60 m", 6, "Stk", 890.00),
         ("Pflanztrog aus Cortenstahl 3 mm, 1200 x 400 x 500 mm, mit Wasserablauf und Stellfüßen", 4, "Stk", 465.00),
         ("Montage der Elemente in Bodenhülsen im bestehenden Pflaster, herausnehmbar für den Winter", 1, "pausch.", 870.00)],
        PRETT, "etwa fünf Wochen",
        ["Die Elemente lassen sich ohne Werkzeug aus den Bodenhülsen heben. Die Hülsen werden im Winter mit Deckeln verschlossen.",
         "Cortenstahl bildet in den ersten Monaten Rostwasser, das hellen Stein verfärben kann. Wir empfehlen, die Tröge vorab bei uns im Freien abwittern zu lassen (ohne Aufpreis, Dauer etwa acht Wochen).",
         "Die Bewilligung der Gemeinde für die Nutzung des Gehsteigs liegt laut Ihrer Auskunft bereits vor."])

# --- Hirzberger: Auftragsbestätigung, Reklamation, Antwort ---------------------
dok(K + "Hirzberger/AB-2024-118.pdf", "pdf", rechnung(
    AM, "AB-2024-118", "26.03.2024", [
        ("Demontage des bestehenden Holzgeländers samt Entsorgung", 1, "pausch.", 480.00),
        ("Geländer aus Edelstahl 1.4301, Schliff Korn 240, Pfosten Formrohr 40 x 40 mm, Handlauf Rundrohr 42,4 mm, Höhe 1,00 m über Belag", 11.4, "lfm", 385.00),
        ("Füllung aus Verbundsicherheitsglas 2 x 4 mm, klar (geändert, Minderpreis gegenüber matter Folie)", 9, "Feld", 152.00),
        ("Montage stirnseitig an der Balkonplatte mit Verbundankern M10, inkl. Abdichtung der Bohrlöcher", 1, "pausch.", 1150.00),
    ], art="Auftragsbestätigung", empf=HIRZBERGER, betreff="Auftragsbestätigung AB-2024-118: Balkongeländer",
    nummer_wort="Auftragsnummer", zeilen_kopf=["Ihr Auftrag vom 21.03.2024", "Bearbeitung: Markus Prettenthaler"],
    vortext="Sehr geehrte Frau Hirzberger, sehr geehrter Herr Hirzberger, wir danken für Ihren Auftrag und bestätigen ihn wie folgt. Gegenüber unserem Angebot haben Sie sich für klares statt mattes Glas entschieden. Der Preis der Füllung verringert sich dadurch.",
    schluss=["## Termine",
             "Naturmaß: Donnerstag, 04.04.2024, 8 Uhr. Montage: Kalenderwoche 20, den genauen Tag geben wir Ihnen eine Woche vorher bekannt. Die Montage dauert einen Tag.",
             "## Zahlung",
             "Anzahlung laut Vereinbarung: 2.700,00 EUR nach Erhalt dieser Bestätigung. Der Rest ist nach Fertigstellung binnen 14 Tagen ohne Abzug fällig.",
             "Bitte prüfen Sie diese Bestätigung. Ohne Ihren Einwand binnen fünf Werktagen gilt sie als Grundlage der Ausführung.",
             "", "Mit freundlichen Grüßen", "Markus Prettenthaler"]), fusszeile=FUSS_AM)

dok(K + "Hirzberger/scan_0412.pdf", "scan", """
>> Ingrid Hirzberger
>> Am Kogelfeld 14
>> 8472 Sankt Veit am Forst

Achleitner Metallbau GmbH
Herrn Prettenthaler
Industriestraße 8
8472 Sankt Veit am Forst

>> Sankt Veit, am 2. September 2024

!! Mängelrüge Geländer, Ihr Auftrag AB-2024-118

Sehr geehrter Herr Prettenthaler,

im Mai haben Ihre Monteure bei uns das neue Geländer aus Edelstahl angebracht. Wir waren zunächst sehr zufrieden. Seit etwa drei Wochen zeigen sich aber an fast allen Pfosten und am unteren Gurt rostbraune Flecken, an der Wetterseite sind es schon ganze Schlieren. Mit einem feuchten Tuch lassen sie sich nicht wegwischen.

Man hat uns ausdrücklich „rostfreien“ Stahl verkauft, und dafür haben wir auch deutlich mehr bezahlt als für ein verzinktes Geländer. Nach nicht einmal vier Monaten darf so etwas meiner Meinung nach nicht passieren. Mein Mann meint, es könnte am Material liegen.

Ich ersuche Sie, sich die Sache anzusehen und den Mangel bis spätestens 30. September 2024 auf Ihre Kosten zu beheben. Sollte bis dahin nichts geschehen, werden wir einen Gutachter beiziehen und uns an den Konsumentenschutz der Arbeiterkammer wenden.

Vier Fotos lege ich bei. Telefonisch bin ich am besten vormittags unter 0664 555 2817 erreichbar.

Mit freundlichen Grüßen
Ingrid Hirzberger
""", stempel="EINGELANGT|04. Sep. 2024|Achleitner Metallbau", nn=True, schrift="serif")

dok(K + "Hirzberger/Antwort_Reklamation.docx", "docx", brief(
    AM, HIRZBERGER, "Sankt Veit am Forst, 09.09.2024", "Ihr Schreiben vom 2. September 2024, Balkongeländer",
    ["Sehr geehrte Frau Hirzberger, sehr geehrter Herr Hirzberger,",
     "vielen Dank, dass Sie sich gleich an uns gewandt haben. Ich war am Freitag, dem 6. September, bei Ihnen und habe mir das Geländer gemeinsam mit Ihrem Gatten angesehen.",
     "Der Werkstoff ist in Ordnung. Das Werkszeugnis des Vormaterials (Edelstahl 1.4301) liegt uns vor, eine Kopie lege ich bei. Bei den Verfärbungen handelt es sich um sogenannten Fremdrost: Kleinste Eisenteilchen haben sich auf der Oberfläche abgesetzt und rosten dort. Der Edelstahl darunter ist unbeschädigt. Als Quelle kommen die Trennschleifarbeiten am Nachbargrundstück in Frage, wo im Juli und August der Zaun erneuert wurde, außerdem der Abrieb der nahen Bahnstrecke.",
     "Auch wenn die Ursache nicht bei uns liegt, lassen wir Sie damit nicht allein. Unser Monteur Herr Gschier kommt am Mittwoch, dem 18. September 2024, um 8 Uhr, reinigt das gesamte Geländer mit einem Spezialreiniger und passiviert die Oberfläche neu. Diese Arbeit verrechnen wir Ihnen nicht.",
     "Damit die Flecken nicht wiederkommen, empfehlen wir, das Geländer zweimal im Jahr mit klarem Wasser und einem Mikrofasertuch abzuwaschen, an der Wetterseite öfter. Bitte keine Stahlwolle und keine chlorhaltigen Reiniger verwenden. Eine Flasche Edelstahlpflege lassen wir Ihnen da.",
     "Ich hoffe, dass die Angelegenheit damit zu Ihrer Zufriedenheit erledigt ist, und stehe unter der Durchwahl 24 gerne zur Verfügung."],
    "Mit freundlichen Grüßen\nMarkus Prettenthaler\nProjektleitung Geländer und Fassaden"), fusszeile=FUSS_AM, autor="M. Prettenthaler")

# --- Tischlerei Draxler: Bestellung per Fax ------------------------------------
dok(K + "Tischlerei_Draxler/fax_20240522.pdf", "scan", """
>> Tischlerei Draxler GmbH
>> Gewerbeweg 3, 8473 Unterforst
>> Tel. 03453 555 362 · Fax 03453 555 363

!! TELEFAX

| An | Achleitner Metallbau, Frau DI Lesjak |
| Fax | 03453 555 40-9 |
| Von | Christoph Draxler |
| Datum | 22.05.2024 |
| Blätter | 1 |

!! Auftrag zu Ihrem Angebot AN-2024-141

Sehr geehrte Frau Lesjak,

hiermit erteilen wir den Auftrag laut oben genanntem Angebot mit folgender Änderung:

Unser Statiker verlangt wegen der Schneelast an der Traufe eine weitere Mittelstütze. Wir benötigen daher fünf statt vier Stützen, gleiche Ausführung. Den geänderten Entwurf (Index C) schicke ich heute noch per Mail nach.

Wichtig ist der Termin: Der Zimmerer beginnt am Montag, 08.07.2024, mit dem Aufsetzen. Die Stahlteile müssen daher spätestens in Kalenderwoche 27 montiert sein. Können Sie das nicht halten, bitte um sofortige Nachricht.

Die Fundamente macht Baumeister Reiterer aus Unterforst. Bitte den Fundamentplan direkt an ihn: reiterer@bau-reiterer.example

Die Mehrkosten für die fünfte Stütze bitte kurz bestätigen.

Mit freundlichen Grüßen
Christoph Draxler
""", guete="fax", nn=True, schrift="mono")

# --- Pfarre: Dank des Pfarrers (Handyfoto) -------------------------------------
dok(K + "Pfarre_Sankt_Veit/IMG_2291.jpg", "foto", """
>> Röm.-kath. Pfarramt Sankt Veit am Forst
>> Kirchplatz 1, 8472 Sankt Veit am Forst

>> am Fest des hl. Lukas, 18. Oktober 2024

Sehr geehrter Herr Achleitner,
lieber Herr Prettenthaler!

Das Friedhofstor hängt wieder an seinem Platz, und es ist schöner geworden, als wir es uns vorgestellt haben. Viele Leute sind schon stehen geblieben und haben gefragt, wer das so sauber restauriert hat.

Im Namen des Pfarrgemeinderates und des Wirtschaftsrates sage ich Ihnen und Ihren Schmieden ein herzliches Vergelt's Gott, besonders auch für den großzügigen Nachlass.

Die Segnung des Tores findet am Sonntag, dem 27. Oktober 2024, nach dem Hochamt um 9.30 Uhr statt. Dazu lade ich Sie und alle, die daran gearbeitet haben, herzlich ein. Anschließend gibt es eine Agape im Pfarrhof.

Mit Segenswünschen
Alois Kienreich, Pfarrer
""", nn=True, schrift="serif")

# --- Hotel-Gasthof Kirchenwirt: langes Angebot mit Leistungsverzeichnis --------
dok(K + "Kirchenwirt_Paierl/Angebot_AN-2024-203_Aussenstiege.pdf", "pdf", "\n".join(KOPF_AM) + """

Hotel-Gasthof Kirchenwirt
Familie Paierl
Kirchplatz 4
8472 Sankt Veit am Forst

>> Angebotsnummer: AN-2024-203
>> Datum: 22.07.2024
>> Bearbeitung: Dipl.-Ing. Katrin Lesjak, Durchwahl 21

# Angebot AN-2024-203: Außenstiege als zweiter Rettungsweg

Sehr geehrte Frau Paierl, sehr geehrter Herr Paierl,

vielen Dank für Ihre Anfrage vom 03.07.2024 und für die Zeit, die Sie sich bei der Begehung am 11.07.2024 genommen haben. Die Bezirkshauptmannschaft Murfeld hat Ihnen im Zuge der gewerbebehördlichen Überprüfung aufgetragen, für die Gästezimmer im ersten und zweiten Obergeschoß des Zubaus einen zweiten Rettungsweg herzustellen. Wir bieten Ihnen dafür eine außen liegende Stahlstiege an der Nordseite des Zubaus an.

Die Stiege führt vom Gelände in drei geraden Läufen über zwei Zwischenpodeste zum Austritt im zweiten Obergeschoß. Im ersten Obergeschoß wird das bestehende Gangfenster durch eine Tür ersetzt (bauseits, Tischlerei), von dort gelangt man auf das erste Podest. Die Konstruktion steht auf vier Stützen frei vor der Fassade und ist nur an sechs Punkten mit dem Gebäude verbunden. So bleibt die Wärmedämmung weitgehend unberührt.

Grundlage des Angebots sind der Einreichplan des Zubaus (Planverfasser Baumeister Ing. Kogler, Stand 2011), unser Aufmaß vom 11.07.2024 und die Niederschrift der Behörde vom 19.06.2024. Die Stiege wird nach EN 1090-2 in der Ausführungsklasse EXC2 gefertigt und nach der OIB-Richtlinie 4 bemessen (nutzbare Laufbreite 1,20 m, Steigungsverhältnis 17,5/27 cm).

Das Angebot gliedert sich in fünf Titel. Die Einzelpreise finden Sie auf den folgenden Blättern, die Zusammenstellung am Ende des Leistungsverzeichnisses. Eventualpositionen und die Bedingungen stehen im Anschluss.

| Titel | Leistung |
| 1 | Planung und Statik |
| 2 | Stahlbau: Stützen, Wangen, Podeste, Stufen |
| 3 | Geländer und Handläufe |
| 4 | Oberflächenschutz |
| 5 | Montage und Anschlüsse am Gebäude |

Für Fragen zum Angebot erreichen Sie mich am besten vormittags. Gerne zeige ich Ihnen auch eine vergleichbare Stiege, die wir im Vorjahr für ein Gästehaus in Kirchfeld gebaut haben.
===
## Leistungsverzeichnis

!! Titel 1: Planung und Statik

| Pos. | Leistung | Menge | Einh. | Einzelpreis | Gesamt |
| 1.1 | Prüffähige statische Berechnung samt Nachweis der Verankerung im Bestand und der Fundamente | 1 | pausch. | 1.850,00 | 1.850,00 |
| 1.2 | Werkstatt- und Montageplanung, Abstimmung der Türanschlüsse mit der Tischlerei, Fundamentplan für den Baumeister | 1 | pausch. | 1.200,00 | 1.200,00 |

>> Summe Titel 1: 3.050,00 EUR

!! Titel 2: Stahlbau

| Pos. | Leistung | Menge | Einh. | Einzelpreis | Gesamt |
| 2.1 | Stützen aus HEB 160, S355J2, Länge je 7,20 m, mit Fußplatte und Kopfplatte, 4 Stück | 1.230 | kg | 3,60 | 4.428,00 |
| 2.2 | Wangen aus Flachstahl 250 x 12 mm, drei Läufe, mit angeschweißten Auflagerwinkeln für die Stufen | 1.480 | kg | 3,90 | 5.772,00 |
| 2.3 | Podestrahmen aus UNP 160, drei Podeste je 1,50 x 1,50 m (zwei Zwischenpodeste, ein Austrittspodest) | 960 | kg | 3,70 | 3.552,00 |
| 2.4 | Gitterroststufen 1000 x 270 mm, Maschenweite 30/10 mm, mit gelochter Sicherheitsantrittskante, geschraubt | 48 | Stk | 64,00 | 3.072,00 |
| 2.5 | Gitterroste für die Podeste, Maschenweite 30/10 mm, gegen Abheben gesichert | 6,75 | m² | 118,00 | 796,50 |
| 2.6 | Wandanschlüsse mit thermisch getrennten Konsolen, je Podest zwei Stück | 6 | Stk | 285,00 | 1.710,00 |

>> Summe Titel 2: 19.330,50 EUR

Die Maschenweite 30/10 mm ist so gewählt, dass die Stiege auch mit Stöckelschuhen begangen werden kann und kein Schmutz auf darunter liegende Flächen fällt. Die Stufen sind einzeln verschraubt und können bei Beschädigung getauscht werden.

Das Stahlgewicht ist aus der Vorbemessung ermittelt. Abgerechnet wird nach dem Gewicht laut Werkstattplanung. Eine Abweichung von mehr als fünf Prozent nach oben zeigen wir Ihnen vor Fertigungsbeginn an.
===
!! Titel 3: Geländer und Handläufe

| Pos. | Leistung | Menge | Einh. | Einzelpreis | Gesamt |
| 3.1 | Stabgeländer, Höhe 1,10 m, Pfosten aus Flachstahl 50 x 12 mm, senkrechte Füllstäbe 12 mm, lichter Abstand höchstens 12 cm, an Läufen und Podesten | 31,5 | lfm | 198,00 | 6.237,00 |
| 3.2 | Zweiter Handlauf an der Innenseite der Läufe, Rundrohr 42,4 mm, auf Konsolen | 18 | lfm | 62,00 | 1.116,00 |
| 3.3 | Versperrbare Gittertür am Antritt im Erdgeschoß, 1,00 x 2,00 m, innen mit Panikdrücker, als Schutz gegen unbefugtes Betreten | 1 | Stk | 1.380,00 | 1.380,00 |

>> Summe Titel 3: 8.733,00 EUR

!! Titel 4: Oberflächenschutz

| Pos. | Leistung | Menge | Einh. | Einzelpreis | Gesamt |
| 4.1 | Feuerverzinkung aller Stahlteile nach EN ISO 1461 | 5.900 | kg | 0,90 | 5.310,00 |
| 4.2 | Feinverputzen der Handläufe und Griffbereiche nach dem Verzinken (Zinkspitzen, Tropfnasen) | 1 | pausch. | 420,00 | 420,00 |

>> Summe Titel 4: 5.730,00 EUR

!! Titel 5: Montage und Anschlüsse am Gebäude

| Pos. | Leistung | Menge | Einh. | Einzelpreis | Gesamt |
| 5.1 | Montage mit Autokran, vier Arbeitstage, Obermonteur und zwei Monteure, inkl. An- und Abfahrt | 1 | pausch. | 6.400,00 | 6.400,00 |
| 5.2 | Kernbohrungen durch die Wärmedämmung und Verbundanker in der Stahlbetondecke | 12 | Stk | 85,00 | 1.020,00 |
| 5.3 | Abdichten der Durchdringungen im Wärmedämmverbundsystem mit Manschetten und Dichtband | 6 | Stk | 140,00 | 840,00 |

>> Summe Titel 5: 8.260,00 EUR

!! Zusammenstellung

| Titel | Leistung | Betrag EUR |
| 1 | Planung und Statik | 3.050,00 |
| 2 | Stahlbau | 19.330,50 |
| 3 | Geländer und Handläufe | 8.733,00 |
| 4 | Oberflächenschutz | 5.730,00 |
| 5 | Montage und Anschlüsse am Gebäude | 8.260,00 |

>> Angebotssumme netto: 45.103,50 EUR
>> zuzüglich 20 % USt: 9.020,70 EUR
>> Angebotssumme brutto: 54.124,20 EUR
===
## Ausführung und Leistungen des Auftraggebers

!! Nicht im Angebot enthalten (bauseits)

Die folgenden Leistungen sind nicht Teil unseres Angebots und von Ihnen gesondert zu beauftragen. Wir stimmen uns mit den Firmen gerne direkt ab.

| Leistung | Ausführender | Anmerkung |
| Vier Einzelfundamente 1,20 x 1,20 x 1,00 m samt Ankerkörben | Baumeister | Ankerkörbe und Schablonen liefern wir zwei Wochen vor dem Betonieren |
| Türen im ersten und zweiten Obergeschoß anstelle der Gangfenster, mit Panikbeschlag | Tischlerei | Durchgangslichte mindestens 90 x 200 cm |
| Fluchtwegbeleuchtung und Sicherheitsleuchten an der Stiege | Elektriker | Leerrohre an den Stützen sehen wir vor |
| Pflasterung des Zugangs vom Antritt bis zum Sammelplatz am Parkplatz | Pflasterer | nach unserer Montage |
| Anzeige der Fertigstellung an die Behörde | Bauherr | Unsere Leistungserklärung und die Statik legen wir bei |

!! Ablauf

Nach der Auftragserteilung erstellen wir binnen drei Wochen die Statik und die Werkstattpläne und legen sie Ihnen zur Freigabe vor. Mit der Freigabe beginnt die Fertigung, sie dauert samt Verzinkung etwa sechs Wochen. Die Montage selbst dauert vier Arbeitstage. Während dieser Zeit ist der Parkplatz an der Nordseite für den Autokran gesperrt, das betrifft etwa acht Stellplätze. Der Kran steht jeweils von 7 bis 16 Uhr, in der übrigen Zeit ist die Zufahrt frei.

Die Arbeiten verursachen Lärm (Kernbohrungen, Schlagschrauber). Wir bohren nicht vor 8 Uhr und halten die Mittagsruhe von 12 bis 13 Uhr ein. Sollten Sie in dieser Woche eine Veranstaltung im Haus haben, nehmen wir darauf Rücksicht, wenn Sie uns den Termin bei der Auftragserteilung nennen.

!! Termine

Bei Auftragserteilung bis 16.08.2024 können wir die Montage in der Kalenderwoche 43 oder 44 zusagen. Die Behörde hat Ihnen laut Niederschrift eine Frist bis 31.12.2024 gesetzt. Diese Frist ist damit einzuhalten. Fällt die Montage witterungsbedingt aus (Sturm, Glatteis), verschiebt sie sich um die Ausfalltage.

!! Abnahme

Nach der Montage übergeben wir die Stiege gemeinsam mit Ihnen und halten das in einem Protokoll fest. Sie erhalten eine Mappe mit der Leistungserklärung nach EN 1090-1, der Statik, den Werkszeugnissen des Vormaterials, dem Verzinkungsnachweis und einer Wartungsanleitung.
===
## Eventualpositionen, Bedingungen

!! Eventualpositionen (nicht in der Angebotssumme enthalten)

Die folgenden Positionen sind Vorschläge. Sie werden nur ausgeführt, wenn Sie sie bei der Auftragserteilung ausdrücklich bestellen.

| Pos. | Leistung | Mehrpreis netto EUR |
| E1 | Stufen und Podestbeläge aus Tränenblech 5/7 mm statt Gitterrost, mit Entwässerungsbohrungen. Trittsicherer bei Laub, dafür im Winter zu räumen | 2.140,00 |
| E2 | Duplex-System: zusätzliche Pulverbeschichtung auf der Verzinkung, Farbton nach Wahl aus der RAL-Karte, empfohlen RAL 7016 passend zu den Fenstern des Zubaus | 4.720,00 |
| E3 | LED-Lichtband im zweiten Handlauf über die gesamte Stiegenlänge, mit Dämmerungsschalter, ohne Zuleitung | 3.260,00 |
| E4 | Sichtschutz aus Lochblech an der Seite zum Nachbargrundstück, Höhe 1,80 m, an den beiden Podesten | 1.890,00 |

!! Zahlungsbedingungen

Abweichend von unseren sonstigen Bedingungen schlagen wir wegen der Auftragsgröße folgenden Zahlungsplan vor: 30 % der Auftragssumme bei Auftragserteilung, 40 % bei Anlieferung der verzinkten Teile auf der Baustelle, 30 % nach Abnahme. Zahlungsziel jeweils 14 Tage netto. Bei Zahlung der Schlussrate binnen acht Tagen gewähren wir 2 % Skonto auf diese Rate.

!! Preisbindung

An dieses Angebot halten wir uns bis 30.09.2024 gebunden. Die Preise sind Festpreise, sofern der Auftrag bis dahin erteilt wird und die Montage bis Jahresende 2024 erfolgen kann.

!! Gewährleistung und Wartung

Die Gewährleistung beträgt drei Jahre ab Abnahme, auf den Korrosionsschutz durch die Feuerverzinkung geben wir zehn Jahre. Voraussetzung ist, dass im Winter kein Streusalz auf der Stiege verwendet wird. Bitte verwenden Sie Splitt oder ein chloridfreies Taumittel.

Eine Fluchtstiege muss jederzeit benutzbar sein. Wir empfehlen eine jährliche Sichtprüfung (Schrauben der Stufen, Geländer, Gittertür, Verankerung) und bieten sie um 240,00 EUR netto je Prüfung an. Das Prüfprotokoll können Sie der Behörde vorlegen.

!! Sonstiges

Es gelten unsere Allgemeinen Geschäftsbedingungen in der Fassung 01/2023, soweit oben nichts anderes steht. Gerichtsstand ist Murfeld.

Wir würden uns freuen, diese Stiege für Ihr Haus bauen zu dürfen.

Mit freundlichen Grüßen
Dipl.-Ing. Katrin Lesjak, Projektleitung Stahlbau
Gerhard Achleitner, Geschäftsführer
""", fusszeile=FUSS_AM)

dok(K + "Kirchenwirt_Paierl/IMG_3318.jpg", "foto", """
>> Kirchenwirt · Familie Paierl
>> Kirchplatz 4, Sankt Veit am Forst

>> 9. August 2024

Liebe Frau Lesjak,

wir haben uns am Wochenende zusammengesetzt und entschieden: Wir nehmen Ihr Angebot für die Stiege an, und zwar mit dem Sichtschutz aus Lochblech zum Nachbarn hin. Die Beleuchtung im Handlauf lassen wir weg, das macht unser Elektriker anders. Verzinkt genügt uns, keine Farbe.

Eine Bitte haben wir: Montieren Sie bitte nicht im Oktober. Da haben wir die Jägerwochen und das Haus ist voll. Von 4. bis 22. November haben wir Betriebsurlaub, da stört der Kran niemanden und der Parkplatz ist leer.

Die Anzahlung überweise ich, sobald Ihre Bestätigung da ist.

Schöne Grüße
Hannes Paierl
""", nn=True)

# --- Kollmann Immobilien ---------------------------------------------------------
dok(K + "Kollmann_Immobilien/Schriftverkehr_Garagentor.txt", "txt", """
Von: Doris Kollmann <d.kollmann@kollmann-immobilien.example>
An: office@achleitner-metallbau.example
Gesendet: Montag, 14. Oktober 2024 07:12
Betreff: DRINGEND Wohnanlage Lindenhof, Garagentor

Guten Morgen,

seit gestern Abend lässt sich das Sektionaltor der Tiefgarage in der Wohnanlage Lindenhof (Grazer Straße 52) nicht mehr öffnen. Der Antrieb brummt kurz und schaltet dann ab. Elf Autos sind drinnen, die Leute müssen in die Arbeit. Bitte schicken Sie sofort jemanden.

Kollmann

-----------------------------------------------------------------

Von: Roswitha Temmel <office@achleitner-metallbau.example>
An: Doris Kollmann
Gesendet: Montag, 14. Oktober 2024 07:31
Betreff: AW: DRINGEND Wohnanlage Lindenhof, Garagentor

Sehr geehrte Frau Mag. Kollmann,

Herr Gschier ist mit einem Kollegen unterwegs und um etwa 8 Uhr vor Ort. Er entriegelt das Tor zuerst von Hand, damit die Bewohner hinauskönnen.

Freundliche Grüße
Roswitha Temmel

-----------------------------------------------------------------

Von: Markus Prettenthaler <m.prettenthaler@achleitner-metallbau.example>
An: Doris Kollmann
Gesendet: Montag, 14. Oktober 2024 11:48
Betreff: AW: AW: DRINGEND Wohnanlage Lindenhof, Garagentor

Sehr geehrte Frau Mag. Kollmann,

kurzer Bericht von der Anlage: Am Tor ist die linke Torsionsfeder gebrochen. Ohne die Feder muss der Motor das ganze Gewicht des Torblatts (rund 190 kg) heben, das schafft er nicht und schaltet auf Überlast ab. Das ist eine Schutzfunktion, der Antrieb selbst ist in Ordnung.

Das Tor ist jetzt von Hand geöffnet und in der oberen Stellung mit zwei Schraubzwingen gesichert. Es bleibt offen, bis die Federn getauscht sind. Bitte informieren Sie die Bewohner, dass die Garage bis dahin nicht versperrt ist.

Die Federn haben laut Typenschild 2013 als Baujahr und sind für 25.000 Lastwechsel ausgelegt. Bei elf Stellplätzen ist das nach gut zehn Jahren erreicht. Wir tauschen immer beide Federn, weil die zweite erfahrungsgemäß bald folgt.

Kosten: zwei Torsionsfedern samt Einbau und Einstellen 680,00 EUR netto. Der Einsatz von heute früh (zwei Mann, eineinhalb Stunden, Anfahrt) wird nach Regie verrechnet. Die Federn sind bestellt und kommen am Mittwoch. Einbau Donnerstag, 17.10., ab 7 Uhr, Dauer etwa zwei Stunden.

Bei der Gelegenheit: Für dieses Tor gibt es keinen Wartungsvertrag. Die jährliche Überprüfung kraftbetätigter Tore ist vorgeschrieben. Ich lege Ihnen gerne ein Angebot für alle Tore in Ihren Objekten.

Freundliche Grüße
Markus Prettenthaler

-----------------------------------------------------------------

Von: Doris Kollmann
An: Markus Prettenthaler
Gesendet: Montag, 14. Oktober 2024 13:05
Betreff: AW: AW: AW: DRINGEND Wohnanlage Lindenhof, Garagentor

Danke für die rasche Hilfe. Federtausch am Donnerstag ist freigegeben. Und ja, bitte um das Angebot für die Wartung, wir haben insgesamt sechs Garagentore und zwei Schranken.

MfG Kollmann
""")

dok(K + "Kollmann_Immobilien/Dokument3.docx", "docx", """
# Aktennotiz

| Datum | 06.11.2024, 14:20 Uhr |
| Gespräch | Telefonat M. Prettenthaler mit Frau Mag. Kollmann |
| Betrifft | Rahmenkonditionen für Schlosserarbeiten in den Objekten der Hausverwaltung |

Frau Kollmann verwaltet 14 Wohnhäuser im Bezirk und möchte Schlosserarbeiten (Tore, Geländer, Briefkastenanlagen, Kellerabteile) künftig ohne Einzelangebot bei uns abrufen. Voraussetzung sind für sie fixe Sätze für das kommende Jahr.

Besprochen und von mir vorbehaltlich Zustimmung der Geschäftsführung zugesagt:

1. Stundensatz Monteur 71,00 EUR netto statt des Listenpreises, fix bis 31.12.2025.
2. Anfahrtspauschale 30,00 EUR je Einsatz innerhalb des Bezirks, unabhängig von der Entfernung.
3. Störungen an Garagentoren: Wir sind an Werktagen binnen 24 Stunden vor Ort. Für Wochenenden gibt es keine Zusage.
4. Aufträge bis 400,00 EUR netto darf der Hausbesorger direkt bei uns abrufen, darüber nur die Verwaltung schriftlich.
5. Die Wartung der sechs Garagentore und zwei Schranken wird gesondert angeboten, einmal jährlich im Frühjahr.

Frau Kollmann erwartet unser schriftliches Angebot bis 15.11.2024. Sie holt auch bei der Schlosserei Pammer in Kirchfeld ein Angebot ein.

Mit Gerhard besprochen am 07.11.: einverstanden, aber Mindestverrechnung eine Stunde je Einsatz.

gez. Prettenthaler
""", nn=True, autor="M. Prettenthaler")


# ===========================================================================
# Serie 2: Reklamationsberichte
# ===========================================================================
def rek(nr, art, eingang, kunde, auftrag, gegenstand, gemeldet, beschreibung, sofort, ursache, abstellen, kosten, abschluss, **opt):
    text = f"""
>> Formblatt FB-08-02, Ausgabe 3

# Reklamationsbericht REK-2024-{nr}

| Eingang der Reklamation | {eingang} |
| Kunde | {kunde} |
| Auftrag | {auftrag} |
| Gegenstand | {gegenstand} |
| Gemeldet durch | {gemeldet} |
| Aufgenommen von | Sandra Zmugg, Qualitätsmanagement |

## 1. Beschreibung der Abweichung
{beschreibung}

## 2. Sofortmaßnahme
{sofort}

## 3. Ursache
{ursache}

## 4. Abstellmaßnahme
{abstellen}

## 5. Kosten und Abschluss
Interne Kosten der Behebung: {kosten} EUR (Arbeitszeit, Material, Fahrt). Dem Kunden wurde nichts verrechnet.
{abschluss}

gez. Sandra Zmugg · gesehen: Ing. Thomas Wurzinger
"""
    endung = "docx" if art == "docx" else "pdf"
    dok(K + f"Reklamationen/Reklamationsbericht_REK-2024-{nr}.{endung}", art, text, **opt)


rek("01", "pdf", "18.01.2024", "Familie Trummer, Sonnenhang 6, Sankt Veit am Forst", "Einfahrtstor zweiflügelig, montiert im Mai 2023",
    "Beschichtung", "Herrn Trummer, telefonisch",
    "An beiden Torflügeln hebt sich die Pulverbeschichtung entlang der Schweißnähte der unteren Querriegel ab. Darunter ist Rost sichtbar. Betroffen sind etwa 15 Stellen von wenigen Zentimetern Länge.",
    "Besichtigung am 19.01.2024 durch S. Zmugg. Mit dem Kunden vereinbart: Abholung der Flügel, Neubeschichtung im Werk, provisorischer Bauzaun für die Dauer von einer Woche.",
    "Die Schweißnähte wurden vor dem Beschichten nicht ausreichend verschliffen, Schweißspritzer und Zunder blieben stehen. An diesen Stellen ist die Schicht zu dünn (gemessen 35 bis 45 µm statt mindestens 80 µm). Das Tor wurde in der Woche der Inbetriebnahme der neuen Kabine beschichtet, die Sichtkontrolle vor dem Pulvern ist damals entfallen.",
    "Die Sichtkontrolle der Schweißnähte vor dem Beschichten ist als eigener Punkt in den Laufzettel aufgenommen und wird vom Beschichter abgezeichnet. Schichtdickenmessung an Schweißnähten bei jedem Außenbauteil, mindestens fünf Messpunkte.",
    "640,00", "Flügel am 29.01.2024 wieder montiert. Kunde zufrieden. Abgeschlossen am 02.02.2024.")

rek("02", "pdf", "07.03.2024", "Marktgemeinde Kirchfeld ob Murfeld, Bauhof", "Geländer Radwegbrücke Mühlbach, montiert im November 2023",
    "Handlauf", "Bauhofleiter Herrn Zöhrer, per E-Mail mit Foto",
    "An einem Stoß des Handlaufs steht ein scharfer Grat vor. Ein Kind hat sich beim Darüberstreifen an der Hand geschnitten (oberflächlich, laut Bauhof kein Arztbesuch). Die Gemeinde verlangt umgehende Behebung und eine Kontrolle aller Stöße.",
    "Noch am selben Tag hat A. Gschier den Stoß verschliffen und mit Zinkstaubfarbe ausgebessert. Alle 22 Stöße der Brücke wurden abgegriffen, zwei weitere leicht nachgearbeitet.",
    "Der Handlauf wurde auf der Baustelle gekürzt, weil ein Feld nicht gepasst hat. Der Schnitt wurde nicht entgratet. Bei der Übergabe ist die Stelle nicht aufgefallen, weil nur stichprobenweise geprüft wurde.",
    "In die Montage-Endkontrolle (Checkliste CL-07) ist der Punkt „alle Handlaufstöße und Schnittkanten von Hand abgreifen“ aufgenommen. Jeder Montagetrupp führt eine Feile und Zinkstaubfarbe mit. Unterweisung der Monteure am 15.03.2024.",
    "180,00", "Entschuldigungsschreiben der Geschäftsführung an die Gemeinde am 08.03.2024. Abgeschlossen am 18.03.2024.")

rek("03", "scan", "22.04.2024", "Weinbau Skoff, Rebenweg 3, Lindegg", "Handlauf Kellerstiege, Edelstahl, Lieferung und Montage April 2024",
    "Maßfehler", "Monteur vor Ort (interne Meldung), Kunde anwesend",
    "Der gefertigte Handlauf ist 14 cm zu kurz. Er reicht nicht bis zur untersten Stufe. Die Montage musste abgebrochen werden, der Kunde war verärgert, weil am Wochenende eine Kellerführung geplant war.",
    "Provisorisches Seil als Handlauf gespannt, damit die Führung stattfinden kann. Neuanfertigung mit Vorrang eingeplant, Montage am 26.04.2024.",
    "Zahlendreher bei der Übertragung vom Aufmaßblatt in die Fertigungszeichnung: Gemessen wurden 3.600 mm, gezeichnet und gefertigt 3.460 mm. Die Zeichnung wurde von derselben Person erstellt und freigegeben.",
    "Fertigungszeichnungen für Einzelteile nach Naturmaß werden künftig von einer zweiten Person gegen das Aufmaßblatt geprüft (Vier-Augen-Prinzip, Kurzzeichen am Plan). Das Aufmaßblatt wird der Zeichnung als Foto angehängt.",
    "390,00", "Neuer Handlauf am 26.04.2024 montiert. Der Kunde hat als Entschuldigung einen Karton Welschriesling abgelehnt und uns stattdessen einen geschenkt. Abgeschlossen am 29.04.2024.",
    stempel="QM|erledigt 29.04.2024")

rek("04", "docx", "11.06.2024", "Sporthotel Almblick, Familie Greimel, Hochgreith 1", "Fenstergitter Skikeller, 8 Stück, geliefert Juni 2024",
    "Farbton", "Frau Greimel, telefonisch",
    "Die acht Fenstergitter wurden in Anthrazitgrau RAL 7016 geliefert. Bestellt war der Eisenglimmerton DB 703, passend zu den bestehenden Geländern des Hotels. Der Unterschied ist an der Fassade deutlich sichtbar.",
    "Gitter wieder mitgenommen. Neubeschichtung nach dem Entlacken zugesagt, Lieferung binnen zehn Tagen.",
    "Im Auftrag stand der richtige Farbton. Am Laufzettel für die Beschichtung wurde er falsch eingetragen, weil der vorhergehende Auftrag desselben Tages RAL 7016 hatte und der Zettel kopiert wurde.",
    "Der Farbton wird nicht mehr von Hand auf den Laufzettel übertragen, sondern aus der Auftragsbestätigung gedruckt. Vor dem Beschichten vergleicht der Beschichter den Laufzettel mit dem Etikett auf dem Pulverkarton und zeichnet ab.",
    "520,00", "Gitter am 20.06.2024 neu geliefert und montiert. Abgeschlossen am 21.06.2024.", autor="S. Zmugg")

rek("05", "scan", "03.09.2024", "Familie Maierhofer, Birkenallee 9, Unterforst", "Stiegengeländer innen auf Holzstiege, montiert im Juli 2024",
    "Befestigung", "Frau Maierhofer, persönlich im Büro",
    "Das Geländer wackelt am Antrittspfosten spürbar. Zwei Schrauben der Pfostenplatte lassen sich mit der Hand drehen. Die Kundin hat zwei kleine Kinder und macht sich Sorgen.",
    "Am 04.09.2024 hat ein Monteur den Pfosten vorläufig mit längeren Schrauben fixiert und das Geländer auf Festigkeit geprüft.",
    "Die Pfostenplatte sitzt auf einer Trittstufe aus 40 mm Buche, darunter ist ein Hohlraum. Verwendet wurden Holzschrauben 6 x 50 mm, die im Hirnholz der Wange kaum Halt finden. Laut Montageplan war eine Durchsteckverschraubung mit Gegenplatte vorgesehen. Der Monteur hat darauf verzichtet, weil die Untersicht der Stiege verkleidet ist.",
    "Durchsteckverschraubung M8 mit Gegenplatte am 10.09.2024 nachgerüstet, die Verkleidung hat der Tischler der Kundin geöffnet und wieder geschlossen. Abweichungen vom Montageplan sind ab sofort vor Ort mit der Projektleitung abzuklären und im Montagebericht zu vermerken.",
    "260,00", "Belastungsprobe am Handlauf mit der Kundin durchgeführt. Abgeschlossen am 11.09.2024.", guete="schlecht")

rek("06", "pdf", "14.11.2024", "Tischlerei Draxler GmbH, Unterforst", "Stahlunterkonstruktion Vordach, geliefert Juli 2024",
    "Bohrbild", "Herrn Draxler, per E-Mail",
    "Bei der nachträglich bestellten Wandkonsole für die Beleuchtung passt das Bohrbild nicht zu den vom Baumeister gesetzten Ankern. Der Lochabstand beträgt 160 mm, die Anker sitzen im Abstand von 180 mm.",
    "Konsole zurückgenommen, Langlöcher wurden vom Kunden abgelehnt. Neue Konsole binnen drei Tagen zugesagt.",
    "Gefertigt wurde nach dem Planstand Index B. Der Kunde hatte am 05.11.2024 den Index C mit geändertem Lochabstand geschickt. Die Mail ging an die allgemeine Adresse und wurde nicht an die Arbeitsvorbereitung weitergeleitet.",
    "Geänderte Pläne werden im Auftragsordner abgelegt, der alte Stand wird als ungültig gekennzeichnet. Die Arbeitsvorbereitung fertigt nur nach Plänen mit Freigabestempel der Projektleitung. Das Sekretariat leitet Planeingänge am selben Tag weiter.",
    "310,00", "Neue Konsole am 19.11.2024 geliefert. Abgeschlossen am 20.11.2024.")

dok(K + "Reklamationen/Reklamationsuebersicht_2024.xlsx", "xlsx", blaetter=[("Reklamationen 2024", [
    ["Reklamationsübersicht 2024 (Kundenreklamationen), Stand 31.12.2024"],
    [],
    ["Nr.", "Eingang", "Kunde", "Fehlerart", "Verursacher", "Kosten EUR", "Abschluss", "Tage offen"],
    ["REK-2024-01", "18.01.2024", "Trummer", "Beschichtung", "Pulverbeschichtung", 640, "02.02.2024", 15],
    ["REK-2024-02", "07.03.2024", "Marktgemeinde Kirchfeld", "Handlauf", "Montage", 180, "18.03.2024", 11],
    ["REK-2024-03", "22.04.2024", "Weinbau Skoff", "Maßfehler", "Arbeitsvorbereitung", 390, "29.04.2024", 7],
    ["REK-2024-04", "11.06.2024", "Sporthotel Almblick", "Farbton", "Pulverbeschichtung", 520, "21.06.2024", 10],
    ["REK-2024-05", "03.09.2024", "Maierhofer", "Befestigung", "Montage", 260, "11.09.2024", 8],
    ["REK-2024-06", "14.11.2024", "Tischlerei Draxler", "Bohrbild", "Arbeitsvorbereitung", 310, "20.11.2024", 6],
    [],
    ["Summe", None, None, None, None, 2300, None, None],
    ["Durchschnitt Tage offen", None, None, None, None, None, None, 9.5],
    [],
    ["Kennzahl: Reklamationskosten im Verhältnis zum Umsatz der Sparte Schlosserei und Geländer (2,1 Mio. EUR): 0,11 %. Ziel laut Managementbewertung: unter 0,25 %."],
    ["Vorjahr 2023: 9 Reklamationen, Kosten 4.150 EUR."],
]), ("Nach Verursacher", [
    ["Auswertung nach Verursacher"],
    [],
    ["Verursacher", "Anzahl", "Kosten EUR"],
    ["Pulverbeschichtung", 2, 1160],
    ["Montage", 2, 440],
    ["Arbeitsvorbereitung", 2, 700],
    ["Werkstatt", 0, 0],
])], autor="S. Zmugg")

# --- Regiesätze (zwei Jahrgänge, leicht zu verwechseln) --------------------------
def regie(jahr, saetze, gueltig, anmerkung):
    f, o, s, lehr, t, anf1, anf2, km, buehne = saetze
    dok(K + f"Preislisten/Regiesaetze_{jahr}.pdf", "pdf", "\n".join(KOPF_AM) + f"""

# Regiesätze {jahr}

Gültig {gueltig}. Alle Preise in Euro ohne Umsatzsteuer. Diese Liste gilt für Arbeiten nach tatsächlichem Aufwand (Reparaturen, Störungsbehebung, Kleinaufträge ohne Angebot).

## Arbeitszeit je Stunde

| Leistung | Satz EUR |
| Facharbeiter, Monteur | {f} |
| Obermonteur | {o} |
| Geprüfter Schweißer (Arbeiten an tragenden Bauteilen) | {s} |
| Lehrling ab dem 3. Lehrjahr | {lehr} |
| Techniker, Aufmaß und Planung | {t} |

Verrechnet wird je angefangene Viertelstunde, mindestens eine Stunde je Einsatz. Die Fahrzeit gilt als Arbeitszeit.

## Zuschläge

| Anlass | Zuschlag |
| Überstunden an Werktagen nach 17 Uhr | 50 % |
| Samstag ab 12 Uhr, Sonn- und Feiertage, Nacht (20 bis 6 Uhr) | 100 % |
| Störungseinsatz außerhalb der Arbeitszeit, je Einsatz | 60,00 |

## Fahrt und Geräte

| Leistung | Einheit | Satz EUR |
| Anfahrt bis 15 km | je Einsatz | {anf1} |
| Anfahrt 15 bis 40 km | je Einsatz | {anf2} |
| darüber hinaus | je km | {km} |
| Schweißaggregat mobil | je Tag | 45,00 |
| Hubarbeitsbühne bis 12 m | je Tag | {buehne} |
| Kleinmaterial (Schrauben, Dübel, Trennscheiben) | vom Arbeitslohn | 4 % |

{anmerkung}

Material wird zum Tagespreis zuzüglich 15 % Manipulation verrechnet. Zahlungsziel 14 Tage netto.

Sankt Veit am Forst, {gueltig.split(' ')[1]}
Mag. Sabine Achleitner-Roth
""", fusszeile=FUSS_AM)


regie(2024, ("72,00", "79,00", "82,00", "42,00", "96,00", "28,00", "49,00", "0,95", "180,00"), "ab 01.01.2024 bis auf Widerruf",
      "Gegenüber 2023 wurden die Stundensätze um 6,5 % angehoben. Grundlage ist der Kollektivvertragsabschluss für das Metallgewerbe.")
regie(2025, ("76,00", "84,00", "87,00", "44,00", "102,00", "30,00", "52,00", "1,00", "195,00"), "ab 01.01.2025 bis auf Widerruf",
      "Gegenüber 2024 wurden die Stundensätze um durchschnittlich 5,8 % angehoben. Für Kunden mit Rahmenvereinbarung gelten die dort festgelegten Sätze.")


# ===========================================================================
# Lieferanten
# ===========================================================================
# --- Serie 3: Quartalspreislisten Stahlhandel Murtal -----------------------------
TRAEGER = ["IPE 120", "IPE 200", "IPE 300", "HEA 140", "HEA 200", "HEB 160", "HEB 200", "UNP 160"]
HOHL = ["Formrohr 40 x 40 x 3", "Formrohr 100 x 100 x 4", "Formrohr 120 x 120 x 5", "Formrohr 140 x 140 x 5",
        "Rundrohr 42,4 x 2,6", "Rundrohr 60,3 x 3,2"]
BLECH = ["Blech S235 3 mm", "Blech S235 5 mm", "Blech S235 10 mm", "Tränenblech 5/7", "Flachstahl 50 x 8", "Winkel 50 x 50 x 5"]
PREISE = {
    1: dict(ab="01.01.2024", bis="31.03.2024", t=[112, 109, 111, 114, 113, 116, 115, 118], h=[128, 124, 123, 123.5, 136, 133],
            b=[119, 115, 113, 131, 121, 120], schnitt=2.40, frei=600, energie=0, zeugnis=9.50,
            text="Die Preise bleiben gegenüber dem vierten Quartal 2023 unverändert."),
    2: dict(ab="01.04.2024", bis="30.06.2024", t=[116, 113, 115, 118, 117, 120, 119, 122], h=[133, 129, 128, 128.5, 141, 138],
            b=[124, 120, 118, 136, 126, 125], schnitt=2.40, frei=600, energie=0, zeugnis=9.50,
            text="Die Werke haben ihre Abgabepreise zum Quartalswechsel angehoben. Wir geben die Erhöhung nur zum Teil weiter."),
    3: dict(ab="01.07.2024", bis="30.09.2024", t=[113, 110.5, 112, 115, 114.5, 117, 116, 119.5], h=[131, 126.5, 125.5, 126, 139, 135.5],
            b=[121, 117.5, 115, 133, 123, 122.5], schnitt=2.60, frei=600, energie=18, zeugnis=11.00,
            text="Die Grundpreise sinken leicht. Neu ist der Energiezuschlag laut unserem Rundschreiben vom 12.06.2024."),
    4: dict(ab="01.10.2024", bis="31.12.2024", t=[108, 105.5, 107, 110, 109, 112, 111, 114], h=[125, 121, 119.5, 120, 133, 130],
            b=[116, 112, 110, 128, 118, 117], schnitt=2.60, frei=750, energie=18, zeugnis=11.00,
            text="Die Grundpreise sinken weiter. Wegen gestiegener Frachtkosten liefern wir erst ab einem höheren Warenwert frei Haus."),
}
for q, p in PREISE.items():
    kopf = [f"Stahlhandel Murtal GmbH · Kundenpreisliste Achleitner Metallbau (Kundennummer 10482) · {q}. Quartal 2024"]
    spalten = ["Artikel", "Güte", "Preis EUR je 100 kg", "Lagerlänge m"]
    dok(L + f"Stahlhandel_Murtal/Preisliste_2024_Q{q}.xlsx", "xlsx", blaetter=[
        ("Träger", [kopf, [f"gültig von {p['ab']} bis {p['bis']}, Preise netto ab Lager Mürzfelden"], [], spalten]
         + [[a, "S235JR", w, 12] for a, w in zip(TRAEGER, p["t"])]
         + [[], ["Aufpreis für S355J2 je 100 kg", None, 4.50, None]]),
        ("Hohlprofile", [kopf, [], spalten] + [[a, "S235JRH", w, 6 if "Rund" in a or "40 x 40" in a else 12] for a, w in zip(HOHL, p["h"])]
         + [[], ["Aufpreis für S355J2H je 100 kg", None, 5.00, None]]),
        ("Bleche und Stabstahl", [kopf, [], spalten] + [[a, "S235JR", w, 6 if "Blech" not in a and "blech" not in a else None]
                                                         for a, w in zip(BLECH, p["b"])]),
        ("Nebenkosten", [kopf, [], ["Leistung", "Einheit", "EUR"],
                         ["Sägeschnitt bis 200 mm Profilhöhe", "je Schnitt", p["schnitt"]],
                         ["Abnahmeprüfzeugnis 3.1 nach EN 10204", "je Position", p["zeugnis"]],
                         ["Energiezuschlag", "je Tonne", p["energie"]],
                         ["Mindermengenzuschlag unter 250 EUR Warenwert", "je Auftrag", 25],
                         ["Kranentladung durch unseren Fahrer", "je Lieferung", 35],
                         ["Lieferung frei Haus ab Warenwert", "EUR netto", p["frei"]],
                         [],
                         [p["text"]],
                         ["Zahlung: 30 Tage netto, binnen 14 Tagen 2 % Skonto. Zustellung nach Sankt Veit am Forst jeden Dienstag und Freitag."],
                         ["Ihr Ansprechpartner: Reinhard Stocker, Verkauf Innendienst, Durchwahl 14"]]),
    ], autor="R. Stocker")

dok(L + "Stahlhandel_Murtal/scan_0087.pdf", "scan", brief(
    MURTAL, [*EMPF[:1], "Einkauf, Herrn Jürgen Feldhofer", *EMPF[1:]], "Mürzfelden, 12.06.2024",
    "Rundschreiben an unsere Kunden: Energiezuschlag und Nebenkosten ab 1. Juli 2024",
    ["Sehr geehrter Herr Feldhofer,",
     "die Kosten für Strom und Gas in unserem Sägezentrum und in der Brennschneiderei haben sich seit 2022 mehr als verdoppelt. Wir haben diese Mehrkosten bisher selbst getragen. Das ist uns auf Dauer nicht mehr möglich.",
     "Ab 1. Juli 2024 verrechnen wir daher auf alle Lieferungen einen Energiezuschlag von 18,00 EUR je Tonne. Der Zuschlag wird auf dem Lieferschein und in der Faktura als eigene Zeile ausgewiesen. Wir überprüfen ihn vierteljährlich und senken ihn, sobald es die Tarife erlauben.",
     "Gleichzeitig passen wir zwei Nebenkosten an: Der Sägeschnitt bis 200 mm Profilhöhe kostet künftig 2,60 EUR statt 2,40 EUR, das Abnahmeprüfzeugnis 3.1 kostet 11,00 EUR statt 9,50 EUR je Position.",
     "Für Bestellungen, die wir Ihnen bis einschließlich 30. Juni 2024 schriftlich bestätigt haben, gelten die alten Bedingungen, sofern die Ware bis 31. Juli 2024 abgerufen wird. Für spätere Abrufe gilt der Zuschlag auch bei alten Bestellungen.",
     "Die Grundpreise für das dritte Quartal erhalten Sie wie gewohnt mit der Quartalsliste. So viel vorab: Sie werden leicht sinken.",
     "Wir bitten um Ihr Verständnis und danken für die langjährige gute Zusammenarbeit."],
    "Mit freundlichen Grüßen\nStahlhandel Murtal GmbH\nKarl Pichler, Verkaufsleitung"),
    stempel="EINGANG|14. Juni 2024|Einkauf", nn=True)

dok(L + "Stahlhandel_Murtal/Lieferverzug_Hohlprofile.pdf", "pdf", brief(
    AM, MURTAL_ANSCHRIFT, "Sankt Veit am Forst, 19.09.2024", "Lieferverzug zu unserer Bestellung BE-2024-0361, Nachfrist",
    ["Sehr geehrter Herr Stocker,",
     "mit unserer Bestellung BE-2024-0361 vom 21.08.2024 haben wir unter anderem 36 Stangen Formrohr 140 x 140 x 5 mm in der Güte S355J2H bestellt. Sie haben den Liefertermin 06.09.2024 schriftlich bestätigt. Geliefert wurden an diesem Tag nur die Träger und die Bleche. Die Formrohre fehlen bis heute.",
     "Auf unsere telefonischen Nachfragen am 09.09. und am 13.09. hieß es jeweils, die Ware komme „nächste Woche“ aus dem Werk. Eine verbindliche Auskunft haben wir nicht erhalten.",
     "Die Rohre sind für die Stützen eines Hallenzubaus bestimmt. Unsere Fertigung steht seit 16.09. an diesem Auftrag, zwei Schweißer sind mit Ersatzarbeiten beschäftigt. Der Montagetermin bei unserem Kunden ist mit einer Vertragsstrafe abgesichert.",
     "Wir setzen Ihnen hiermit eine Nachfrist bis Freitag, 27.09.2024. Sollte die Ware bis dahin nicht vollständig bei uns eingelangt sein, treten wir hinsichtlich der Formrohre vom Vertrag zurück und decken uns anderweitig ein. Die Mehrkosten des Deckungskaufs und den uns entstandenen Schaden würden wir Ihnen in Rechnung stellen.",
     "Uns liegt an einer Lösung. Sollten Sie die Güte S355 nicht rechtzeitig bekommen, prüfen Sie bitte, ob Sie uns ersatzweise die Abmessung 150 x 150 x 5 mm aus Ihrem Lager liefern können. Unsere Statikerin hat diese Abmessung bereits freigegeben."],
    "Mit freundlichen Grüßen\nJürgen Feldhofer\nEinkauf"), fusszeile=FUSS_AM)

# --- Verzinkerei Obersteier -------------------------------------------------------
dok(L + "Verzinkerei_Obersteier/scan_0102.pdf", "scan", "\n".join(VERZINK["kopf"]) + """

# Technische Lieferbedingungen und Hinweise für die Anlieferung

!! Ausgabe 2023, gültig für alle Aufträge ab 01.03.2023

## 1. Geltung

Diese Bedingungen gelten für alle Arbeiten, die wir im Lohn für unsere Kunden ausführen. Sie ergänzen unsere Allgemeinen Geschäftsbedingungen. Grundlage der Ausführung ist die EN ISO 1461 in der jeweils gültigen Fassung. Abweichende Anforderungen (höhere Schichtdicken, Duplex-Systeme, Sichtqualität für Architekturbauteile) sind vor der Auftragserteilung schriftlich zu vereinbaren und werden gesondert verrechnet.

Der Kunde ist für die verzinkungsgerechte Konstruktion und Fertigung seines Materials selbst verantwortlich. Wir beraten gerne schon in der Planung. Zeichnungen können an unsere Arbeitsvorbereitung gesendet werden, die Durchsicht ist kostenlos.

## 2. Anlieferung und Begleitpapiere

Jede Anlieferung braucht einen Lieferschein mit folgenden Angaben: Besteller, Kommission, Stückzahl je Position, ungefähres Gewicht, gewünschter Abholtermin, besondere Anforderungen. Material ohne Lieferschein nehmen wir an, bearbeiten es aber erst nach Klärung.

Die Warenannahme ist von Montag bis Donnerstag von 6.00 bis 15.30 Uhr und am Freitag von 6.00 bis 11.30 Uhr besetzt. Entladen wird mit unserem Stapler oder Hallenkran. Lange Profile sind auf Kanthölzern anzuliefern, damit die Gabel untergreifen kann. Kleinmaterial bitte in Gitterboxen oder gebündelt, niemals lose auf der Ladefläche.

Die übliche Durchlaufdauer beträgt fünf Arbeitstage ab Anlieferung. Für eilige Aufträge bieten wir einen Expressdienst an (48 Stunden, gegen Zuschlag laut Preisliste). Unsere Sammeltour fährt den Bezirk Murfeld jeden Dienstag und Donnerstag an.
===
## 3. Öffnungen für Zulauf, Ablauf und Entlüftung

Hohlräume müssen beim Eintauchen in die Vorbehandlungsbäder und in die Zinkschmelze vollständig geflutet und wieder entleert werden. Eingeschlossene Luft oder Flüssigkeit verdampft bei 450 Grad schlagartig. Bauteile können dabei bersten. Das gefährdet unsere Mitarbeiter und zerstört Ihr Material.

Deshalb gilt: Jeder Hohlraum braucht mindestens zwei Öffnungen, eine an der tiefsten und eine an der gegenüberliegenden Stelle. Die Öffnungen müssen von außen sichtbar sein oder am Lieferschein vermerkt werden. Rohre und Hohlprofile, die wir nicht eindeutig als geöffnet erkennen, bohren wir vor dem Verzinken an. Diesen Aufwand verrechnen wir mit 6,50 EUR je Bohrung.

!! Richtwerte für den Durchmesser der Öffnungen

| Hohlprofil, Kantenlänge oder Durchmesser | Anzahl je Ende | Durchmesser mindestens |
| bis 30 mm | 1 | 10 mm |
| über 30 bis 60 mm | 1 | 12 mm |
| über 60 bis 100 mm | 2 | 14 mm |
| über 100 bis 160 mm | 2 | 20 mm |
| über 160 bis 250 mm | 2 | 25 mm |
| über 250 mm | nach Absprache | nach Absprache |

Bei Geländern mit Füllstäben aus Rohr braucht jeder Stab oben und unten eine Bohrung zum Gurt hin. Bewährt hat sich, die Gurte vor dem Zusammenbau an den Stabpositionen zu lochen. Die Bohrungen liegen dann innen und sind später nicht sichtbar. Bitte geben Sie das am Lieferschein an („innen entlüftet“).

Kopf- und Fußplatten von Stützen sind an den Ecken freizuschneiden oder mit Bohrungen zu versehen, sonst bleiben Zinkasche und Flussmittel im Winkel hängen. Überlappende Flächen größer als 100 cm² sind umlaufend dicht zu verschweißen und mit einer Entlastungsbohrung zu versehen.

Flächige Aussteifungen, Rippen und Schotte in Trägern erhalten an den Ecken Freischnitte mit mindestens 20 mm Schenkellänge.
===
## 4. Abmessungen und Gewichte

!! Unser Zinkkessel

| Maß | Wert |
| Nutzbare Kessellänge | 12,50 m |
| Nutzbare Kesselbreite | 1,80 m |
| Nutzbare Kesseltiefe | 2,90 m |
| Tragkraft der Krananlage je Gehänge | 6,0 t |
| Schmelzetemperatur | 445 bis 455 Grad |

Bauteile, die diese Maße überschreiten, können nach Absprache in zwei Tauchgängen verzinkt werden (Doppeltauchung). Dabei entsteht im Bereich der Überlappung ein sichtbarer Streifen mit dickerem Überzug. Für Sichtbauteile ist das Verfahren nicht geeignet. Bei Doppeltauchung sind höchstens 17,00 m Bauteillänge oder 4,20 m Bauteilhöhe möglich. Der Zuschlag beträgt 30 % auf den Kilopreis.

Sperrige Konstruktionen, bei denen das Verhältnis von Gewicht zu Raumbedarf ungünstig ist (Raumfachwerke, Treppenwangen mit angeschweißten Podesten, gebogene Geländer), verrechnen wir nach Kesselbelegung und nicht nach Gewicht. Bitte fragen Sie in solchen Fällen vorher an.

## 5. Aufhängung

Jedes Bauteil muss aufgehängt werden können. Geeignet sind vorhandene Bohrungen ab 12 mm Durchmesser oder angeschweißte Ösen. Wo keine Aufhängemöglichkeit besteht, bringen wir Hilfsösen an oder hängen mit Draht. An den Kontaktstellen entstehen kleine Fehlstellen, die wir mit Zinkstaubfarbe ausbessern. Das ist nach der Norm zulässig und kein Grund zur Beanstandung.

Bauteile mit einem Stückgewicht über 2,5 t brauchen berechnete Anschlagpunkte. Der Kunde bestätigt deren Tragfähigkeit am Lieferschein.

## 6. Gewinde, Passungen und bewegliche Teile

Innengewinde und Passbohrungen setzen sich mit Zink zu. Sie sind nach dem Verzinken nachzuschneiden oder vorher mit hitzebeständigen Stopfen zu verschließen. Stopfen aus Kunststoff oder Holz sind ungeeignet. Scharniere, Bänder und Gelenke brauchen ein Spiel von mindestens 2 mm, sonst sind sie danach fest.
===
## 7. Verzug

Beim Erwärmen auf 450 Grad lösen sich Eigenspannungen, die beim Walzen, Kanten und Schweißen in das Material gekommen sind. Dadurch können sich Bauteile verziehen. Das ist ein physikalischer Vorgang und kein Fehler der Verzinkung. Für Verzug haften wir nicht.

Sie können das Risiko deutlich verringern:

1. Symmetrisch konstruieren und symmetrisch schweißen. Einseitig angeschweißte Bleche an Rahmen verziehen sich fast immer.
2. Große Unterschiede in der Materialdicke vermeiden. Als Faustregel soll das Verhältnis der Dicken in einem Bauteil nicht größer sein als 1 zu 2,5.
3. Dünne Bleche unter 3 mm nicht flächig mit Rahmen verschweißen, sondern getrennt verzinken und danach verschrauben.
4. Lange, schlanke Bauteile mit Transportaussteifungen versehen, die nach dem Verzinken entfernt werden.

## 8. Zustand der Oberfläche bei Anlieferung

Die Oberfläche muss frei sein von Farbe, Lack, Markierungen mit Ölkreide oder Lackstift, Schweißschlacke, Trennsprays auf Silikonbasis, Aufklebern und Kleberesten. Diese Stoffe lösen sich in unseren Bädern nicht. An solchen Stellen haftet kein Zink.

Finden wir bei der Eingangskontrolle Altanstriche oder Lackreste, verständigen wir Sie. Auf Wunsch strahlen wir das Material in unserer Anlage, der Preis dafür beträgt 0,35 EUR je Kilogramm. Ohne Ihre Rückmeldung binnen zwei Arbeitstagen stellen wir das Material zur Abholung bereit.

Zum Anzeichnen verwenden Sie bitte Schlagzahlen, Körnerpunkte oder wasserlösliche Stifte. Kennzeichnungsschilder aus Stahlblech (mindestens 2 mm, mit Draht befestigt) bleiben auch nach dem Verzinken lesbar.

Schweißnähte müssen durchgehend, porenfrei und frei von Schlacke sein. Aus Poren und nicht durchgeschweißten Spalten tritt nach dem Verzinken Beize aus und hinterlässt braune Fahnen. Schutzgasgeschweißte Nähte sind mit der Drahtbürste von Silikaten zu reinigen.

## 9. Stahlzusammensetzung

Der Gehalt an Silizium und Phosphor bestimmt das Aussehen und die Dicke des Überzugs. Stähle im sogenannten Sandelin-Bereich (0,03 bis 0,12 % Silizium) ergeben graue, raue und dicke Überzüge. Bestellen Sie Ihr Vormaterial mit dem Zusatz „zum Feuerverzinken geeignet“, wenn Sie Wert auf ein gleichmäßiges Aussehen legen. Unterschiedliches Aussehen von Bauteilen aus verschiedenen Stahlchargen ist kein Mangel.
===
## 10. Nacharbeit durch uns

Im Kilopreis enthalten ist das Entfernen von Zinkspitzen und Tropfnasen, soweit sie eine Verletzungsgefahr bedeuten, sowie das Ausbessern von Fehlstellen bis zu 0,5 % der Oberfläche. Nicht enthalten ist das Feinverputzen für Griffbereiche und Sichtflächen. Diese Leistung bieten wir gesondert an.

## 11. Weißrost und Lagerung

Frisch verzinkte Teile bilden bei Nässe und fehlender Durchlüftung innerhalb weniger Tage einen weißen, pulvrigen Belag (Weißrost). Er beeinträchtigt den Korrosionsschutz in der Regel nicht und verschwindet bei freier Bewitterung. Weißrost entsteht nach der Übergabe und ist kein Mangel der Verzinkung.

Lagern Sie verzinktes Material daher nicht im Gras und nicht dicht gestapelt, sondern auf Kanthölzern mit Gefälle, sodass Wasser ablaufen kann. Abdeckplanen fördern Schwitzwasser. Für den Transport im Winter gilt: Streusalz rasch mit klarem Wasser abspülen.

## 12. Prüfung und Nachweise

Wir messen die Schichtdicke stichprobenweise magnetisch nach EN ISO 2178. Auf Wunsch erhalten Sie ein Messprotokoll je Auftrag (kostenlos) oder eine Konformitätsbescheinigung nach EN ISO 1461 (12,00 EUR je Auftrag). Bitte bestellen Sie diese Nachweise mit dem Lieferschein, nachträglich können wir nicht mehr messen, wenn das Material unser Haus verlassen hat.

## 13. Beanstandungen

Bitte prüfen Sie die Ware bei der Übernahme. Offensichtliche Fehler und Fehlmengen sind am Lieferschein zu vermerken. Alle anderen Beanstandungen sind uns innerhalb von acht Werktagen nach der Übernahme schriftlich und mit Fotos anzuzeigen, und zwar bevor das Material weiterverarbeitet, beschichtet oder montiert wird. Für bereits eingebaute Teile übernehmen wir keine Aus- und Einbaukosten.

Berechtigte Beanstandungen beheben wir nach unserer Wahl durch Ausbessern oder durch Entzinken und Neuverzinken. Unsere Haftung ist mit dem Wert der Lohnarbeit für das betroffene Material begrenzt.

## 14. Abholung

Fertiges Material ist binnen zehn Arbeitstagen nach unserer Fertigmeldung abzuholen. Danach verrechnen wir ein Lagergeld von 4,00 EUR je Tonne und Tag.

Teichwiesen, im Februar 2023
Verzinkerei Obersteier GmbH
""", nn=True, pt=10.5)

dok(L + "Verzinkerei_Obersteier/Reklamation_Charge_VO-24-3381.pdf", "pdf", brief(
    AM, ["Verzinkerei Obersteier GmbH", "Betriebsleitung, Herrn Ing. Manfred Stoisser", "Zinkstraße 2", "8790 Teichwiesen"],
    "Sankt Veit am Forst, 05.08.2024", "Reklamation zu Ihrem Lieferschein VO-24-3381 vom 01.08.2024",
    ["Sehr geehrter Herr Ing. Stoisser,",
     "am 01.08.2024 haben wir von Ihrer Tour 42 Geländerfelder und 18 Pfosten zurückbekommen (unsere Kommission „Geländer Kleinaufträge KW 30“, Gewicht laut Ihrem Lieferschein 1.640 kg). Bei der Eingangskontrolle am selben Tag hat unser Qualitätsmanagement Folgendes festgestellt:",
     "Erstens: An 23 Feldern sind auf den Obergurten und Handläufen grobe Einschlüsse von Zinkasche und zahlreiche Zinkspitzen. Die Handläufe sind in diesem Zustand nicht greifbar, man verletzt sich daran. Zweitens: Sechs Felder sind in der Ebene um bis zu 14 mm verzogen und lassen sich nicht zwischen die Pfosten setzen. Drittens: Die Ware war für Dienstag, 30.07., zugesagt und kam erst am Donnerstag.",
     "Die Geländer sind für drei Privatkunden bestimmt, deren Montagetermine wir verschieben mussten. Die Handläufe haben wir inzwischen selbst nachgearbeitet, weil die Zeit drängte. Dafür sind 14 Arbeitsstunden angefallen.",
     "Wir ersuchen Sie um eine Gutschrift über diese Nacharbeit, das sind 14 Stunden zu 58,00 EUR, zusammen 812,00 EUR netto, sowie um kostenloses Richten oder Neuverzinken der sechs verzogenen Felder. Fotos und unser Prüfprotokoll liegen bei.",
     "Wir arbeiten seit vielen Jahren gut zusammen und gehen davon aus, dass es sich um einen Ausreißer handelt. Bitte teilen Sie uns dennoch mit, was die Ursache war. Wir müssen den Vorfall in unserer Lieferantenbewertung vermerken."],
    "Mit freundlichen Grüßen\nJürgen Feldhofer, Einkauf\nSandra Zmugg, Qualitätsmanagement"), fusszeile=FUSS_AM)

dok(L + "Verzinkerei_Obersteier/Dokument (4).pdf", "scan", brief(
    VERZINK, [*EMPF[:1], "Herrn Jürgen Feldhofer", *EMPF[1:]], "Teichwiesen, 13.08.2024",
    "Ihre Reklamation vom 05.08.2024, unser Lieferschein VO-24-3381",
    ["Sehr geehrter Herr Feldhofer, sehr geehrte Frau Zmugg,",
     "wir bedauern, dass Sie mit unserer Arbeit diesmal nicht zufrieden waren, und haben den Auftrag anhand unserer Aufzeichnungen und Ihrer Fotos geprüft.",
     "Zur Zinkasche: Ihre Beanstandung ist berechtigt. In der Kalenderwoche 31 war unser Kessel wegen einer Störung am Abzug zwei Schichten lang nicht ordnungsgemäß abgeschöpft. Die Asche ist beim Ausziehen an den Gurten hängen geblieben, und die Nachkontrolle hat das Material trotzdem freigegeben. Das hätte nicht passieren dürfen. Wir haben den betroffenen Schichtführer nachgeschult.",
     "Zum Verzug: Hier können wir Ihrer Ansicht nicht folgen. Die sechs Felder haben eine Füllung aus 2 mm Lochblech, die einseitig mit dem Rahmen aus Formrohr 40 x 40 x 3 mm verschweißt ist. Auf diese Bauweise weisen wir in Punkt 7 unserer Technischen Lieferbedingungen ausdrücklich hin. Wir richten die Felder gerne, soweit das möglich ist, können dafür aber keine Gewähr übernehmen.",
     "Zum Termin: Die Verspätung von zwei Tagen hängt mit derselben Störung zusammen. Wir entschuldigen uns dafür.",
     "Als Entgegenkommen schreiben wir Ihnen 60 % der geltend gemachten Nacharbeit gut, das sind 487,20 EUR netto. Die Gutschrift geht Ihnen mit getrennter Post zu. Die sechs Felder holen wir mit der Tour am Dienstag, 20.08., ab und bringen sie am Donnerstag gerichtet zurück, ohne Berechnung.",
     "Wir hoffen, dass Sie mit dieser Lösung einverstanden sind."],
    "Mit freundlichen Grüßen\nVerzinkerei Obersteier GmbH\nIng. Manfred Stoisser, Betriebsleitung"),
    guete="schlecht", nn=True, stempel="EINGANG|16. Aug. 2024|Einkauf")

dok(L + "Verzinkerei_Obersteier/Preisliste_Lohnverzinkung_2024.pdf", "pdf", "\n".join(VERZINK["kopf"]) + """

# Preisliste Lohnverzinkung 2024

Gültig ab 01.02.2024 für Achleitner Metallbau GmbH (Kundennummer 2207). Alle Preise in Euro netto je Kilogramm Verzinkungsgewicht, Ausführung nach EN ISO 1461.

| Materialgruppe | Beschreibung | Preis je kg |
| A | Schwerer Stahlbau, Materialdicke überwiegend über 6 mm (Träger, Stützen, Platten) | 0,74 |
| B | Mittlerer Stahlbau, 3 bis 6 mm (Rahmen, Wangen, Konsolen) | 0,81 |
| C | Leichter Stahlbau und Schlosserware unter 3 mm (Geländer, Gitter, Zäune) | 0,96 |
| D | Kleinteile als Schleuderware (Schrauben, Laschen, Beschläge) | 1,38 |
| E | Sperrige Konstruktionen | nach Kesselbelegung, auf Anfrage |

## Zuschläge und Nebenleistungen

| Leistung | Preis |
| Mindestauftragswert je Lieferschein | 85,00 EUR |
| Energiekostenzuschlag auf den Kilopreis | 4,5 % |
| Expressdienst, Fertigstellung binnen 48 Stunden | 25 % |
| Doppeltauchung für Überlängen | 30 % |
| Entzinken von Altmaterial | 0,42 EUR je kg |
| Strahlen bei Altanstrichen | 0,35 EUR je kg |
| Nachträgliches Anbringen von Bohrungen | 6,50 EUR je Bohrung |
| Feinverputzen von Griffbereichen | 52,00 EUR je Stunde |
| Abholung und Zustellung mit der Sammeltour (Dienstag, Donnerstag) | 48,00 EUR je Fahrt |
| Konformitätsbescheinigung nach EN ISO 1461 | 12,00 EUR je Auftrag |

## Jahresbonus

Ab einer Jahresmenge von 60 Tonnen gewähren wir einen Bonus von 2 % auf den Nettoumsatz, ab 90 Tonnen 3 %. Ihre Menge im Jahr 2023 betrug 71,4 Tonnen.

Zahlung: 21 Tage netto. Es gelten unsere Technischen Lieferbedingungen, Ausgabe 2023.

Teichwiesen, 22.01.2024
""", fusszeile=VERZINK["fuss"])

# --- Schweißtechnik Hirschmugl -----------------------------------------------------
dok(L + "Schweisstechnik_Hirschmugl/Sicherheitsdatenblatt_Ferromix_M21.pdf", "pdf", "\n".join(HIRSCHMUGL["kopf"]) + """

# Sicherheitsdatenblatt gemäß Verordnung (EG) Nr. 1907/2006

!! Handelsname: Ferromix M21 (Schutzgas zum MAG-Schweißen)
>> Überarbeitet am 15.01.2024 · Version 4.1 · SDB-Nr. 0318

## 1. Bezeichnung des Stoffes und des Unternehmens
Verdichtetes Gasgemisch aus 82 % Argon und 18 % Kohlendioxid. Verwendung: Schutzgas für das Metall-Aktivgas-Schweißen von un- und niedriglegierten Stählen. Lieferant: Schweißtechnik Hirschmugl KG, Grazer Straße 118, 8430 Lannbach. Notruf: Vergiftungsinformationszentrale 01 555 43 43.

## 2. Mögliche Gefahren
Einstufung: Gase unter Druck, verdichtetes Gas. Gefahrenhinweis H280: Enthält Gas unter Druck, kann bei Erwärmung explodieren. Das Gemisch ist nicht brennbar und nicht giftig. In hohen Konzentrationen wirkt es erstickend, weil es den Sauerstoff der Atemluft verdrängt. Erstickungsgefahr besteht vor allem in Gruben, Behältern und schlecht belüfteten Räumen. Das Gas ist schwerer als Luft und sammelt sich am Boden. Der Betroffene bemerkt das Ersticken nicht.

## 3. Zusammensetzung
| Bestandteil | CAS-Nummer | Anteil |
| Argon | 7440-37-1 | 82 % |
| Kohlendioxid | 124-38-9 | 18 % |

## 4. Erste-Hilfe-Maßnahmen
Nach Einatmen: Den Betroffenen unter Selbstschutz (umluftunabhängiges Atemschutzgerät) an die frische Luft bringen, warm und ruhig halten, Arzt rufen. Bei Atemstillstand künstlich beatmen. Haut- und Augenkontakt: keine schädliche Wirkung zu erwarten.

## 5. Maßnahmen zur Brandbekämpfung
Das Gas selbst brennt nicht. Alle Löschmittel sind geeignet. Flaschen aus dem Gefahrenbereich bringen oder aus geschützter Stellung mit Wasser kühlen. Bei Feuereinwirkung können Flaschen bersten.

## 6. Maßnahmen bei unbeabsichtigter Freisetzung
Raum räumen und für Lüftung sorgen. Tiefer liegende Räume, Keller und Kanäle nicht betreten, bevor die Atmosphäre gemessen wurde. Wenn möglich Ventil schließen.

## 7. Handhabung und Lagerung
Flaschen gegen Umfallen sichern (Kette, Bügel). Nur mit Schutzkappe transportieren. Ventile langsam öffnen. Nur Druckminderer und Schläuche verwenden, die für das Gas und den Druck (200 oder 300 bar) zugelassen sind. Lagerung an einem gut belüfteten Ort unter 50 Grad. Nicht in Fluchtwegen, Stiegenhäusern oder Durchfahrten lagern. Volle und leere Flaschen getrennt aufstellen.

## 8. Begrenzung der Exposition, persönliche Schutzausrüstung
Arbeitsplatzgrenzwert für Kohlendioxid: 5.000 ppm (Tagesmittelwert), Kurzzeitwert 10.000 ppm. Beim Schweißen in engen Räumen ist eine Absaugung oder Frischluftzufuhr vorzusehen und der Sauerstoffgehalt zu überwachen. Beim Flaschentransport Sicherheitsschuhe und Arbeitshandschuhe tragen.

## 9. Physikalische und chemische Eigenschaften
Farbloses, geruchloses Gas. Relative Dichte gegenüber Luft: 1,4. Nicht entzündbar.

## 10. bis 13. Stabilität, Toxikologie, Umwelt, Entsorgung
Unter normalen Bedingungen stabil. Keine toxikologischen Wirkungen bekannt. Kohlendioxid trägt zum Treibhauseffekt bei. Restgas nicht in geschlossene Räume ablassen. Leere Flaschen mit geschlossenem Ventil und Restdruck an den Lieferanten zurückgeben.

## 14. Angaben zum Transport
UN 1956, verdichtetes Gas, n.a.g. (Argon, Kohlendioxid), Klasse 2.2. Im Werkstattwagen nur mit Ladungssicherung und Lüftungsöffnungen befördern. Flaschen nicht im geschlossenen Fahrgastraum mitführen.

## 15. und 16. Rechtsvorschriften, sonstige Angaben
Die Angaben stützen sich auf den heutigen Stand unserer Kenntnisse. Sie stellen keine Zusicherung von Eigenschaften dar. Dieses Blatt ersetzt die Version 4.0 vom 02.03.2021. Geändert wurden die Abschnitte 7 und 14.
""", fusszeile=HIRSCHMUGL["fuss"])

dok(L + "Schweisstechnik_Hirschmugl/IMG_0457.jpg", "foto", """
>> Schweißtechnik Hirschmugl KG
>> Grazer Straße 118, 8430 Lannbach

!! LIEFERSCHEIN Nr. 2406-1187

| Kunde | Achleitner Metallbau, Kd.-Nr. 1140 |
| Datum | 11.06.2024 |
| Fahrer | Koller |

| Artikel | Menge | Leergut retour |
| Ferromix M21, Flasche 50 l, 200 bar | 6 | 5 |
| Argon 4.6, Flasche 50 l, 200 bar | 2 | 2 |
| Formiergas 95/5, Flasche 20 l | 1 | 0 |
| Drahtelektrode G3Si1 1,2 mm, Spule 18 kg | 8 | |
| WIG-Stab 1.4316 2,4 mm, Paket 5 kg | 2 | |

Flaschenbestand beim Kunden nach dieser Lieferung: 31 Stück.

Vermerk: 1 Flasche M21 mit beschädigter Schutzkappe zurückgewiesen, wird Freitag nachgeliefert.

Ware übernommen: E. Hodžić
""", nn=True, schrift="mono")

dok(L + "Schweisstechnik_Hirschmugl/Angebot_24-0719_Pulsschweissanlage.pdf", "pdf", rechnung(
    HIRSCHMUGL, "24-0719", "18.09.2024", [
        ("MIG/MAG-Pulsschweißanlage Arcus Pulse 400 W, 400 A bei 60 % Einschaltdauer, wassergekühlt, mit getrenntem Drahtvorschubkoffer", 1, "Stk", 8950.00),
        ("Schlauchpaket wassergekühlt, 4 m, mit Brenner 500 A", 1, "Stk", 640.00),
        ("Zwischenschlauchpaket 10 m für Arbeiten an großen Bauteilen", 1, "Stk", 780.00),
        ("Fahrwagen mit Flaschenhalterung für zwei Flaschen", 1, "Stk", 390.00),
        ("Einschulung der Schweißer im Haus, ein halber Tag, inkl. Kennlinien für Dünnblech und Edelstahl", 1, "pausch.", 0.00),
    ], art="Angebot", betreff="Angebot 24-0719: Pulsschweißanlage Arcus Pulse 400 W", nummer_wort="Angebotsnummer", kundennr="1140",
    vortext="Sehr geehrter Herr Ing. Wurzinger, wie bei der Vorführung am 12.09.2024 in Ihrer Werkstatt besprochen, bieten wir Ihnen die Anlage an, die Ihre Schweißer zwei Wochen lang getestet haben.",
    schluss=["## Eintausch und Lieferung",
             "Für Ihre Altanlage (Baujahr 2009) vergüten wir bei Auftragserteilung 600,00 EUR netto. Der Betrag wird von der Angebotssumme abgezogen.",
             "Sie können auch das Vorführgerät übernehmen (rund 60 Betriebsstunden, volle Garantie). In diesem Fall verringert sich der Preis der Anlage um 12 %.",
             "Lieferzeit Neugerät: drei Wochen. Garantie: drei Jahre auf die Stromquelle, ein Jahr auf Brenner und Schlauchpakete.",
             "Das Angebot gilt bis 31.10.2024. Zahlung: 30 Tage netto.",
             "", "Mit freundlichen Grüßen", "Franz Hirschmugl"]), fusszeile=HIRSCHMUGL["fuss"])

# --- Befestigungsprofi Kainz -------------------------------------------------------
dok(L + "Befestigungsprofi_Kainz/Mail_Rueckruf_Injektionsmoertel.txt", "txt", """
Von: Wolfgang Kainz <w.kainz@befestigungsprofi-kainz.example>
An: Jürgen Feldhofer <j.feldhofer@achleitner-metallbau.example>
Cc: Sandra Zmugg
Gesendet: Donnerstag, 29. August 2024 16:44
Betreff: WICHTIG: Rückruf Injektionsmörtel KM-V Plus, Charge 24-0611

Servus Jürgen,

der Hersteller hat uns heute informiert, dass beim Injektionsmörtel KM-V Plus (Kartusche 420 ml, Art.-Nr. 77420) die Charge 24-0611 fehlerhaft ist. Der Härter ist falsch dosiert. Der Mörtel bindet bei Temperaturen unter 15 Grad nur sehr langsam oder gar nicht vollständig ab. Die Lasten laut Zulassung werden dann nicht erreicht.

Laut meinen Unterlagen habt ihr am 05.08. zwei Kartons (24 Kartuschen) bekommen, davon ist ein Karton aus dieser Charge. Die Chargennummer steht am Boden der Kartusche eingeprägt.

Bitte:
1. Kartuschen der Charge 24-0611 sofort sperren und nicht mehr verarbeiten.
2. Mir sagen, wie viele noch da sind. Ich hole sie am Montag ab und schreibe sie gut.
3. Prüfen, wo ihr aus dieser Charge schon gesetzt habt. Der Hersteller schickt für solche Fälle einen Techniker, der Auszugsversuche macht. Kosten trägt der Hersteller.

Ersatz: KM-V Plus ist bis etwa Kalenderwoche 38 nicht lieferbar. Ich kann euch stattdessen den Vinylester-Mörtel VE-SF 410 ml zum selben Preis geben. Der hat die gleiche Zulassung für gerissenen Beton, aber andere Aushärtezeiten. Die Tabelle hänge ich an.

Tut mir leid für die Umstände.
LG Wolfgang

-----------------------------------------------------------------

Von: Sandra Zmugg
An: Wolfgang Kainz; Jürgen Feldhofer
Cc: Anton Gschier; Markus Prettenthaler
Gesendet: Freitag, 30. August 2024 08:15
Betreff: AW: WICHTIG: Rückruf Injektionsmörtel KM-V Plus, Charge 24-0611

Hallo Wolfgang,

im Lager sind noch 7 Kartuschen aus der Charge, die sind gesperrt und rot gekennzeichnet. 5 wurden verbraucht. Laut den Montageberichten von Toni sind sie auf zwei Baustellen verwendet worden: am 12.08. bei einem Balkongeländer in Unterforst (Familie Lechner, 16 Anker) und am 21.08. bei einem Vordach in Sankt Veit (Friseur Wallner, 8 Anker). Beide im Hochsommer bei über 25 Grad gesetzt.

Bitte den Techniker trotzdem für beide Baustellen anfordern. Bei Absturzsicherungen gehen wir kein Risiko ein. Bis zum Ergebnis sage ich den Kunden noch nichts, außer du siehst das anders.

Den Ersatzmörtel nehmen wir. Bitte 2 Kartons.

LG Sandra
""")

# --- Glas Lackner ------------------------------------------------------------------
dok(L + "Glas_Lackner/scan_0231.pdf", "scan", rechnung(
    LACKNER, "GL-24-1093", "17.06.2024", [
        ("Einscheibensicherheitsglas 8 mm, klar, 1.420 x 1.480 mm, Kanten poliert, Ecken gestoßen", 6, "Stk", 212.00),
        ("Heißlagerungstest (Heat-Soak-Test) nach EN 14179", 6, "Stk", 18.00),
        ("Klemmprofil-Dichtung EPDM schwarz, passend für Falz 20 mm", 36, "lfm", 3.20),
        ("Zustellung auf Glasbock nach Sankt Veit am Forst", 1, "pausch.", 65.00),
    ], art="Angebot", betreff="Angebot GL-24-1093: Verglasung Windschutzelemente", nummer_wort="Angebotsnummer", kundennr="3051",
    vortext="Sehr geehrter Herr Prettenthaler, zu Ihrer Anfrage vom 13.06.2024 bieten wir Ihnen für die sechs Windschutzelemente an:",
    schluss=["Lieferzeit: zwölf Arbeitstage ab Freigabe der Maße. Bitte bestätigen Sie die Glasmaße schriftlich, Zuschnitte können nicht zurückgenommen werden.",
             "Der Glasbock bleibt unser Eigentum und wird bei der nächsten Lieferung mitgenommen. Nach 30 Tagen verrechnen wir eine Miete von 2,50 EUR je Tag.",
             "Ohne Heißlagerungstest können wir für Spontanbruch durch Nickelsulfid-Einschlüsse keine Gewähr übernehmen. Für Verglasungen im öffentlich zugänglichen Bereich empfehlen wir den Test ausdrücklich.",
             "Preise gültig bis 31.07.2024. Zahlung: 14 Tage 2 % Skonto, 30 Tage netto.",
             "", "Mit freundlichen Grüßen", "Glas Lackner GmbH", "Ing. Helga Lackner-Posch"]),
    nn=True, stempel="EINGANG|18. Juni 2024")

dok(L + "Glas_Lackner/Reklamation_Glasbruch_Oktober.docx", "docx", brief(
    AM, ["Glas Lackner GmbH", "Frau Ing. Helga Lackner-Posch", "Glaserweg 9", "8480 Kirchfeld ob Murfeld"],
    "Sankt Veit am Forst, 24.10.2024", "Beschädigtes Glaselement, Ihr Lieferschein 24-5518 vom 22.10.2024",
    ["Sehr geehrte Frau Ing. Lackner-Posch,",
     "am Dienstag, 22.10.2024, hat Ihr Fahrer vier Elemente Verbundsicherheitsglas 2 x 8 mm (1.100 x 2.350 mm) für unsere Geländerverglasung zugestellt. Beim Entladen in unserem Lager in der Bahnhofstraße hat unser Lagerist gemeinsam mit Ihrem Fahrer festgestellt, dass ein Element an der unteren Ecke einen etwa 30 cm langen Riss in der äußeren Lage aufweist. Der Riss geht von einer Kantenverletzung aus. Das Element stand am Bock ganz außen, der Kantenschutz hat an dieser Stelle gefehlt.",
     "Ihr Fahrer hat den Befund am Lieferschein vermerkt und unterschrieben. Eine Kopie und drei Fotos liegen bei. Wir haben das Element nicht übernommen, es ist mit dem Bock wieder zurückgegangen.",
     "Die Gefahr ist somit nicht auf uns übergegangen. Wir ersuchen um kostenlose Ersatzlieferung bis spätestens 08.11.2024. Die Montage der Verglasung ist für die Kalenderwoche 46 eingeteilt und kann nur mit allen vier Elementen erfolgen.",
     "Es ist heuer bereits das zweite Mal, dass Glas mit Kantenschäden bei uns ankommt (siehe unsere Meldung vom 14.05.2024). Bitte sorgen Sie dafür, dass die Böcke mit vollständigem Kantenschutz beladen werden. Wir müssen solche Vorfälle in unserer jährlichen Beurteilung berücksichtigen.",
     "Für eine kurze Bestätigung des Termins danke ich im Voraus."],
    "Mit freundlichen Grüßen\nJürgen Feldhofer\nEinkauf"), fusszeile=FUSS_AM, autor="J. Feldhofer")

# --- Lackwerk Südsteiermark --------------------------------------------------------
dok(L + "Lackwerk_Suedsteiermark/Technisches_Merkblatt_TM-4410.pdf", "pdf", "\n".join(LACKWERK["kopf"]) + """

# Technisches Merkblatt TM 4410

!! Fassadenpulver PES-F 80, hochwetterfest, matt
>> Stand 03/2024

## Beschreibung
Pulverlack auf Basis gesättigter Polyesterharze für die Beschichtung von Stahl, verzinktem Stahl und Aluminium im Außenbereich. Geeignet für Fassaden, Geländer, Tore und Stahlbauteile mit hohen Anforderungen an Farbton- und Glanzbeständigkeit. Entspricht den Anforderungen für hochwetterfeste Systeme (Florida-Auslagerung drei Jahre).

## Kenndaten

| Eigenschaft | Wert |
| Glanzgrad (60 Grad) | 25 bis 35 Einheiten, matt |
| Dichte | 1,4 bis 1,6 g/cm³ je nach Farbton |
| Empfohlene Schichtdicke | 70 bis 90 µm |
| Theoretische Ergiebigkeit bei 80 µm | etwa 8 m² je kg |
| Korngröße | unter 100 µm |
| Lagerfähigkeit | 12 Monate bei höchstens 25 Grad, trocken |

## Vorbehandlung
Stahl: Strahlen auf Sa 2½, danach Zinkphosphatierung oder Grundierung mit unserem Epoxid-Zinkstaubpulver EP-Z 20. Feuerverzinkter Stahl: Sweepen (leichtes Anstrahlen) und Ausgasen bei 200 Grad über 20 Minuten, um Blasenbildung zu vermeiden. Aluminium: chromfreie Konversionsschicht.

## Verarbeitung
Auftrag elektrostatisch mit Korona- oder Tribopistole. Rückgewinnung möglich, Frischpulveranteil mindestens 30 %.

## Einbrennbedingungen

| Objekttemperatur | Haltezeit |
| 170 Grad | 25 Minuten |
| 180 Grad | 15 Minuten |
| 200 Grad | 10 Minuten |

Maßgeblich ist die Temperatur am Bauteil, nicht die Ofenluft. Bei Bauteilen mit großer Wandstärke (über 8 mm) verlängert sich die Aufheizzeit erheblich. Wir empfehlen eine Messung mit Schleppfühlern bei der ersten Charge. Zu kurzes Einbrennen führt zu schlechter Haftung und mangelnder Schlagfestigkeit, zu langes Einbrennen bei hellen Farbtönen zu Vergilbung.

## Prüfwerte (auf Stahlblech 0,8 mm, 80 µm)

| Prüfung | Norm | Ergebnis |
| Gitterschnitt | EN ISO 2409 | Gt 0 |
| Dornbiegeversuch | EN ISO 1519 | 5 mm |
| Kugelschlag | ASTM D 2794 | 2,5 Nm |
| Salzsprühtest 1.000 Stunden | EN ISO 9227 | Unterwanderung unter 1 mm |

## Reinigung und Pflege
Beschichtete Flächen mindestens einmal jährlich mit Wasser und neutralem Reinigungsmittel waschen. Keine Lösungsmittel, keine scheuernden Mittel.

Die Angaben beruhen auf Laborversuchen und entbinden den Verarbeiter nicht von eigenen Prüfungen.
""", fusszeile=LACKWERK["fuss"])

dok(L + "Lackwerk_Suedsteiermark/Mappe2.xlsx", "xlsx", blaetter=[("Tabelle1", [
    ["Lackwerk Südsteiermark, Pulverpreise für uns ab 01.03.2024 (aus dem Angebot von Herrn Tement abgetippt, JF)"],
    [],
    ["Farbton", "Qualität", "Art.-Nr.", "EUR je kg", "Gebinde kg", "Lager Bahnhofstraße kg"],
    ["RAL 7016 Anthrazitgrau matt", "PES-F 80", "4410-7016", 7.90, 20, 140],
    ["RAL 9006 Weißaluminium", "PES-F 80", "4410-9006", 8.40, 20, 60],
    ["RAL 9016 Verkehrsweiß matt", "PES-F 80", "4410-9016", 7.60, 20, 80],
    ["RAL 9005 Tiefschwarz matt", "PES-F 80", "4410-9005", 7.70, 20, 100],
    ["RAL 3000 Feuerrot", "PES-F 80", "4410-3000", 8.90, 20, 20],
    ["RAL 6005 Moosgrün", "PES-F 80", "4410-6005", 8.10, 20, 40],
    ["DB 703 Eisenglimmer", "PES-F 80 Feinstruktur", "4412-0703", 9.60, 20, 60],
    ["Zinkstaubgrundierung grau", "EP-Z 20", "2020-0001", 6.80, 25, 75],
    [],
    ["Sonderfarbtöne: ab 100 kg, Aufpreis 1,80 EUR je kg, Lieferzeit 3 Wochen"],
    ["Ab 500 kg Jahresmenge je Farbton 4 % Rabatt, ab 1.000 kg 7 %"],
    ["Frei Haus ab 200 kg, sonst 38 EUR Fracht"],
])], nn=True, autor="J. Feldhofer")

# --- Kranverleih Hödl --------------------------------------------------------------
dok(L + "Kranverleih_Hoedl/Mietpreisliste_2024.pdf", "pdf", "\n".join(HOEDL["kopf"]) + """

# Mietpreisliste 2024

Gültig ab 01.01.2024. Preise in Euro netto je Stunde, einschließlich Kranführer und Treibstoff.

| Gerät | Tragkraft, Ausladung | Preis je Stunde |
| Mobilkran 40 t | 40 t, Hauptausleger 35 m | 118,00 |
| Mobilkran 60 t | 60 t, Hauptausleger 48 m | 148,00 |
| Mobilkran 90 t | 90 t, Hauptausleger 51 m, mit Klappspitze 67 m | 205,00 |
| Lkw mit Ladekran | 8 t Nutzlast, Kran 21 m | 92,00 |
| Lkw-Arbeitsbühne 27 m | Korblast 250 kg | 68,00 |
| Anhänger-Arbeitsbühne 18 m (ohne Bediener) | Korblast 200 kg | 145,00 je Tag |

## Nebenkosten

| Leistung | Preis |
| An- und Abfahrt im Bezirk Murfeld | 95,00 pauschal |
| An- und Abfahrt außerhalb | 2,40 je km |
| Anschläger oder Einweiser | 54,00 je Stunde |
| Begleitfahrzeug für Mobilkran 90 t | 180,00 pauschal |
| Unterlagsplatten, Lastverteilung | im Preis enthalten |

## Bedingungen

Mindestverrechnung drei Stunden je Einsatz. Die Einsatzzeit zählt vom Eintreffen bis zur Abfahrt von der Baustelle, Wartezeiten eingeschlossen. Samstag Zuschlag 50 %, Sonn- und Feiertage 100 %.

Stornierung bis 14 Uhr am Vortag kostenlos, danach verrechnen wir die Mindesteinsatzzeit. Bei Wind über 50 km/h in Hakenhöhe stellt der Kranführer die Arbeit ein. Die bis dahin angefallene Zeit wird verrechnet.

Der Mieter sorgt für eine tragfähige, ebene Aufstellfläche und für die Absperrung des Schwenkbereichs. Straßensperren und Bewilligungen beantragt der Mieter. Wir helfen gerne mit dem Formular.

Stammkunden mit mehr als 150 Einsatzstunden im Vorjahr erhalten 5 % Nachlass auf die Stundensätze.
""", fusszeile=HOEDL["fuss"])

dok(L + "Kranverleih_Hoedl/IMG_1184.jpg", "foto", """
>> Kranverleih Hödl GmbH
>> Schotterweg 21, 8473 Unterforst

!! ARBEITSNACHWEIS Nr. 7741

| Mieter | Achleitner Metallbau |
| Datum | Freitag, 26.07.2024 |
| Gerät | Mobilkran 40 t |
| Kranführer | Josef Hödl jun. |
| Einsatzort | Lindegg 22, Hofstelle |

| Eintreffen | 7.00 Uhr |
| Abfahrt | 13.30 Uhr |
| Einsatzzeit | 6,5 Stunden |
| Anschläger | nein |

Bemerkung: Von 8.15 bis 9.15 Uhr Stillstand, weil zwei Ankerbolzen im Fundament nachgesetzt werden mussten. Wartezeit zählt laut Bedingungen als Einsatzzeit.

Für den Mieter: A. Gschier
""", nn=True)

# --- Brightforge Tooling (englisch) ------------------------------------------------
BF_ADDR = ["Achleitner Metallbau GmbH", "Attn. Mr Jürgen Feldhofer, Purchasing", "Industriestraße 8", "8472 Sankt Veit am Forst", "Austria"]

dok(L + "Brightforge/Quotation_Q-88217.pdf", "pdf", "\n".join(BRIGHTFORGE["kopf"]) + "\n\n" + "\n".join(BF_ADDR) + """

>> Quotation No.: Q-88217
>> Date: 14 May 2024
>> Your enquiry: e-mail of 6 May 2024
>> Sales contact: Helen Marsden

# Quotation Q-88217: Horizontal band saw BF-HBS 460

Dear Mr Feldhofer,

Thank you for your enquiry and for visiting our stand at the trade fair in April. We are pleased to quote as follows.

| Item | Description | Qty | Unit price EUR | Total EUR |
| 1 | Semi-automatic horizontal mitre band saw BF-HBS 460, cutting capacity 460 x 320 mm at 90 degrees, mitre range 60 degrees left to 45 degrees right, hydraulic vice, variable blade speed 18 to 110 m/min | 1 | 38,400.00 | 38,400.00 |
| 2 | Roller conveyor, length 3 m, load 600 kg per metre, infeed and outfeed side | 2 | 1,950.00 | 3,900.00 |
| 3 | Starter pack of bi-metal blades 5,200 x 41 x 1.3 mm (5 pcs 3/4 tpi, 5 pcs 4/6 tpi) | 1 | 620.00 | 620.00 |
| 4 | Delivery DAP Sankt Veit am Forst, Austria, including export packing | 1 | 2,150.00 | 2,150.00 |
| 5 | Commissioning and operator training on site, two days, one engineer, travel included | 1 | 2,400.00 | 2,400.00 |

>> Total excluding VAT: EUR 47,470.00

## Terms

Prices are in euro and exclude import VAT and duties, which are payable by the buyer. Delivery time is 10 to 12 weeks from receipt of order and deposit.

Payment: 30 % with order, 60 % before dispatch against notice of readiness, 10 % within 14 days after commissioning.

Warranty: 24 months from commissioning or 4,000 operating hours, whichever comes first. Wear parts (blades, brushes, guide inserts, coolant) are excluded.

The buyer provides a level concrete floor, a 400 V three-phase supply and unloading equipment with a capacity of at least 3 tonnes.

This quotation is valid until 30 June 2024 and is subject to our General Conditions of Sale, edition 2022.

Yours sincerely
Helen Marsden
Export Sales, Brightforge Tooling Ltd.
""", fusszeile=BRIGHTFORGE["fuss"])

dok(L + "Brightforge/Order_Acknowledgement.pdf", "pdf", "\n".join(BRIGHTFORGE["kopf"]) + "\n\n" + "\n".join(BF_ADDR) + """

>> Sales order No.: SO-51064
>> Date: 6 June 2024
>> Your purchase order: BE-2024-0303 dated 3 June 2024

# Order acknowledgement

Dear Mr Feldhofer,

Thank you for your order, which we confirm as follows.

| Item | Description | Qty | Total EUR |
| 1 | Horizontal mitre band saw BF-HBS 460, serial number HBS460-2417 | 1 | 38,400.00 |
| 2 | Roller conveyor 3 m | 2 | 3,900.00 |
| 3 | Starter pack of bi-metal blades, 10 pcs | 1 | 620.00 |
| 4 | Delivery DAP Sankt Veit am Forst | 1 | 2,150.00 |
| 5 | Commissioning and operator training, two days | 1 | 2,400.00 |

>> Order value excluding VAT: EUR 47,470.00

## Schedule

| Milestone | Date |
| Deposit of 30 % (EUR 14,241.00) due | on receipt of this acknowledgement |
| Factory acceptance test | week 34 |
| Notice of readiness, second payment of 60 % (EUR 28,482.00) due | week 34 |
| Dispatch from Sheffield | week 35 |
| Planned arrival in Sankt Veit am Forst | 2 September 2024 |
| Commissioning and training | 4 and 5 September 2024 |

You are welcome to attend the factory acceptance test. Please let us know by the end of July if you wish to do so.

The machine will be painted in our standard colour (RAL 5010 blue with RAL 7035 light grey guards) as agreed. The control panel and all warning labels will be supplied in German.

Please check this acknowledgement carefully and notify us of any discrepancy within five working days.

Kind regards
Helen Marsden
Export Sales
""", fusszeile=BRIGHTFORGE["fuss"])

dok(L + "Brightforge/Nachricht.txt", "txt", """
From: Helen Marsden <h.marsden@brightforge-tooling.example>
To: Juergen Feldhofer
Cc: Thomas Wurzinger
Sent: Tuesday, 3 September 2024 10:22
Subject: RE: Where is our band saw? PO BE-2024-0303

Dear Juergen,

I am very sorry about the delay and I understand your frustration, especially as our engineer was already booked for tomorrow.

Here is what happened. The truck left Sheffield on 27 August as planned. At the EU border the consignment was stopped because the export declaration showed the wrong commodity code for the roller conveyors. They had been declared together with the saw under one code. Customs asked for a corrected declaration and a separate certificate of origin for the conveyors. Our forwarder only told us on Friday afternoon.

The corrected papers were filed yesterday. The forwarder expects release within five to eight working days. A realistic arrival date in Sankt Veit is therefore between 16 and 19 September. I will confirm as soon as the truck is moving again.

Commissioning: I have provisionally rebooked Daniel Whitcombe for 23 and 24 September. Please confirm that these dates suit your workshop.

As a gesture of goodwill we will add a second starter pack of blades (10 pcs) free of charge, and we will not charge the rebooking fee for the engineer's flights.

Once again, my apologies.

Kind regards
Helen

-----------------------------------------------------------------

From: Juergen Feldhofer
To: Helen Marsden
Cc: Thomas Wurzinger
Sent: Tuesday, 3 September 2024 08:05
Subject: Where is our band saw? PO BE-2024-0303

Dear Helen,

the saw was due here yesterday. Nothing has arrived and your forwarder does not answer the phone. We have paid 90 % of the price and our old saw has already been sold and collected. At the moment we are cutting beams with an angle grinder, which is not funny.

Please tell me today where the machine is and when it will arrive.

Regards
Juergen Feldhofer
Purchasing, Achleitner Metallbau GmbH
""", nn=True)

dok(L + "Brightforge/scan_0299.pdf", "scan", "\n".join(BRIGHTFORGE["kopf"]) + "\n\n" + "\n".join(BF_ADDR[:1] + ["Attn. Mr Thomas Wurzinger, Technical Manager"] + BF_ADDR[2:]) + """

>> Sheffield, 14 February 2025
>> Our ref.: WC-2025-0112
>> Machine: BF-HBS 460, serial number HBS460-2417

!! Warranty claim: failure of the bow feed drive

Dear Mr Wurzinger,

Thank you for your report of 10 February and for the video, which was very helpful.

Our service department has reviewed the fault log you sent. The servo drive of the bow feed shows repeated overcurrent trips followed by an encoder error. This points to a defective drive unit and not to incorrect operation. The machine has run 1,140 hours and was commissioned less than five months ago, so the failure is clearly within the warranty period.

We accept your claim. A replacement drive unit (part number 460-7731) was dispatched to you today by express courier, free of charge. You should receive it within three working days. Fitting instructions are enclosed with the part. The exchange takes about two hours and can be done by your own electrician. Daniel Whitcombe will assist by telephone or video call if required.

Please note two points:

1. Under our warranty terms we supply parts free of charge, but we do not cover labour or travel costs for third-party technicians.

2. The faulty unit remains our property. Please return it within 30 days using the prepaid label in the parcel. If we do not receive it by then, we will have to invoice the part at the list price of EUR 1,180.00.

Until the new unit is fitted you can continue to use the saw in manual feed mode, as described in section 6 of the operating manual.

We apologise for the inconvenience.

Yours sincerely
Priya Nair
After-Sales Service, Brightforge Tooling Ltd.
""", nn=True, stempel="EINGANG|19. Feb. 2025|Technik")

dok(L + "Brightforge/BF-HBS-460_Operating_Manual.pdf", "pdf", """
>> Brightforge Tooling Ltd., Sheffield

# BF-HBS 460 Horizontal Mitre Band Saw

!! Operating Manual, original instructions, edition 3 (2024)

Keep this manual with the machine. Read it completely before installing, operating or servicing the saw.

## 1. Technical data

| Feature | Value |
| Cutting capacity at 90 degrees, round | 320 mm |
| Cutting capacity at 90 degrees, rectangular | 460 x 320 mm |
| Cutting capacity at 45 degrees right | 320 x 300 mm |
| Cutting capacity at 60 degrees left | 220 x 200 mm |
| Blade dimensions | 5,200 x 41 x 1.3 mm |
| Blade speed, infinitely variable | 18 to 110 m/min |
| Main motor | 4.0 kW |
| Hydraulic pump motor | 0.75 kW |
| Coolant pump | 0.12 kW |
| Working height | 780 mm |
| Machine weight without conveyors | 1,850 kg |
| Footprint (length x width x height) | 2,900 x 1,450 x 2,100 mm |
| Noise level at operator position | 78 dB(A) when cutting solid mild steel |

## 2. Intended use

The saw is designed for cutting steel, stainless steel and non-ferrous metals in the form of bars, sections and tubes. It must not be used for wood, plastics that melt, magnesium or any material that produces hazardous dust. The saw operates in a semi-automatic cycle: the operator positions and clamps the material and starts the cut, the bow feeds down under hydraulic control and returns to the upper position when the cut is finished.

Any use beyond this is considered improper. The manufacturer is not liable for resulting damage.

## 3. Scope of supply

Machine with control panel, hydraulic vice, chip brush, coolant system, one blade fitted, set of tools, this manual, declaration of conformity. Roller conveyors and length stops are optional accessories.
===
## 4. Safety

!! General rules

Only trained persons over 18 may operate the saw. Apprentices may work on the machine under supervision. Wear safety shoes, close-fitting clothing and eye protection. Do not wear gloves while the blade is running. Gloves are required when changing the blade.

Never reach into the cutting area while the blade is moving. Remove offcuts only when the bow is in the upper position and the blade has stopped. Long workpieces must be supported on roller conveyors over their full length. A bar that tips after the cut can cause serious injury.

!! Guards and safety devices

| Device | Function | Check |
| Blade guard on the bow | covers the blade outside the cutting zone | daily, visual |
| Wheel covers with interlock switch | machine stops when a cover is opened | weekly, functional test |
| Emergency stop on the control panel | stops all drives | weekly, functional test |
| Blade breakage monitor | stops the drive when the blade breaks or slips | monthly |
| Vice pressure switch | prevents cutting when the material is not clamped | monthly |

Never bypass or remove safety devices. If a device is defective, lock the main switch and inform the person responsible.

!! Residual risks

Sharp teeth when handling blades. Hot chips and workpieces after cutting. Slippery floor from coolant. Crushing between the bow and the workpiece when lowering the bow in set-up mode.

!! Lockout

Before maintenance, blade changes and cleaning inside the covers: turn the main switch to 0 and secure it with a padlock. Lower the bow fully or support it mechanically. The hydraulic system may still be under pressure. Release it with the hand valve at the pump unit.
===
## 5. Installation

!! Transport

Lift the machine only at the four marked lifting points using a spreader beam or with a forklift under the base frame (fork length at least 1,200 mm). The bow must be lowered and locked with the transport bracket. Do not lift at the bow, the control panel or the vice.

!! Location and foundation

The saw requires a level concrete floor with a load capacity of at least 1,500 kg/m². A special foundation is not necessary. Fix the base frame with four M16 anchor bolts and align it with the levelling screws to within 0.2 mm per metre in both directions. Leave at least 800 mm clear on the operator side and 600 mm at the rear for maintenance. Align the roller conveyors with the vice table using a straightedge. They must be 1 mm lower than the table, never higher.

!! Electrical connection

| Supply | 400 V, three-phase, 50 Hz, with neutral and earth |
| Connected load | 5.2 kW |
| Fuse | 16 A slow-blow |
| Cable cross-section | at least 5 x 2.5 mm² |

The connection must be made by a qualified electrician. Check the direction of rotation of the hydraulic pump before first use: the arrow on the motor housing shows the correct direction. If the pump runs backwards for more than a few seconds it will be damaged. Swap two phases at the plug if necessary.

!! First filling

The hydraulic tank is delivered filled. Fill the coolant tank (capacity 45 litres) with a water-miscible cutting fluid mixed at a ratio of 1 part concentrate to 10 parts water. Always add the concentrate to the water, not the other way round.

!! Commissioning check

Run the blade at the lowest speed for ten minutes without cutting. Check blade tracking: the back of the blade should run about 1 mm clear of the wheel flange. Run in every new blade with half the normal feed rate for the first 300 cm² of cut area.
===
## 6. Operation

!! Control panel

The panel shows blade speed, feed pressure, cutting time and the hour counter. The selector switch has three positions: SET-UP (bow moves only while the button is held), MANUAL (bow feed by hand valve) and SEMI-AUTO (full cycle). In MANUAL mode the servo feed is bypassed. Use this mode for bundle cutting of thin-walled tubes and as a fallback if the feed drive is out of service.

!! Choosing blade speed and tooth pitch

| Material | Blade speed m/min | Tooth pitch for solid sections | Tooth pitch for tubes and profiles up to 5 mm wall |
| Structural steel S235, S355 | 60 to 80 | 3/4 tpi | 5/8 tpi |
| Tool steel, heat-treated steel | 30 to 45 | 3/4 tpi | 4/6 tpi |
| Stainless steel 1.4301, 1.4404 | 25 to 40 | 3/4 tpi | 4/6 tpi |
| Aluminium and alloys | 90 to 110 | 2/3 tpi | 4/6 tpi |
| Copper, brass | 70 to 90 | 3/4 tpi | 5/8 tpi |

As a rule, at least three and not more than 24 teeth should be in the cut at any time. Too few teeth strip, too many clog and the blade wanders.

!! Mitre cuts

Release the clamping lever, swivel the bow to the required angle on the scale and lock it again. There are fixed stops at 0, 45 right and 60 left. For angles beyond 45 degrees left, move the vice jaw to the second position. Check the angle with a test cut before a production run. The scale is accurate to 0.25 degrees.

!! Cutting cycle

1. Place the material against the fixed jaw and set the length stop.
2. Close the vice. The pressure gauge should show 25 to 35 bar for solid material and 12 to 18 bar for thin-walled tubes.
3. Set the blade guide arm as close to the material as possible.
4. Select blade speed and feed rate, switch on the coolant.
5. Press START. The bow lowers, cuts and returns automatically.

!! Coolant

Check the concentration weekly with a refractometer (target 8 to 10 %). Coolant that is too thin causes rust on the machine and short blade life. Top up with a mixture, not with plain water.
===
## 7. Maintenance

Regular maintenance is a condition of the warranty. Record all work in the service log at the back of this manual.

| Interval | Work |
| Daily | Remove chips from the vice, the blade guides and the chip tray. Check the coolant level. Check the chip brush: it must touch the teeth lightly |
| Weekly | Clean the wheel housings. Test emergency stop and cover interlocks. Check blade tension: the gauge must be in the green zone (280 to 300 N/mm²) |
| Monthly | Grease the pivot bearing of the bow and the vice slideways (two strokes of lithium grease each). Check the carbide guide inserts for wear, replace if the play exceeds 0.1 mm |
| Every 500 operating hours | Change the coolant completely and clean the tank. Check the hydraulic oil level in the sight glass. Check the drive belt tension |
| Every 2,000 operating hours or every two years | Change the hydraulic oil (18 litres, ISO VG 46) and the return filter. Change the gearbox oil (2.5 litres, ISO VG 220) |
| Every 4,000 operating hours | Inspection by a Brightforge service engineer recommended: wheel bearings, gearbox, hydraulic cylinders, electrical cabinet |

!! Changing the blade

Lock out the machine. Open both wheel covers. Release the blade tension with the handwheel until the blade is slack. Wearing gloves, pull the blade out of the guides first, then off the wheels. Fit the new blade with the teeth pointing in the cutting direction (towards the fixed vice jaw). Tension until the gauge is in the green zone. Close the covers, run the blade briefly and check the tracking.

Release the blade tension if the saw is not used for more than two days. This prolongs the life of the blade and of the wheel bearings.

!! Disposal

Used coolant, hydraulic oil and oily chips are hazardous waste. Dispose of them through a licensed contractor. Do not pour coolant into the drain.
===
## 8. Troubleshooting

| Fault | Possible cause | Remedy |
| Cut is not square | Blade worn on one side, guide arm too far from the material, feed too high | Change blade, move guide arm closer, reduce feed |
| Blade breaks early | Tension too high or too low, guide inserts worn, tooth pitch too coarse for thin sections | Check tension and inserts, choose finer pitch |
| Teeth strip | New blade not run in, material not clamped firmly, too few teeth in the cut | Run in, increase vice pressure, choose finer pitch |
| Bow does not lower | Vice pressure switch not actuated, feed valve closed, selector in SET-UP | Clamp material, open feed valve, select mode |
| Feed drive error E-41 or E-43 | Overcurrent or encoder fault of the servo drive | Switch off for one minute and restart. If the error returns, use MANUAL mode and contact service |
| Hydraulic pump is noisy | Oil level low, wrong direction of rotation, return filter clogged | Top up, check rotation, change filter |
| Coolant foams | Concentration too high, water too soft | Dilute, add anti-foam agent |

## 9. Spare parts and service

When ordering spare parts, always quote the machine type and the serial number from the type plate on the base frame. Common wear parts:

| Part | Part number |
| Carbide guide insert, set of 4 | 460-2210 |
| Chip brush | 460-2304 |
| Return filter, hydraulic | 460-5108 |
| Drive belt | 460-3120 |
| Bow feed drive unit, complete | 460-7731 |

Service hotline: +44 114 555 0190, Monday to Friday 8 am to 5 pm UK time. E-mail: service@brightforge-tooling.example

## 10. Warranty

The warranty period is 24 months from commissioning or 4,000 operating hours, whichever comes first. It covers defects in material and workmanship. It does not cover wear parts, damage caused by improper use, lack of maintenance or unauthorised modifications.

## 11. Declaration of conformity

Brightforge Tooling Ltd. declares that the machine BF-HBS 460 complies with the Machinery Directive 2006/42/EC and the EMC Directive 2014/30/EU. Harmonised standard applied: EN ISO 16093 (sawing machines for cold metal).

Sheffield, January 2024
""", fusszeile="BF-HBS 460 Operating Manual · Edition 3 · Brightforge Tooling Ltd.")

# --- Lieferantenbewertung ----------------------------------------------------------
dok(L + "Bewertung/Lieferantenbewertung_2024.pdf", "pdf", "\n".join(KOPF_AM) + """

# Lieferantenbewertung 2024

!! Bericht des Einkaufs an die Geschäftsführung
>> Erstellt: Jürgen Feldhofer, Sandra Zmugg · 17.01.2025
>> Bewertungszeitraum: 01.01. bis 31.12.2024

## 1. Zweck

Die ISO 9001 und die EN 1090 verlangen, dass wir Lieferanten, deren Leistung in unsere Produkte eingeht, regelmäßig beurteilen. Dieser Bericht fasst die Beurteilung für das abgelaufene Kalenderjahr zusammen. Er ist Grundlage für die Managementbewertung im Februar und für die Jahresgespräche mit den Lieferanten.

Beurteilt werden alle Lieferanten mit einem Einkaufsvolumen über 15.000 EUR im Jahr sowie alle Lieferanten, deren Leistung für die Tragsicherheit oder den Korrosionsschutz maßgeblich ist, unabhängig vom Volumen. Im Jahr 2024 waren das acht Lieferanten. Steuerberatung, Versicherung, Bank und Energieversorger sind nicht Gegenstand dieser Beurteilung.

## 2. Verfahren

Die Punkte werden aus den Aufzeichnungen des Jahres ermittelt und nicht geschätzt: aus den Wareneingangsprotokollen, den Abweichungsmeldungen, den bestätigten und tatsächlichen Lieferterminen laut Bestellbuch sowie aus den Reklamationen. Für Preis und Service geben Einkauf, Werkstattleitung und Projektleitung gemeinsam eine Einschätzung ab.

| Kriterium | Höchstpunkte | Grundlage |
| Qualität | 40 | Anteil der Lieferungen ohne Abweichung, Schwere der Abweichungen, vollständige Prüfzeugnisse |
| Termintreue | 30 | Anteil der Lieferungen zum bestätigten Termin (Toleranz ein Werktag) |
| Preis und Konditionen | 15 | Preisniveau im Vergleich, Zahlungsziel, Nebenkosten |
| Service und Erreichbarkeit | 15 | Reaktion auf Anfragen und Reklamationen, Beratung, Kulanz |

## 3. Einstufung

| Klasse | Punkte | Folge |
| A | 85 bis 100 | bevorzugter Lieferant, keine Maßnahmen |
| B | 70 bis 84 | geeigneter Lieferant, Gespräch über die Schwachstellen |
| C | unter 70 | bedingt geeignet, schriftliche Maßnahmenvereinbarung, Aufbau einer zweiten Bezugsquelle |

Wer zwei Jahre hintereinander in Klasse C liegt, wird gesperrt. Über Ausnahmen entscheidet die Geschäftsführung.
===
## 4. Ergebnis im Überblick

| Lieferant | Qualität | Termin | Preis | Service | Summe 2024 | Klasse | Summe 2023 |
| Stahlhandel Murtal GmbH | 36 | 22 | 12 | 12 | 82 | B | 88 |
| Verzinkerei Obersteier GmbH | 30 | 24 | 12 | 13 | 79 | B | 86 |
| Schweißtechnik Hirschmugl KG | 38 | 29 | 11 | 14 | 92 | A | 91 |
| Befestigungsprofi Kainz e.U. | 37 | 27 | 13 | 14 | 91 | A | 89 |
| Glas Lackner GmbH | 30 | 17 | 11 | 10 | 68 | C | 81 |
| Lackwerk Südsteiermark GmbH | 37 | 28 | 11 | 13 | 89 | A | 87 |
| Brightforge Tooling Ltd. | 35 | 18 | 12 | 12 | 77 | B | neu |
| Kranverleih Hödl GmbH | 38 | 28 | 10 | 14 | 90 | A | 90 |

Vier Lieferanten liegen in Klasse A, drei in Klasse B, einer in Klasse C. Gegenüber dem Vorjahr haben sich drei Lieferanten verschlechtert. Der Durchschnitt aller Lieferanten beträgt 83,5 Punkte (2023: 87,4 Punkte ohne den inzwischen ausgelisteten Schraubengroßhandel Petz).

## 5. Einkaufsvolumen

| Lieferant | Volumen 2024 EUR netto | Anzahl Lieferungen | davon mit Abweichung |
| Stahlhandel Murtal GmbH | 412.300 | 61 | 5 |
| Verzinkerei Obersteier GmbH | 96.800 | 74 | 9 |
| Schweißtechnik Hirschmugl KG | 41.200 | 38 | 1 |
| Befestigungsprofi Kainz e.U. | 33.600 | 112 | 3 |
| Glas Lackner GmbH | 58.900 | 13 | 4 |
| Lackwerk Südsteiermark GmbH | 27.400 | 19 | 1 |
| Brightforge Tooling Ltd. | 47.470 | 1 | 1 |
| Kranverleih Hödl GmbH | 38.700 | 44 | 1 |

Das gesamte bewertete Volumen beträgt 756.370 EUR. Mehr als die Hälfte entfällt auf den Stahlhandel. Diese Abhängigkeit ist bekannt und wurde in der Managementbewertung 2023 als vertretbar eingestuft, weil im Umkreis von 80 km zwei weitere Händler mit vergleichbarem Lager erreichbar sind.

Die folgenden Abschnitte begründen die Punkte je Lieferant.
===
## 6. Einzelbeurteilung: Stahl und Korrosionsschutz

!! Stahlhandel Murtal GmbH (82 Punkte, Klasse B, Vorjahr A)

Qualität: Von 61 Lieferungen waren 56 ohne Abweichung. Dreimal fehlten Abnahmeprüfzeugnisse 3.1 und mussten nachgefordert werden, einmal wurde eine Stange zu wenig geliefert, einmal S235 statt S355 (am Wareneingang erkannt, nicht verbaut). Die Maßhaltigkeit der Zuschnitte war durchwegs in Ordnung.

Termintreue: 49 von 61 Lieferungen kamen zum bestätigten Termin. Ins Gewicht fällt der Verzug bei den Hohlprofilen im September, der unsere Fertigung fast zwei Wochen aufgehalten hat. Erst nach einer schriftlichen Nachfrist wurde eine Ersatzabmessung geliefert. Die Auskünfte des Innendienstes waren in dieser Zeit unverbindlich.

Preis: Im Vergleich mit zwei eingeholten Gegenangeboten liegt Murtal im Mittel um 1,5 % günstiger. Der im Juli eingeführte Energiezuschlag und die höheren Nebenkosten haben das Bild etwas getrübt.

Service: Fachlich gute Beratung, feste Ansprechperson. Abzug wegen der Kommunikation im Verzugsfall.

!! Verzinkerei Obersteier GmbH (79 Punkte, Klasse B, Vorjahr A)

Qualität: Neun von 74 Lieferungen hatten Abweichungen, das sind doppelt so viele wie im Vorjahr. Schwerwiegend war die Charge von Anfang August mit Zinkasche und Zinkspitzen an Handläufen, die wir selbst nacharbeiten mussten. Die übrigen Abweichungen betrafen Zinkläufer, zwei verzogene Rahmen und einmal vertauschte Kommissionen.

Termintreue: 62 von 74 Lieferungen pünktlich. Die Sammeltour am Dienstag und Donnerstag funktioniert verlässlich, Verspätungen entstanden fast nur im Sommer.

Preis: Unverändert seit Februar, Jahresbonus von 2 % wurde erreicht (Jahresmenge 68,2 Tonnen).

Service: Die Betriebsleitung hat auf die Reklamation rasch und sachlich geantwortet und 60 % unserer Nacharbeit übernommen. Die kostenlose Durchsicht von Zeichnungen haben wir dreimal genutzt.

Anmerkung des Qualitätsmanagements: Ein Wechsel ist nicht sinnvoll. Die nächste Verzinkerei mit ausreichend großem Kessel ist 140 km entfernt. Wir verstärken stattdessen befristet unsere Eingangskontrolle (siehe Abschnitt 9).
===
## 7. Einzelbeurteilung: Zukaufteile und Betriebsstoffe

!! Schweißtechnik Hirschmugl KG (92 Punkte, Klasse A)

Qualität: Eine Abweichung bei 38 Lieferungen (Flasche mit beschädigter Schutzkappe, vom Werkstattleiter zurückgewiesen). Alle Zusatzwerkstoffe kamen mit Zeugnis 2.2 beziehungsweise 3.1. Termintreue: Zustellung jeden Dienstag und nach Abruf, keine einzige Verspätung, die zu einem Stillstand geführt hätte. Preis: Die Flaschenmiete wurde im Frühjahr angehoben, sie liegt jetzt über dem Angebot eines Mitbewerbers. Service: Leihgerät binnen vier Stunden bei Ausfall einer Stromquelle, kostenlose Vorführung der Pulsanlage über zwei Wochen.

!! Befestigungsprofi Kainz e.U. (91 Punkte, Klasse A)

Qualität: Drei Abweichungen bei 112 Lieferungen, durchwegs Verwechslungen bei Schraubenlängen. Den Rückruf einer Mörtelcharge im August hat Herr Kainz vorbildlich abgewickelt: Information am selben Tag, Abholung der gesperrten Ware, Organisation der Auszugsversuche auf zwei Baustellen. Die Versuche haben die geforderten Lasten bestätigt. Termintreue: Lagerware am selben oder nächsten Tag. Preis: Für Normteile günstig, für zugelassene Ankersysteme marktüblich. Service: sehr gut, auch am Samstagvormittag erreichbar.

!! Glas Lackner GmbH (68 Punkte, Klasse C, Vorjahr B)

Qualität: Vier von 13 Lieferungen mit Abweichung. Zweimal kamen Elemente mit beschädigten Kanten an (Mai und Oktober), einmal stimmte ein Maß nicht (1.840 statt 1.480 mm, Zahlendreher beim Lieferanten), einmal fehlte der Nachweis des Heißlagerungstests. Glas mit Kantenschäden darf in Absturzsicherungen nicht eingebaut werden. Jede dieser Lieferungen hat eine Montage verschoben.

Termintreue: Nur sieben von 13 Lieferungen kamen zum bestätigten Termin. Die Lieferzeiten haben sich nach Auskunft des Lieferanten verlängert, seit der Vorspannofen im Frühjahr drei Wochen ausgefallen ist und ein Rückstau abgearbeitet wird. Bestätigte Termine wurden mehrmals erst am Vortag abgesagt.

Preis: Im Mittelfeld. Die Miete für Glasböcke nach 30 Tagen wurde uns dreimal verrechnet, obwohl die Abholung am Lieferanten lag.

Service: Die technische Beratung durch Frau Ing. Lackner-Posch ist gut. Die Auftragsabwicklung ist seit dem Abgang einer langjährigen Sachbearbeiterin im März unzuverlässig, Rückrufe bleiben aus.

Der Lieferant fällt damit erstmals in Klasse C. Die Maßnahmen stehen in Abschnitt 9.

!! Lackwerk Südsteiermark GmbH (89 Punkte, Klasse A)

Qualität: Eine Abweichung (Karton mit falschem Etikett, Farbton laut Chargenprotokoll richtig). Die Farbtonkonstanz zwischen den Chargen ist sehr gut. Termintreue: Lagerfarbtöne binnen drei Tagen, Sonderfarbtöne wie zugesagt in drei Wochen. Preis: höher als bei Importware, dafür mit Anwendungstechnik vor Ort. Service: Herr Tement hat im Jänner die Ofenkurve unserer neuen Kabine mit Schleppfühlern vermessen und die Einbrennzeiten für dickwandige Teile mit uns festgelegt.
===
## 8. Einzelbeurteilung: Maschinen und Dienstleistungen

!! Brightforge Tooling Ltd., Sheffield (77 Punkte, Klasse B, Erstbeurteilung)

Im Juni haben wir bei Brightforge die Bandsäge BF-HBS 460 bestellt. Es war unser erster Kauf bei diesem Hersteller und der erste Maschinenkauf außerhalb der EU.

Qualität: Die Maschine entspricht der Bestellung, die Schnittgenauigkeit ist besser als zugesagt. Bedienfeld und Warnschilder sind deutsch, die Betriebsanleitung liegt jedoch nur in englischer Sprache vor. Eine Übersetzung wurde zugesagt und bis Jahresende nicht geliefert. Für die Unterweisung der Mitarbeiter haben wir die wichtigsten Abschnitte selbst übersetzt.

Termintreue: Die Säge kam 17 Tage nach dem bestätigten Termin an. Ursache war eine fehlerhafte Ausfuhranmeldung des Herstellers, die Sendung stand an der EU-Grenze. Unsere alte Säge war zu diesem Zeitpunkt schon verkauft. Für künftige Käufe halten wir fest: Die Altmaschine wird erst abgegeben, wenn die neue in Betrieb ist.

Preis: Rund 10 % unter dem günstigsten Angebot aus dem Inland, bei besserer Ausstattung. Einfuhrabgaben und der Aufwand für die Verzollung sind dabei berücksichtigt.

Service: Freundlich und bemüht, als Ausgleich für die Verspätung gab es ein zweites Paket Sägebänder. Ersatzteile kommen per Kurier aus England und brauchen erfahrungsgemäß sechs bis neun Werktage einschließlich Zoll. Ein Servicetechniker im Inland steht nicht zur Verfügung.

Folgerung: Damit ein Ausfall die Fertigung nicht über eine Woche lahmlegt, legen wir die Teile mit dem höchsten Ausfallrisiko selbst auf Lager: einen Satz Hartmetall-Führungseinsätze, einen Antriebsriemen, einen Rücklauffilter und zwei Sägebänder je Zahnteilung. Dafür sind 2.400 EUR im Budget 2025 vorgesehen. Die Liste hat Herr Hodžić mit dem Hersteller abgestimmt.

!! Kranverleih Hödl GmbH (90 Punkte, Klasse A)

Qualität: 44 Einsätze, eine Abweichung (Kran kam mit zu kurzem Ausleger, weil wir die Ausladung falsch angegeben hatten, daher ohne Punkteabzug bei der Qualität, aber mit Vermerk). Die Kranführer kennen unsere Monteure und unsere Arbeitsweise. Termintreue: Zweimal kam der Kran mehr als eine halbe Stunde zu spät, beide Male nach einem vorhergehenden Einsatz, der länger gedauert hat. Preis: Die Stundensätze liegen etwa 8 % über jenen eines Mitbewerbers aus Graz, dessen Anfahrt aber deutlich teurer ist. Wartezeiten werden strikt verrechnet. Service: kurzfristige Einsätze fast immer möglich, Hilfe bei Straßensperren.
===
## 9. Maßnahmen und Beschlüsse

Die folgenden Maßnahmen wurden am 17.01.2025 mit der kaufmännischen Leitung und dem technischen Leiter abgestimmt.

| Nr. | Lieferant | Maßnahme | Zuständig | Termin |
| 1 | Glas Lackner | Lieferantengespräch mit der Geschäftsführung des Lieferanten, schriftliche Maßnahmenvereinbarung (Kantenschutz, Terminbestätigung, feste Ansprechperson) | Feldhofer, Prettenthaler | 28.02.2025 |
| 2 | Glas Lackner | Zweite Bezugsquelle für Sicherheitsglas aufbauen, Probeauftrag bei einem weiteren Hersteller | Feldhofer | 30.04.2025 |
| 3 | Verzinkerei Obersteier | Vollständige Eingangskontrolle aller Geländer und Handläufe für drei Monate, danach wieder Stichprobe | Zmugg | 30.04.2025 |
| 4 | Stahlhandel Murtal | Projektbestellungen über 10.000 EUR nur mehr mit bestätigtem Fixtermin und vereinbarter Vertragsstrafe | Feldhofer | ab sofort |
| 5 | Stahlhandel Murtal | Halbjährlich ein Vergleichsangebot bei einem zweiten Händler einholen | Feldhofer | Juni, Dezember |
| 6 | Brightforge | Ersatzteilpaket bestellen, deutsche Betriebsanleitung einfordern | Hodžić, Feldhofer | 31.03.2025 |
| 7 | Hirschmugl | Flaschenmiete nachverhandeln, Flaschenbestand von 31 auf 26 Stück senken | Feldhofer, Hodžić | 31.03.2025 |
| 8 | alle | Ergebnis der Beurteilung jedem Lieferanten schriftlich mitteilen | Feldhofer | 14.02.2025 |

## 10. Ausblick

Für 2025 nehmen wir zwei Lieferanten neu in die Beurteilung auf: den Laserschneidbetrieb, mit dem wir seit Herbst zusammenarbeiten, und den Lieferanten der Gitterroste, dessen Volumen die Grenze von 15.000 EUR erstmals überschreiten wird.

Das Verfahren selbst bleibt unverändert. Die Gewichtung der Termintreue wurde diskutiert. Die Projektleitung hätte gerne 35 statt 30 Punkte, zulasten des Preises. Darüber entscheidet die Managementbewertung.

Sankt Veit am Forst, 17.01.2025

Jürgen Feldhofer, Einkauf
Sandra Zmugg, Qualitätsmanagement
Zur Kenntnis genommen: Mag. Sabine Achleitner-Roth, Ing. Thomas Wurzinger
""", fusszeile=FUSS_AM)

dok(L + "Bewertung/Lieferantenbewertung_2023.xlsx", "xlsx", blaetter=[("Bewertung 2023", [
    ["Lieferantenbewertung 2023 (Zeitraum 01.01. bis 31.12.2023), erstellt am 19.01.2024, J. Feldhofer"],
    [],
    ["Lieferant", "Qualität (max. 40)", "Termintreue (max. 30)", "Preis (max. 15)", "Service (max. 15)", "Summe", "Klasse", "Anmerkung"],
    ["Stahlhandel Murtal GmbH", 37, 26, 12, 13, 88, "A", "verlässlich, Zeugnisse vollständig"],
    ["Verzinkerei Obersteier GmbH", 35, 26, 12, 13, 86, "A", "vier Abweichungen bei 69 Lieferungen"],
    ["Schweißtechnik Hirschmugl KG", 38, 28, 11, 14, 91, "A", ""],
    ["Befestigungsprofi Kainz e.U.", 36, 27, 13, 13, 89, "A", ""],
    ["Glas Lackner GmbH", 34, 23, 12, 12, 81, "B", "Lieferzeiten im Herbst zu lang"],
    ["Lackwerk Südsteiermark GmbH", 36, 27, 11, 13, 87, "A", ""],
    ["Kranverleih Hödl GmbH", 38, 28, 10, 14, 90, "A", ""],
    ["Schraubengroßhandel Petz", 27, 18, 12, 7, 64, "C", "zweites Jahr in Klasse C, gesperrt ab 01.02.2024"],
    [],
    ["Klassen: A ab 85 Punkte, B 70 bis 84 Punkte, C unter 70 Punkte"],
    ["Durchschnitt ohne Petz: 87,4 Punkte"],
])], autor="J. Feldhofer")


# ===========================================================================
# Einkauf
# ===========================================================================
# --- Serie 4: Bestellungen beim Stahlhandel ----------------------------------------
def bestellung(nr, datum, kommission, pos, termin, hinweise):
    dok(E + f"Bestellungen/BE-2024-{nr}.pdf", "pdf", rechnung(
        AM, f"BE-2024-{nr}", datum, pos, art="Bestellung", empf=MURTAL_ANSCHRIFT, nummer_wort="Bestellnummer",
        betreff=f"Bestellung BE-2024-{nr}", kundennr="10482 (unsere Nummer bei Ihnen)",
        zeilen_kopf=[f"Kommission: {kommission}", "Besteller: Jürgen Feldhofer, Durchwahl 16"],
        vortext="Sehr geehrter Herr Stocker, wir bestellen zu den Preisen Ihrer gültigen Quartalsliste und zu unseren Einkaufsbedingungen:",
        schluss=["## Lieferung",
                 f"Liefertermin: {termin}. Lieferadresse: Achleitner Metallbau GmbH, Industriestraße 8, Tor 2. Warenannahme Montag bis Donnerstag 7 bis 15 Uhr, Freitag 7 bis 11.30 Uhr.",
                 *hinweise,
                 "Bitte führen Sie unsere Bestellnummer und die Kommission auf Lieferschein und Rechnung an. Rechnungen ohne Bestellnummer können wir nicht zuordnen.",
                 "Wir bitten um Ihre Auftragsbestätigung mit verbindlichem Liefertermin binnen zwei Werktagen.",
                 "", "Mit freundlichen Grüßen", "Jürgen Feldhofer, Einkauf"]), fusszeile=FUSS_AM)


bestellung("0112", "13.02.2024", "Lagerergänzung", [
    ("IPE 200, S235JR, Stangen zu 12 m, 6 Stück", 1613, "kg", 1.09),
    ("Formrohr 40 x 40 x 3 mm, S235JRH, Stangen zu 6 m, 40 Stück", 818, "kg", 1.28),
    ("Flachstahl 50 x 8 mm, S235JR, Stangen zu 6 m, 30 Stück", 565, "kg", 1.21),
], "Dienstag, 20.02.2024", ["Die Formrohre bitte gebündelt zu je 20 Stück, damit wir sie mit dem Stapler in das Kragarmregal heben können."])

bestellung("0198", "09.04.2024", "Lager und Kleinaufträge Geländer", [
    ("Rundrohr 42,4 x 2,6 mm, S235JRH, Stangen zu 6 m, 60 Stück", 918, "kg", 1.41),
    ("Blech S235JR 5 mm, Tafeln 1.500 x 3.000 mm, 8 Stück", 1413, "kg", 1.20),
    ("Winkel 50 x 50 x 5 mm, S235JR, Stangen zu 6 m, 20 Stück", 452, "kg", 1.25),
], "Dienstag, 16.04.2024", ["Die Bleche bitte ungeölt und auf Palette. Geölte Tafeln müssen wir vor dem Laserschneiden entfetten.",
                             "Die Rundrohre sind für Handläufe bestimmt. Bitte keine Stangen mit Rostnarben oder Transportdellen."])

bestellung("0274", "11.06.2024", "Maschinenunterstand Lindegg", [
    ("IPE 200, S235JR, Fixlängen 6,20 m, 16 Stück", 2222, "kg", 1.13),
    ("Formrohr 140 x 140 x 5 mm, S235JRH, Fixlängen 4,00 m, 8 Stück", 662, "kg", 1.285),
    ("Sägeschnitte für Fixlängen", 24, "Schnitt", 2.40),
    ("Abnahmeprüfzeugnis 3.1 nach EN 10204", 2, "Pos.", 9.50),
], "Freitag, 21.06.2024", ["Das Material wird feuerverzinkt. Bitte liefern Sie nur Stahl, der zum Feuerverzinken geeignet ist (Silizium höchstens 0,03 % oder zwischen 0,14 und 0,25 %), und weisen Sie den Gehalt im Zeugnis aus.",
                            "Längentoleranz der Fixlängen: plus 3 mm, minus 0 mm."])

bestellung("0361", "21.08.2024", "P-2024-015 Hallenzubau", [
    ("HEA 200, S355J2, Stangen zu 12 m, 14 Stück", 7106, "kg", 1.19),
    ("Formrohr 140 x 140 x 5 mm, S355J2H, Stangen zu 12 m, 36 Stück", 8942, "kg", 1.31),
    ("Blech S235JR 10 mm, Tafeln 1.500 x 3.000 mm, 2 Stück", 706, "kg", 1.15),
    ("Energiezuschlag laut Rundschreiben", 16.75, "t", 18.00),
    ("Abnahmeprüfzeugnis 3.1 nach EN 10204", 3, "Pos.", 11.00),
], "Freitag, 06.09.2024, fix", ["Anlieferung mit Kranwagen, abgeladen wird in Halle 2. Bitte kündigen Sie die Lieferung am Vortag bei unserem Werkstattleiter Herrn Hodžić an (Durchwahl 31).",
                                 "Der Termin ist für uns ein Fixtermin. Die Fertigung der Stützen ist ab 09.09.2024 eingeteilt.",
                                 "Die Schmelzennummern müssen auf jeder Stange lesbar gestempelt oder beschriftet sein (Rückverfolgbarkeit nach EN 1090-2)."])

bestellung("0445", "15.10.2024", "Lager, Bevorratung zum Jahresende", [
    ("IPE 120, S235JR, Stangen zu 12 m, 10 Stück", 1248, "kg", 1.08),
    ("Formrohr 100 x 100 x 4 mm, S235JRH, Stangen zu 12 m, 20 Stück", 2856, "kg", 1.21),
    ("Tränenblech 5/7 mm, Tafeln 1.250 x 2.500 mm, 6 Stück", 792, "kg", 1.28),
    ("Energiezuschlag laut Rundschreiben", 4.9, "t", 18.00),
], "Dienstag, 22.10.2024", ["Wegen der Inventur nehmen wir von 16.12.2024 bis 07.01.2025 keine Lagerware an. Offene Rückstände aus dieser Bestellung bitte bis spätestens 13.12.2024 liefern oder streichen.",
                             "Die Lieferung erfolgt frei Haus (Warenwert über der Freigrenze)."])

dok(E + "Bestellungen/PO_BE-2024-0303_Brightforge.pdf", "pdf", "\n".join(KOPF_AM) + """

Brightforge Tooling Ltd.
Attn. Ms Helen Marsden, Export Sales
Unit 7, Carbrook Works
Sheffield S9 2XX
United Kingdom

>> Purchase order No.: BE-2024-0303
>> Date: 3 June 2024
>> Your quotation: Q-88217 dated 14 May 2024
>> Buyer: Jürgen Feldhofer, phone +43 3453 555 40-16

# Purchase Order BE-2024-0303

Dear Ms Marsden,

With reference to your quotation and our telephone conversation of 29 May we hereby order:

| Item | Description | Qty | Total EUR |
| 1 | Semi-automatic horizontal mitre band saw BF-HBS 460 as quoted | 1 | 38,400.00 |
| 2 | Roller conveyor 3 m, infeed and outfeed | 2 | 3,900.00 |
| 3 | Starter pack of bi-metal blades, 10 pcs | 1 | 620.00 |
| 4 | Delivery DAP Sankt Veit am Forst, export packing included | 1 | 2,150.00 |
| 5 | Commissioning and operator training on site, two days | 1 | 2,400.00 |

>> Order value excluding VAT: EUR 47,470.00

## Conditions of this order

1. Delivery: the machine must arrive at our works no later than 2 September 2024. Deliveries are accepted Monday to Thursday between 7 am and 3 pm. Please give 48 hours' notice so that we can arrange a mobile crane for unloading.
2. Payment as quoted: 30 % with order, 60 % against notice of readiness, 10 % after commissioning.
3. Documentation: operating manual and electrical diagrams in German, EC declaration of conformity, list of recommended spare parts. Control panel and warning labels in German.
4. Colour: your standard colour is accepted.
5. Customs: you are the exporter of record. Please send the commercial invoice and the export declaration to our customs agent before dispatch. Our EORI number will be provided by e-mail.
6. The old saw will be removed by us before delivery. The installation area is 4.5 x 9 m, floor load capacity 2,000 kg/m².

Please confirm this order in writing.

Yours sincerely
Jürgen Feldhofer, Purchasing
Ing. Thomas Wurzinger, Technical Manager
""", fusszeile=FUSS_AM)

# --- Einkaufsrichtlinie (lang) ------------------------------------------------------
dok(E + "Einkaufsrichtlinie_2024.pdf", "pdf", "\n".join(KOPF_AM) + """

# Einkaufsrichtlinie

!! Organisationsanweisung OA-05, Ausgabe 4
>> Gültig ab 01.03.2024 · ersetzt Ausgabe 3 vom 15.01.2021
>> Erstellt: J. Feldhofer · Geprüft: S. Zmugg · Freigegeben: Mag. S. Achleitner-Roth

## 1. Zweck und Geltungsbereich

Diese Richtlinie regelt, wer im Betrieb was bestellen darf, wie Angebote einzuholen sind und wie mit gelieferter Ware umzugehen ist. Sie gilt für alle Mitarbeiterinnen und Mitarbeiter an beiden Standorten und für jede Beschaffung, gleich ob Material, Werkzeug, Maschine, Dienstleistung oder Miete.

Nicht unter diese Richtlinie fallen Dienstverträge, Versicherungen, Bankgeschäfte sowie Miet- und Leasingverträge mit einer Laufzeit über zwölf Monate. Diese schließt ausschließlich die Geschäftsführung ab.

## 2. Grundsätze

Wir kaufen wirtschaftlich ein. Wirtschaftlich heißt nicht billig: Entscheidend sind die Gesamtkosten, also Preis, Qualität, Liefertreue, Fracht und der Aufwand, den ein Lieferant bei uns verursacht.

Jede Bestellung braucht einen Bedarf, eine Freigabe und eine Bestellnummer. Wer ohne Bestellnummer bestellt, verursacht in der Buchhaltung Suchaufwand und riskiert, dass die Rechnung nicht bezahlt wird.

Bestellt wird schriftlich. Telefonische Bestellungen sind nur bei Lagerware des täglichen Bedarfs zulässig und werden am selben Tag im Bestellbuch nachgetragen.

Für Material, das in tragende Bauteile nach EN 1090 eingeht, gelten zusätzlich die Abschnitte 8 und 9. Dort gibt es keine Ausnahmen.

Rahmenvereinbarungen mit unseren Stammlieferanten (Stahl, Verzinkung, Gase, Befestigungsmittel, Pulver) haben Vorrang vor Einzelanfragen. Wer bei einem anderen Lieferanten kaufen will, obwohl eine Rahmenvereinbarung besteht, stimmt das vorher mit dem Einkauf ab.

Wir behandeln Lieferanten fair. Dazu gehört, dass Angebote eines Lieferanten nicht an dessen Mitbewerber weitergegeben werden und dass wir zugesagte Zahlungsziele einhalten.
===
## 3. Bedarfsmeldung

Der Bedarf wird dort gemeldet, wo er entsteht:

| Bereich | Meldet | Form |
| Werkstatt, Verbrauchsmaterial | Werkstattleiter | Formular Bedarfsmeldung, jeden Mittwoch bis 12 Uhr |
| Projektmaterial | Projektleitung | Stückliste aus der Arbeitsvorbereitung |
| Montage | Obermonteur | Montageanforderung, spätestens drei Arbeitstage vor Beginn |
| Büro, EDV | Sekretariat, IT | formlos per E-Mail an den Einkauf |
| Pulver und Lacke | Beschichter am Standort Bahnhofstraße | Formular Bedarfsmeldung |

Für Lagerartikel mit Meldebestand (siehe Liste der Mindestbestände) löst der Lagerist die Bedarfsmeldung aus, sobald der Meldebestand unterschritten ist.

## 4. Wertgrenzen und Freigabe

Maßgeblich ist der Nettowert der gesamten Bestellung. Eine Bestellung darf nicht geteilt werden, um unter einer Grenze zu bleiben.

| Bestellwert netto | Freigabe durch |
| bis 500 EUR | Werkstattleiter, Projektleitung oder Obermonteur für den eigenen Bereich |
| über 500 bis 2.500 EUR | Einkauf (J. Feldhofer) |
| über 2.500 bis 15.000 EUR | kaufmännische Leitung (Mag. S. Achleitner-Roth) |
| über 15.000 EUR | Geschäftsführer (G. Achleitner) |
| Maschinen, Fahrzeuge, EDV-Anlagen jeder Höhe | Geschäftsführer |

Projektmaterial, das in der freigegebenen Kalkulation eines Auftrags enthalten ist, gibt die Projektleitung bis 15.000 EUR je Bestellung selbst frei. Der Einkauf bestellt.

Bei Abwesenheit vertritt die kaufmännische Leitung den Geschäftsführer, der technische Leiter die kaufmännische Leitung. Der Einkauf wird durch das Sekretariat vertreten, jedoch nur für Abrufe aus Rahmenvereinbarungen.
===
## 5. Angebote einholen

| Bestellwert netto | Erforderlich |
| bis 2.500 EUR | kein Vergleichsangebot, Preis laut Liste oder Rahmenvereinbarung |
| über 2.500 bis 10.000 EUR | zwei schriftliche Angebote |
| über 10.000 EUR | drei schriftliche Angebote und ein Angebotsvergleich auf dem Formblatt |

Abrufe aus Rahmenvereinbarungen brauchen kein Vergleichsangebot. Für Stahl holt der Einkauf zweimal jährlich ein Vergleichsangebot ein, um das Preisniveau zu prüfen.

Kann die geforderte Zahl von Angeboten nicht erreicht werden (nur ein Hersteller, Ersatzteil, Zeitdruck), wird das am Bestellformular begründet.

Angebote werden nach denselben Vorgaben angefragt: gleiche Mengen, gleiche Güte, gleicher Liefertermin, gleiche Lieferbedingung. Nur so sind sie vergleichbar. Nachverhandelt wird mit höchstens zwei Bietern und nur einmal.

## 6. Auswahl des Lieferanten

Neue Lieferanten für Material nach EN 1090 werden vor der ersten Bestellung vom Qualitätsmanagement freigegeben. Dafür legt der Lieferant sein Zertifikat (ISO 9001 oder gleichwertig) und Musterzeugnisse vor. Für alle anderen neuen Lieferanten genügt eine Bonitätsauskunft ab einem erwarteten Jahresvolumen von 10.000 EUR.

Bei gleichwertigen Angeboten bevorzugen wir Lieferanten aus der Region. Als gleichwertig gilt ein Angebot, das um nicht mehr als 3 % über dem günstigsten liegt.

Die jährliche Lieferantenbewertung fließt in die Auswahl ein. Bei Lieferanten der Klasse C wird nur bestellt, wenn es keine andere Bezugsquelle gibt oder wenn die kaufmännische Leitung zustimmt.

## 7. Bestellung

Jede Bestellung enthält: Bestellnummer aus dem Bestellbuch (BE-Jahr-laufende Nummer), Kommission oder Kostenstelle, genaue Bezeichnung mit Güte und Norm, Menge, Preis, Liefertermin, Lieferadresse und geforderte Zeugnisse. Auf unsere Einkaufsbedingungen wird verwiesen.

Der Lieferant bestätigt Bestellungen über 2.500 EUR schriftlich. Weicht die Auftragsbestätigung von der Bestellung ab, klärt der Einkauf das sofort. Schweigen gilt nicht als Zustimmung.

Bei Projektbestellungen über 10.000 EUR wird ein Fixtermin vereinbart.
===
## 8. Wareneingang

Jede Lieferung wird bei der Übernahme geprüft: Stimmt die Ware mit Lieferschein und Bestellung überein (Artikel, Menge, Güte)? Sind äußere Schäden erkennbar? Liegen die bestellten Zeugnisse bei?

Der Übernehmende unterschreibt den Lieferschein leserlich mit Datum. Schäden und Fehlmengen werden am Lieferschein vermerkt und vom Fahrer gegengezeichnet. Ohne diesen Vermerk ist ein Transportschaden später kaum durchzusetzen.

Abweichungen werden mit dem Formular Abweichungsmeldung (WE-Jahr-laufende Nummer) am selben Tag an den Einkauf gemeldet. Abweichende Ware wird gesperrt, rot gekennzeichnet und getrennt gelagert, bis über sie entschieden ist.

Lieferscheine gehen täglich an den Einkauf, von dort nach der Kontrolle an die Buchhaltung.

Am Standort Bahnhofstraße übernimmt der Lagerist oder der Beschichter. Stahl wird ausschließlich in der Industriestraße angenommen.

## 9. Prüfzeugnisse und Rückverfolgbarkeit

Für Stahl in tragenden Bauteilen ist ein Abnahmeprüfzeugnis 3.1 nach EN 10204 zu bestellen, für Schrauben der Festigkeitsklassen 8.8 und 10.9 sowie für Schweißzusätze mindestens ein Werkszeugnis 2.2.

Material ohne Zeugnis wird nicht verarbeitet. Es wird gesperrt, bis das Zeugnis vorliegt. Die Schweißaufsicht kann im Einzelfall eine Verwendung für untergeordnete, nicht tragende Teile zulassen und vermerkt das am Laufzettel.

Die Schmelzennummer wird beim Zuschnitt auf jedes Teil und auf den Reststab übertragen. Zeugnisse werden eingescannt und im Auftragsordner abgelegt, das Original kommt in die Zeugnismappe beim Qualitätsmanagement. Die Aufbewahrungsdauer beträgt zehn Jahre.

## 10. Gefahrstoffe

Bevor ein neuer Gefahrstoff (Lack, Verdünnung, Reiniger, Beize, Gas) erstmals bestellt wird, braucht der Einkauf das aktuelle Sicherheitsdatenblatt und die Zustimmung der Sicherheitsvertrauensperson. Sie prüft, ob ein weniger gefährlicher Ersatzstoff zur Verfügung steht, und nimmt den Stoff in das Verzeichnis auf. Muster und Gratisproben von Vertretern sind davon nicht ausgenommen.
===
## 11. Reklamation gegenüber Lieferanten

Der Einkauf rügt Mängel schriftlich und unverzüglich, bei Transportschäden binnen drei Werktagen, sonst binnen der Frist des Lieferanten. Die Rüge nennt Bestellnummer, Lieferschein, Art und Umfang der Abweichung und unsere Forderung (Ersatz, Nachbesserung, Gutschrift). Fotos werden beigelegt.

Nacharbeit an mangelhafter Ware führen wir nur nach Abstimmung mit dem Lieferanten selbst durch, außer es ist Gefahr im Verzug. Der Aufwand wird mit dem internen Verrechnungssatz von 58,00 EUR je Stunde aufgezeichnet und dem Lieferanten bekannt gegeben.

Jede Reklamation wird in die Lieferantenbewertung eingetragen.

## 12. Rechnungsprüfung

Die Buchhaltung bezahlt eine Lieferantenrechnung erst, wenn Bestellung, Lieferschein und Rechnung übereinstimmen und der Einkauf die sachliche Richtigkeit bestätigt hat. Preisabweichungen bis 2 % oder 20 EUR je Rechnung werden ohne Rückfrage hingenommen, größere klärt der Einkauf mit dem Lieferanten.

Skonto wird gezogen, wo es vereinbart ist. Der Einkauf gibt Rechnungen mit Skontofrist binnen zwei Arbeitstagen weiter.

## 13. Zuwendungen von Lieferanten

Wer bei uns einkauft oder über Aufträge mitentscheidet, darf sich von Lieferanten nicht beeinflussen lassen, und es darf auch nicht so aussehen.

Kleine Aufmerksamkeiten bis zu einem Wert von 40 EUR je Anlass und Lieferant dürfen behalten werden. Dazu zählen Kalender, Schreibgeräte, eine Schachtel Pralinen oder ein Geschenkkorb zum Jahreswechsel, der in der Kaffeeküche für alle aufgestellt wird. Was darüber liegt, wird mit Dank zurückgegeben oder der kaufmännischen Leitung übergeben, die es bei der Tombola der Betriebsfeier verlost.

Bargeld, Gutscheine und Rabatte für private Einkäufe sind unabhängig vom Wert nicht zulässig.

Einladungen zu einem Arbeitsessen sind in Ordnung, wenn sie im üblichen Rahmen bleiben. Einladungen zu Veranstaltungen mit Übernachtung, zu Reisen, Sportereignissen oder Konzerten bedürfen vorab der Zustimmung der Geschäftsführung. Werksbesichtigungen und Hausmessen von Lieferanten gelten als Dienstreise. Die Fahrtkosten tragen wir selbst.

Wer mit einem Lieferanten verwandt, befreundet oder an dessen Betrieb beteiligt ist, meldet das der kaufmännischen Leitung und entscheidet in dieser Sache nicht mit.
===
## 14. Dringende Beschaffung außerhalb der Bürozeiten

Fällt am Abend, am Wochenende oder während des Betriebsurlaubs ein Werkzeug oder eine Maschine aus und droht dadurch ein Stillstand der Fertigung oder ein Terminverzug auf einer Baustelle, so gilt:

Der Werkstattleiter und der Obermonteur dürfen jeweils für ihren Bereich ohne vorherige Freigabe bis zu einem Wert von 1.000 EUR netto je Anlass beschaffen, was zur Behebung nötig ist (Ersatzteil, Leihgerät, Verbrauchsmaterial). Ist der Werkstattleiter nicht erreichbar, geht diese Befugnis auf den diensthabenden Vorarbeiter über.

Die Beschaffung wird am nächsten Arbeitstag beim Einkauf nachgemeldet, mit Beleg und kurzer Begründung. Der Einkauf vergibt nachträglich eine Bestellnummer.

Über 1.000 EUR ist die telefonische Zustimmung der kaufmännischen Leitung oder des Geschäftsführers einzuholen. Die Mobilnummern hängen im Meisterbüro aus.

## 15. Barkäufe und Firmenkarte

Barkäufe im Baumarkt oder beim Großhandel sind bis 150 EUR zulässig, wenn die Ware sofort gebraucht wird und nicht auf Lager liegt. Der Kassenbon wird mit Namen, Kommission und Verwendungszweck versehen und binnen einer Woche im Sekretariat abgegeben. Ohne Beleg gibt es keinen Ersatz.

Die beiden Firmenkarten (Einkauf, Obermonteur) dürfen nur für betriebliche Zwecke und nicht für Bargeldbehebungen verwendet werden. Die Kartenabrechnung wird monatlich vom Karteninhaber mit den Belegen abgestimmt.

Bestellungen im Internet laufen ausschließlich über das Firmenkonto des Einkaufs. Private Kundenkonten werden für Firmenbestellungen nicht verwendet, auch nicht „nur dieses eine Mal“.

## 16. Eigenbedarf der Mitarbeitenden

Mitarbeitende können Material und Verbrauchsartikel für den privaten Bedarf über den Betrieb beziehen. Verrechnet wird der Einstandspreis zuzüglich 10 % Handhabung. Der Bezug wird über das Sekretariat abgewickelt und vom Lohn abgezogen oder bar bezahlt. Material aus dem Lager oder aus Restbeständen darf nur mit Abgabeschein des Werkstattleiters mitgenommen werden.

## 17. Inkrafttreten

Diese Ausgabe tritt am 01.03.2024 in Kraft. Sie wurde in der Betriebsversammlung am 22.02.2024 vorgestellt und liegt im Meisterbüro, im Sekretariat und am Standort Bahnhofstraße auf. Neue Mitarbeitende mit Bestellbefugnis bestätigen die Kenntnisnahme mit ihrer Unterschrift.

Gegenüber der Ausgabe 3 wurden geändert: Wertgrenzen in Abschnitt 4 (bisher 300 EUR und 2.000 EUR), Abschnitt 13 (Wertgrenze bisher 25 EUR), Abschnitt 14 neu.

Sankt Veit am Forst, 20.02.2024
Mag. Sabine Achleitner-Roth
""", fusszeile="OA-05 Einkaufsrichtlinie · Ausgabe 4 · Achleitner Metallbau GmbH")

dok(E + "Angebotsvergleich_Bandsaege.xlsx", "xlsx", blaetter=[("Vergleich", [
    ["Angebotsvergleich Formblatt FB-05-03: Ersatz der Bandsäge (Baujahr 1998), Stand 27.05.2024"],
    [],
    ["Kriterium", "Brightforge Tooling, Sheffield", "Sägetechnik Wölfl GmbH, Linz", "Maschinenhandel Rumpf, Graz (gebraucht)"],
    ["Modell", "BF-HBS 460", "WS 440 DG", "Kaltenegg 420, Baujahr 2016"],
    ["Schnittbereich 90 Grad mm", "460 x 320", "440 x 300", "420 x 280"],
    ["Gehrung", "60 links bis 45 rechts", "60 links bis 45 rechts", "45 links"],
    ["Preis Maschine EUR", 38400, 44800, 26500],
    ["Rollenbahnen 2 x 3 m EUR", 3900, 4300, 2200],
    ["Lieferung und Aufstellung EUR", 2150, 1400, 1800],
    ["Inbetriebnahme, Einschulung EUR", 2400, 2400, 1000],
    ["Sägebänder Erstausstattung EUR", 620, 0, 0],
    ["Summe netto EUR", 47470, 52900, 31500],
    ["Einfuhrabgaben, Verzollung geschätzt EUR", 950, 0, 0],
    ["Vergleichssumme EUR", 48420, 52900, 31500],
    ["Lieferzeit", "10 bis 12 Wochen", "16 Wochen", "sofort"],
    ["Garantie", "24 Monate oder 4.000 Stunden", "12 Monate", "6 Monate auf Antrieb"],
    ["Service", "nur aus England, Fernhilfe", "Techniker in Linz", "Händler in Graz"],
    ["Zahlung", "30/60/10", "50/50", "bei Abholung"],
    [],
    ["Empfehlung Einkauf und Technik: Brightforge. Größter Schnittbereich, beidseitige Gehrung, zwei Jahre Garantie, rund 4.500 EUR günstiger als Wölfl."],
    ["Gegen die Gebrauchtmaschine spricht: keine Gehrung rechts, Steuerung wird vom Hersteller nicht mehr unterstützt."],
    ["Risiko Brightforge: Service nur aus dem Ausland. Deshalb Ersatzteilliste mitbestellen."],
    ["Freigabe Geschäftsführer: G. Achleitner, 31.05.2024"],
])], autor="J. Feldhofer")

dok(E + "scan_0155.pdf", "scan", """
>> Achleitner Metallbau GmbH · Formblatt FB-05-06

# Abweichungsmeldung Wareneingang WE-2024-037

| Datum, Uhrzeit | 21.06.2024, 9.40 Uhr |
| Lieferant | Stahlhandel Murtal GmbH |
| Lieferschein | 24-061877 |
| Unsere Bestellung | BE-2024-0274 |
| Übernommen von | Elvir Hodžić |
| Fahrer | Hr. Maier, hat gegengezeichnet |

## Festgestellte Abweichungen

| Pos. | Bestellt | Geliefert | Abweichung |
| 2 | Formrohr 140 x 140 x 5, 8 Stück zu 4,00 m | 7 Stück | 1 Stück fehlt |
| 1 | IPE 200, 16 Stück zu 6,20 m | 16 Stück | zwei Stück nur 6,19 m lang (Toleranz minus 0) |
| 4 | Zeugnis 3.1 für beide Positionen | nur für die Formrohre | Zeugnis für IPE 200 fehlt |

## Entscheidung

Die zwei zu kurzen Träger sind laut Frau DI Lesjak verwendbar, weil die Kopfplatten 15 mm Spiel ausgleichen. Kein Austausch nötig, aber Vermerk für die Bewertung.

Die IPE-Träger bleiben gesperrt (roter Anhänger), bis das Zeugnis da ist. Einkauf fordert Zeugnis und fehlendes Formrohr nach.

## Erledigung

Zeugnis per Mail eingelangt am 24.06.2024, Schmelze 418733, Silizium 0,19 %, für Feuerverzinkung in Ordnung. Sperre aufgehoben. Fehlendes Formrohr nachgeliefert am 25.06.2024.

Hodžić · Feldhofer
""", nn=True, stempel="ERLEDIGT|25.06.2024|JF")

dok(E + "IMG_2040.jpg", "foto", """
>> Formblatt FB-05-01

!! BEDARFSMELDUNG

| Bereich | Werkstatt Halle 1 und 2 |
| Datum | Mi., 02.10.2024 |
| Gemeldet von | E. Hodžić |

| Artikel | Menge | bis wann |
| Fächerscheiben 125 mm, Korn 60 | 50 Stk | 09.10. |
| Trennscheiben 125 x 1,0 Inox | 200 Stk | 09.10. |
| Kontaktrohre M8 für Draht 1,2 mm | 50 Stk | 09.10. |
| Schweißerhandschuhe Gr. 10 | 12 Paar | 16.10. |
| Zinkspray 400 ml | 12 Dosen | 16.10. |
| Gasdüsen konisch, Brenner 500 A | 10 Stk | 16.10. |

Bemerkung: Kontaktrohre sind aus! Letzte Packung heute angebrochen. Bitte beim Hirschmugl gleich mit der Gaslieferung am Dienstag mitschicken lassen.

Freigabe: Feldhofer 02.10.
""", nn=True, schrift="mono")

dok(E + "Mindestbestaende_Lager.xlsx", "xlsx", blaetter=[("Verbrauchsmaterial", [
    ["Lagerartikel mit Meldebestand, Standort Industriestraße, Stand 01.09.2024"],
    [],
    ["Artikel", "Einheit", "Meldebestand", "Bestellmenge", "Lieferant", "Lagerort"],
    ["Trennscheibe 125 x 1,0 Inox", "Stk", 150, 400, "Befestigungsprofi Kainz", "Regal A2"],
    ["Trennscheibe 230 x 2,0", "Stk", 40, 100, "Befestigungsprofi Kainz", "Regal A2"],
    ["Fächerscheibe 125 mm Korn 60", "Stk", 40, 100, "Befestigungsprofi Kainz", "Regal A3"],
    ["Fächerscheibe 125 mm Korn 80", "Stk", 30, 100, "Befestigungsprofi Kainz", "Regal A3"],
    ["Drahtelektrode G3Si1 1,2 mm, Spule 18 kg", "Spule", 6, 16, "Schweißtechnik Hirschmugl", "Schweißlager"],
    ["Drahtelektrode G3Si1 1,0 mm, Spule 18 kg", "Spule", 4, 8, "Schweißtechnik Hirschmugl", "Schweißlager"],
    ["WIG-Stab 1.4316 2,4 mm, Paket 5 kg", "Paket", 2, 4, "Schweißtechnik Hirschmugl", "Schweißlager"],
    ["Kontaktrohr M8 1,2 mm", "Stk", 30, 100, "Schweißtechnik Hirschmugl", "Schweißlager"],
    ["Zinkspray 400 ml", "Dose", 6, 24, "Befestigungsprofi Kainz", "Gefahrstoffschrank"],
    ["Injektionsmörtel 420 ml", "Kartusche", 12, 24, "Befestigungsprofi Kainz", "Regal B1"],
    ["Ankerstange M10 x 130 A4", "Stk", 100, 300, "Befestigungsprofi Kainz", "Regal B1"],
    ["Sechskantschraube M12 x 40 8.8 verzinkt", "Stk", 200, 500, "Befestigungsprofi Kainz", "Regal B2"],
    ["Sechskantschraube M16 x 50 10.9 HV", "Stk", 100, 200, "Befestigungsprofi Kainz", "Regal B2"],
    ["Schweißerhandschuhe Gr. 10", "Paar", 6, 12, "Schweißtechnik Hirschmugl", "Ausgabe Meisterbüro"],
    ["Schutzbrille klar", "Stk", 10, 20, "Befestigungsprofi Kainz", "Ausgabe Meisterbüro"],
    [],
    ["Der Lagerist prüft die Bestände jeden Montag. Unterschreitung des Meldebestands: Bedarfsmeldung an den Einkauf."],
]), ("Gase", [
    ["Gasflaschen, Sollbestand voll"],
    [],
    ["Gas", "Flaschengröße", "Sollbestand voll", "Bestellen bei"],
    ["Ferromix M21", "50 l", 10, 4],
    ["Argon 4.6", "50 l", 4, 2],
    ["Formiergas 95/5", "20 l", 2, 1],
    ["Sauerstoff", "50 l", 3, 1],
    ["Acetylen", "40 l", 3, 1],
])], autor="J. Feldhofer")

dok(E + "Dokument2.docx", "docx", """
# Aktennotiz Jahresgespräch

| Datum | 26.11.2024, 10.00 bis 11.30 Uhr, bei uns im Besprechungsraum |
| Lieferant | Stahlhandel Murtal GmbH: Karl Pichler (Verkaufsleitung), Reinhard Stocker (Innendienst) |
| Für uns | Mag. Sabine Achleitner-Roth, Jürgen Feldhofer |

## 1. Rückblick 2024

Unser Umsatz bei Murtal bis Ende Oktober: 361.000 EUR netto, Hochrechnung für das Gesamtjahr rund 410.000 EUR (2023: 388.000 EUR). Murtal ist mit der Entwicklung zufrieden.

Von unserer Seite angesprochen: der Verzug bei den Hohlprofilen S355 im September. Herr Pichler räumt ein, dass der Innendienst zu lange auf Zusagen des Werks vertraut hat. Die Formrohre in dieser Güte kommen aus einem einzigen Werk in Italien, das im August Betriebsferien hatte. Murtal hält seit Oktober einen Sicherheitsbestand von 20 Tonnen in den gängigen Abmessungen.

## 2. Konditionen 2025

Vereinbart wurde:

1. Bonus: 1,5 % auf den Nettoumsatz ab 350.000 EUR, 2,5 % ab 450.000 EUR. Abrechnung im Februar des Folgejahres als Gutschrift. Für 2024 gilt noch die alte Staffel (1 % ab 350.000 EUR).
2. Zahlungsziel unverändert 30 Tage netto, 14 Tage 2 % Skonto.
3. Der Energiezuschlag bleibt vorerst bei 18 EUR je Tonne. Murtal sagt zu, ihn zum 01.04.2025 zu überprüfen.
4. Fixtermine: Bei Projektbestellungen über 10.000 EUR bestätigt Murtal einen Fixtermin. Wird er überschritten, zahlt Murtal 0,5 % des Werts der verspäteten Ware je Werktag, höchstens 5 %. Im Gegenzug bestellen wir Projektmaterial mindestens zwölf Werktage im Voraus.
5. Frei-Haus-Grenze: bleibt bei 750 EUR. Unser Wunsch nach Rückkehr auf 600 EUR wurde abgelehnt.

## 3. Sonstiges

Murtal bietet an, unsere Brennteile künftig auf der neuen Faserlaseranlage zu schneiden (Bleche bis 25 mm). Ein Musterauftrag wird Anfang 2025 gemacht.

Herr Stocker geht mit Ende März 2025 in Pension. Seine Nachfolgerin im Innendienst ist Frau Bianca Leitgeb, sie stellt sich im Februar bei uns vor.

Nächstes Gespräch: November 2025.

gez. Feldhofer, 27.11.2024
""", nn=True, autor="J. Feldhofer")

dok(E + "Preisanfrage_PA-2024-019_Hohlprofile.docx", "docx", "\n".join(KOPF_AM) + """

>> Sankt Veit am Forst, 14.08.2024

# Preisanfrage PA-2024-019

!! Hohlprofile und Träger S355 für einen Hallenzubau

Sehr geehrte Damen und Herren,

für ein Bauvorhaben in unserer Region bitten wir um Ihr Angebot über folgendes Material:

| Pos. | Material | Güte | Menge | Länge |
| 1 | HEA 200 | S355J2 | 14 Stangen | 12 m |
| 2 | Formrohr 140 x 140 x 5 mm, warmgefertigt | S355J2H | 36 Stangen | 12 m |
| 3 | Blech 10 mm, 1.500 x 3.000 mm | S235JR | 2 Tafeln | |

Anforderungen:

1. Abnahmeprüfzeugnis 3.1 nach EN 10204 für alle Positionen, Schmelzennummer auf jeder Stange.
2. Lieferung frei Sankt Veit am Forst, Industriestraße 8, Abladen mit Ihrem Kran.
3. Liefertermin spätestens Freitag, 06.09.2024. Bitte nennen Sie den Termin, den Sie verbindlich zusagen können.
4. Preise je 100 kg, Zuschläge und Nebenkosten getrennt ausgewiesen.

Ihr Angebot erbitten wir bis Montag, 19.08.2024, 12 Uhr, per E-Mail an einkauf@achleitner-metallbau.example. Später eingehende Angebote können wir nicht berücksichtigen.

Diese Anfrage geht an drei Händler: Stahlhandel Murtal GmbH, Eisen Wagner GmbH in Graz und Stahl Koralpe GmbH in Lannbach.

Mit freundlichen Grüßen
Jürgen Feldhofer, Einkauf
""", fusszeile=FUSS_AM, autor="J. Feldhofer")

dok(E + "neu (2).docx", "docx", """
ENTWURF, noch nicht verschickt, Sabine muss noch drüberschauen

!! An alle Lieferanten und Speditionen

!! Geänderte Warenannahme ab 1. März 2025

Sehr geehrte Damen und Herren,

wir stellen unsere Warenannahme um. Der Grund: Immer öfter stehen Lkw am späten Nachmittag oder in der Mittagspause vor dem Tor, wenn niemand zum Abladen da ist. Das kostet Ihre Fahrer und unsere Leute Nerven.

Ab 1. März 2025 gilt an beiden Standorten:

| Tag | Annahme |
| Montag bis Donnerstag | 7.00 bis 12.00 Uhr und 13.00 bis 15.00 Uhr |
| Freitag | 7.00 bis 11.30 Uhr |

Außerhalb dieser Zeiten können wir nicht abladen. Der Fahrer müsste am nächsten Tag wiederkommen.

Bitte beachten Sie außerdem:

1. Stahl, Bleche, Gitterroste und Maschinen: nur Industriestraße 8, Tor 2 (Hallenkran 5 t).
2. Pulver, Lacke, Chemie und Verpackungsmaterial: nur Lager Bahnhofstraße 31. Dort gibt es keinen Kran, nur einen Stapler bis 1,6 t.
3. Lieferungen über 3 t oder mit Überlänge (mehr als 12 m) melden Sie bitte am Vortag bis 14 Uhr an: Tel. 03453 555 40-31.
4. Auf jedem Lieferschein muss unsere Bestellnummer stehen (BE-…). Ware ohne Bestellnummer nehmen wir nur unter Vorbehalt an.
5. Paletten tauschen wir Zug um Zug. Gitterboxen der Verzinkerei bitte nicht mitnehmen.

Wir danken für Ihr Verständnis.

Mit freundlichen Grüßen
Jürgen Feldhofer, Einkauf
""", nn=True, autor="J. Feldhofer")


# ===========================================================================
# Marketing
# ===========================================================================
dok(M + "Firmenpraesentation_2024.pptx", "pptx", folien=[
    ("Achleitner Metallbau GmbH", ["Stahlbau · Schlosserei · Geländer · Fassaden", "Unternehmenspräsentation 2024"]),
    ("Wer wir sind", ["Familienbetrieb in zweiter Generation, gegründet 1987 von Gerhard Achleitner",
                      "48 Mitarbeiterinnen und Mitarbeiter, davon 6 Lehrlinge",
                      "Umsatz 2023: 7,4 Mio. EUR",
                      "Zwei Standorte in Sankt Veit am Forst: Werk Industriestraße, Lager und Pulverbeschichtung Bahnhofstraße",
                      "Einzugsgebiet: Steiermark, südliches Burgenland, Kärnten"]),
    ("Was wir bauen", ["Stahlbau: Hallen, Zubauten, Tragwerke, Stege bis 25 m Spannweite",
                       "Stiegen und Geländer: Fluchtstiegen, Balkonanlagen, Edelstahl und Glas",
                       "Fassaden: Stahl-Glas-Konstruktionen, Vordächer, Unterkonstruktionen",
                       "Schlosserei: Tore, Gitter, Sonderanfertigungen, Reparaturen",
                       "Montage mit eigenen Trupps, auf Wunsch mit Wartung"]),
    ("Alles aus einer Hand", ["Beratung und Aufmaß vor Ort", "Statik und Werkstattplanung im Haus (3D-CAD)",
                              "Fertigung in zwei Hallen mit 2.400 m²", "Feuerverzinkung über langjährigen Partner, Pulverbeschichtung im eigenen Haus",
                              "Montage, Abnahme, Dokumentation"]),
    ("Maschinenpark", ["Abkantpresse 3.100 mm, 135 t Presskraft", "Halbautomatische Gehrungsbandsäge bis 460 x 320 mm (neu 2024)",
                       "Tafelschere 3.000 x 6 mm", "12 Schweißplätze MAG und WIG, zwei Pulsanlagen",
                       "Pulverbeschichtungskabine für Bauteile bis 7 m Länge (neu 2024)", "Hallenkrane 5 t und 3,2 t"]),
    ("Geprüfte Qualität", ["Zertifiziert nach EN 1090-2 bis Ausführungsklasse EXC2", "Qualitätsmanagement nach ISO 9001",
                           "Schweißaufsicht im Haus, alle Schweißer mit gültiger Prüfung nach EN ISO 9606-1",
                           "Leistungserklärung und CE-Kennzeichnung für jedes tragende Bauteil"]),
    ("Ausgewählte Referenzen", ["Fußgängersteg über den Forstbach, Gemeinde Sankt Veit am Forst",
                                "Balkone und Stiegengeländer für eine Wohnanlage mit vier Häusern",
                                "Stahltragwerk für den Zubau einer Lagerhalle", "Fluchtstiege für ein Krankenhaus",
                                "Verkostungspavillon aus Stahl und Glas für ein Weingut"]),
    ("Ausbildung", ["Lehrbetrieb seit 1989, bisher 71 ausgebildete Fachkräfte", "Lehrberufe: Metalltechnik (Stahlbau, Schmiedetechnik), Bürokaufmann/-frau",
                    "Eigene Lehrwerkstatt, Prämien für gute Berufsschulzeugnisse", "Zwei Lehrstellen pro Jahr"]),
    ("Kontakt", ["Achleitner Metallbau GmbH, Industriestraße 8, 8472 Sankt Veit am Forst", "Tel. 03453 555 40-0",
                 "office@achleitner-metallbau.example", "Anfragen Geländer und Fassaden: Markus Prettenthaler",
                 "Anfragen Stahlbau: Dipl.-Ing. Katrin Lesjak"]),
], autor="R. Temmel")

dok(M + "Präsentation1.pptx", "pptx", folien=[
    ("Vertrieb 2024", ["Auswertung des Angebotsbuchs", "Klausur der Führungsrunde, 24.01.2025", "S. Achleitner-Roth"]),
    ("Angebote und Aufträge", ["Gelegte Angebote 2024: 412 (2023: 371)", "Daraus erteilte Aufträge: 128 (2023: 126)",
                               "Erfolgsquote nach Anzahl: 31 % (2023: 34 %)", "Angebotssumme: 11,9 Mio. EUR", "Auftragseingang: 7,1 Mio. EUR",
                               "Wir schreiben mehr Angebote für gleich viele Aufträge"]),
    ("Nach Sparten", ["Geländer und Stiegen: 196 Angebote, 74 Aufträge, Quote 38 %", "Stahlbau und Hallen: 61 Angebote, 14 Aufträge, Quote 23 %",
                      "Fassaden und Vordächer: 38 Angebote, 9 Aufträge, Quote 24 %", "Schlosserei und Reparatur: 117 Angebote, 31 Aufträge, Quote 26 %"]),
    ("Warum wir verlieren", ["Nachgefragt bei 90 verlorenen Angeboten", "Preis: 41 Nennungen", "Termin, wir waren zu spät lieferfähig: 22",
                             "Vorhaben verschoben oder abgesagt: 17", "Keine Auskunft erhalten: 10",
                             "Auffällig: Bei Privatkunden ist selten der Preis der Grund, sondern die Wartezeit auf das Angebot"]),
    ("Wie lange wir brauchen", ["Durchschnitt von der Anfrage bis zum Angebot: 9 Arbeitstage", "Ziel laut Qualitätszielen: 5 Arbeitstage",
                                "Privatkunden Geländer: 12 Arbeitstage, weil das Aufmaß vor Ort der Engpass ist",
                                "Jedes vierte Angebot unter 3.000 EUR kostet uns mehr Arbeit, als es Deckungsbeitrag bringt"]),
    ("Kleinaufträge", ["183 Angebote unter 5.000 EUR, davon 71 beauftragt", "Durchschnittlicher Auftragswert: 2.640 EUR",
                       "Vorschlag: Richtpreisliste für Standardgeländer und Handläufe, Angebot am Telefon oder beim Aufmaß",
                       "Vorschlag: Aufmaß für Kleinaufträge gebündelt an einem festen Wochentag"]),
    ("Maßnahmen 2025", ["Richtpreisliste Standardgeländer bis 31.03. (Prettenthaler)", "Fester Aufmaßtag Donnerstag ab Februar (Prettenthaler, Gschier)",
                        "Nachfassen jedes Angebots nach 10 Tagen, Vermerk im Angebotsbuch (Temmel)",
                        "Stahlbau: nur mehr anbieten, wenn wir den Termin halten können (Lesjak)", "Ziel 2025: Erfolgsquote 35 %, Angebot binnen 6 Arbeitstagen"]),
], nn=True, autor="S. Achleitner-Roth")

dok(M + "Marketingplan_2025.pdf", "pdf", "\n".join(KOPF_AM) + """

# Marketingplan 2025

!! Vorlage für die Führungsrunde am 02.12.2024
>> Verfasserin: Mag. Sabine Achleitner-Roth · Mitarbeit: Roswitha Temmel, Dominik Pölzl

## 1. Wo wir stehen

Achleitner Metallbau ist im Bezirk bekannt. Wer hier baut, kennt uns, meistens über Empfehlung. Laut unserer Kundenbefragung vom Herbst kommen sechs von zehn Privatkunden über Bekannte oder Nachbarn zu uns, zwei über Baumeister und Architekten, einer über die Website und einer über ein Inserat oder die Fahrzeuge auf der Straße.

Das ist eine gute Grundlage, aber sie hat Grenzen. Außerhalb des Bezirks kennt man uns kaum. Bei Planern in Graz sind wir einer von vielen Stahlbauern. Und bei jungen Leuten, die eine Lehrstelle suchen, kommen wir zu spät ins Spiel: Wer mit 14 noch nie von uns gehört hat, bewirbt sich woanders.

Unsere Website stammt von 2016. Sie ist auf dem Handy schlecht lesbar, die Referenzen enden 2019, und das Kontaktformular landet in einem Postfach, das nur einmal täglich gelesen wird. Auf Bewertungsplattformen haben wir elf Bewertungen, die jüngste ist zwei Jahre alt.

Bisher haben wir Werbung nach Gelegenheit gemacht: Ein Verein fragt, eine Zeitung ruft an, ein Vertreter bringt Kugelschreiber. Einen Plan gab es nicht, und niemand konnte sagen, was die einzelnen Dinge gebracht haben. Das soll sich mit diesem Papier ändern.

## 2. Was wir erreichen wollen

Drei Ziele, an denen wir uns Ende 2025 messen lassen:

1. Mehr Anfragen von außerhalb: Der Anteil der Angebote an Kunden außerhalb des Bezirks Murfeld steigt von 18 auf 25 %.
2. Bessere Anfragen: Die Erfolgsquote der Angebote steigt von 31 auf 35 %. Dazu trägt bei, dass Interessenten schon auf der Website sehen, was wir bauen und was nicht.
3. Lehrlinge: Für die zwei Lehrstellen im Herbst 2025 gehen mindestens zwölf Bewerbungen ein (2024: fünf).

Kein Ziel ist „mehr Umsatz um jeden Preis“. Die Werkstatt ist gut ausgelastet. Wir wollen die passenden Aufträge, nicht mehr Angebotsarbeit.
===
## 3. Wen wir ansprechen

!! Privatkunden und Hausverwaltungen

Geländer, Stiegen, Vordächer, Tore, Reparaturen. Entscheiden nach Vertrauen, Erreichbarkeit und danach, wie schnell ein Angebot kommt. Der Preis ist selten der erste Grund. Diese Gruppe erreichen wir über Empfehlung, über sichtbare Arbeiten im Ort und über die Kundenzeitung. Hausverwaltungen wollen fixe Sätze und einen Ansprechpartner.

!! Baumeister, Architekten und Planer

Sie schreiben aus oder empfehlen. Für sie zählen Referenzen, die Zertifizierung nach EN 1090, saubere Unterlagen und Termintreue. Wir erreichen sie über persönliche Kontakte, über die Referenzmappe und über Fachbeiträge. In Graz und Umgebung gibt es rund 40 Büros, die regelmäßig Stahl-Glas-Konstruktionen planen. Mit sieben davon haben wir bisher gearbeitet.

!! Gewerbe und Industrie

Hallen, Zubauten, Bühnen, Schutzeinrichtungen, laufende Instandhaltung. Entschieden wird vom Betriebsleiter oder vom Eigentümer, oft unter Zeitdruck. Hier zählt, dass man uns kennt, bevor der Bedarf entsteht. Wege dorthin: die Wirtschaftskammer, der Unternehmerstammtisch, Besuche.

!! Gemeinden und öffentliche Auftraggeber

Vergeben meist nach Ausschreibung. Werbung im engeren Sinn wirkt hier nicht. Wichtig ist, in den Bieterlisten zu stehen und bei kleinen Direktvergaben (Geländer, Brücken, Bauhof) als verlässlich bekannt zu sein.

!! Künftige Mitarbeiter

Schülerinnen und Schüler der Mittelschulen und des Polytechnischen Lehrgangs im Bezirk und ihre Eltern. Dazu Fachkräfte, die aus Graz zurück in die Region wollen. Für beide gilt: Bilder aus der Werkstatt wirken mehr als jeder Text.

## 4. Was wir sagen

Wir versprechen nichts Großes, sondern drei Dinge, die wir halten können und die uns von den Billiganbietern unterscheiden: Wir planen, fertigen, beschichten und montieren selbst. Wir sind zertifiziert und dokumentieren, was wir bauen. Und wir sind nach der Montage noch da, wenn etwas klemmt.

Der bisherige Slogan „Stahl in Form“ bleibt. Er steht auf den Fahrzeugen, auf dem Briefpapier und auf der Arbeitskleidung und ist im Ort eingeführt.
===
## 5. Maßnahmen

!! 5.1 Neue Website

Die Website wird neu gebaut. Schwerpunkt sind Referenzen mit guten Fotos, geordnet nach Sparten, und eine Seite für Lehrstellen und offene Stellen. Dazu ein Anfrageformular, das nach Art des Vorhabens, Ort und gewünschtem Termin fragt und direkt bei der zuständigen Projektleitung ankommt. Den Auftrag erhält die Agentur Kontur & Klang aus Murfeld, die schon unser Briefpapier gestaltet hat. Dominik Pölzl betreut die Technik und spielt neue Referenzen selbst ein. Die Seite soll bis Ende April online sein.

Für die Fotos kommt ein Fotograf an zwei Tagen in die Werkstatt und zu sechs fertigen Objekten. Die Kunden werden vorher gefragt.

!! 5.2 Murfelder Baumesse

Wir stellen von 14. bis 16. März 2025 auf der Murfelder Baumesse aus, erstmals seit 2019. Der Stand hat 24 m² und liegt in Halle B. Gezeigt werden ein Stück Stiege mit drei Geländervarianten zum Angreifen, Muster der Pulverfarbtöne und der Schweißsimulator, der schon beim Tag der offenen Tür gut angekommen ist. Standdienst machen je zwei Personen aus Projektleitung und Werkstatt, die Lehrlinge sind am Samstag dabei.

!! 5.3 Kundenzeitung

„Achleitner aktuell“ erscheint weiter viermal im Jahr, vier Blätter, Auflage 600 Stück. Empfänger sind Kunden der letzten fünf Jahre, Planer, Gemeinden und Lieferanten. Neu ist eine Fassung als E-Mail für alle, die das wünschen.

!! 5.4 Inserate

Statt vieler kleiner Einschaltungen buchen wir drei gezielte: im Februar zum Thema Lehre, im April zur Bausaison und im September im Sonderheft „Bauen und Sanieren“. Der Jahresabschluss bei der Murfelder Rundschau bringt 15 % Nachlass.

!! 5.5 Beschriftung des Fuhrparks

Sechs Fahrzeuge fahren noch mit dem alten Schriftzug von 2011 oder ganz ohne: die drei Montagebusse, der Pritschenwagen, der Lkw mit Ladekran und der Kombi der Projektleitung. Sie werden im ersten Quartal einheitlich foliert (Logo, Slogan, Telefonnummer, Hinweis „Wir bilden Lehrlinge aus“). Die Fahrzeuge stehen jeden Tag auf Baustellen und vor Kundenhäusern. Günstiger kommen wir an keine Werbefläche.

!! 5.6 Vereine und Schulen

Wir unterstützen weiterhin Vereine im Ort, aber mit einem festen Topf und klaren Regeln: nur Nachwuchsarbeit, nur Vereine aus Sankt Veit und den Nachbargemeinden, höchstens 600 EUR je Verein. Anfragen sammelt das Sekretariat, entschieden wird zweimal jährlich. Mit der Mittelschule Sankt Veit vereinbaren wir zwei Werkstatttage für die dritten Klassen.

!! 5.7 Bewertungen und soziale Medien

Nach jeder Abnahme bei Privatkunden übergibt der Monteur eine Karte mit der Bitte um eine Bewertung im Internet. Auf einer Plattform zeigen wir alle zwei Wochen ein Bild aus der Werkstatt oder von einer Baustelle. Roswitha Temmel sammelt die Fotos, die Lehrlinge dürfen mitgestalten. Kein Tanzvideo.
===
## 6. Budget

Im Vorjahr wurden für Werbung rund 21.000 EUR aufgewendet, ohne Plan und ohne die Kosten für den Tag der offenen Tür. Für 2025 beantragen wir 38.500 EUR. Der größte Teil sind einmalige Posten (Website, Fuhrpark).

| Posten | Betrag EUR | einmalig oder laufend |
| Website: Gestaltung, Programmierung, Texte | 9.800 | einmalig |
| Murfelder Baumesse: Standmiete, Standbau, Strom, Drucksorten | 6.800 | 2025 |
| Folierung von sechs Fahrzeugen | 4.200 | einmalig |
| Inserate, drei Schaltungen | 3.600 | laufend |
| Fotograf, zwei Tage, Bildrechte | 3.200 | einmalig |
| Kundenzeitung, Druck und Versand von vier Nummern | 2.900 | laufend |
| Vereine und Schulen | 2.500 | laufend |
| Referenzmappe und Drucksorten | 2.300 | laufend |
| Werbemittel (Meterstäbe, Bleistifte, Kalender) | 1.700 | laufend |
| Reserve | 1.500 | |

>> Summe: 38.500 EUR

Das entspricht rund 0,5 % des Umsatzes. Vergleichbare Betriebe wenden nach Auskunft der Innung zwischen 0,4 und 1 % auf.

Nicht enthalten ist die Arbeitszeit der eigenen Leute. Wir schätzen sie auf 280 Stunden, davon 120 für die Messe.

## 7. Was wir nicht mehr machen

Kein Eintrag mehr in gedruckten Branchenverzeichnissen (bisher 1.150 EUR, keine einzige nachweisbare Anfrage). Keine Kinowerbung. Keine Kugelschreiber: Der Meterstab ist das einzige Werbemittel, das auf einer Baustelle nicht im Müll landet.
===
## 8. Zeitplan

| Monat | Vorhaben | Zuständig |
| Jänner | Auftrag an die Agentur, Fototermine, Folierung beauftragen | Achleitner-Roth |
| Februar | Inserat Lehre, Texte für die Website, Vorbereitung Messestand | Temmel, Lesjak, Prettenthaler |
| März | Baumesse, erste Kundenzeitung, Fahrzeuge fertig | alle |
| April | Website online, Inserat Bausaison | Pölzl |
| Mai | Werkstatttage mit der Mittelschule | Hodžić, Ferstl |
| Juni | Zweite Kundenzeitung, erste Entscheidung über Vereinsanfragen | Temmel |
| September | Inserat Sonderheft, dritte Kundenzeitung | Temmel |
| November | Zweite Entscheidung über Vereinsanfragen, Auswertung | Achleitner-Roth |
| Dezember | Vierte Kundenzeitung, Plan für 2026 | Achleitner-Roth |

## 9. Woran wir den Erfolg messen

Jede Anfrage bekommt im Angebotsbuch ein Feld „Wie sind Sie auf uns gekommen?“. Das Sekretariat fragt am Telefon nach, das Formular auf der Website fragt es ab. Ohne diese Angabe wissen wir in einem Jahr wieder nicht, was gewirkt hat.

Ausgewertet wird im Juni und im November:

| Kennzahl | Stand 2024 | Ziel 2025 |
| Anteil der Angebote außerhalb des Bezirks | 18 % | 25 % |
| Erfolgsquote der Angebote | 31 % | 35 % |
| Bewerbungen für Lehrstellen | 5 | 12 |
| Anfragen über die Website je Monat | 3 | 10 |
| Bewertungen im Internet | 11 | 40 |
| Gespräche auf der Messe mit Kontaktdaten | | 80 |

## 10. Offene Punkte für die Führungsrunde

Erstens: Soll der Tag der offenen Tür jährlich stattfinden? Der Aufwand im September war hoch (rund 9.000 EUR und 400 Arbeitsstunden), die Stimmung im Ort und in der Belegschaft war aber ausgezeichnet. Vorschlag: alle zwei Jahre, das nächste Mal 2026.

Zweitens: Wer ist für das Marketing zuständig? Bisher macht es jeder nebenbei. Vorschlag: Roswitha Temmel bekommt dafür vier Stunden in der Woche und wird in dieser Zeit am Empfang vertreten.

Drittens: Brauchen wir einen englischen Kurztext für Lieferanten und Planer aus dem Ausland? Ein Entwurf liegt bei.

Sankt Veit am Forst, 28.11.2024
Mag. Sabine Achleitner-Roth
""", fusszeile=FUSS_AM)

# --- Serie 5: Kundenzeitung „Achleitner aktuell“ ------------------------------------
def zeitung(nr, monat, editorial, werkstatt, leute, termine, tipp):
    dok(M + f"Kundeninfo/Achleitner_aktuell_2024-{nr}.docx", "docx", f"""
# Achleitner aktuell

!! Nachrichten für Kunden und Partner · Ausgabe {nr}/2024 · {monat}

## Liebe Kundinnen und Kunden, liebe Partner!
{editorial}

Ihr Gerhard Achleitner

## Aus der Werkstatt
{werkstatt}

## Menschen bei Achleitner
{leute}

## Termine
{termine}

## Der Tipp vom Schlosser
{tipp}

Achleitner aktuell erscheint viermal im Jahr. Wenn Sie die Zeitung nicht mehr erhalten möchten, genügt ein Anruf im Sekretariat bei Roswitha Temmel, Tel. 03453 555 40-0.
""", fusszeile=FUSS_AM, autor="R. Temmel")


zeitung(1, "März 2024",
        "Der Winter war mild, und so haben wir heuer schon im Februar mit den ersten Montagen begonnen. Die Auftragsbücher sind gut gefüllt. Wer für den Sommer ein Geländer oder ein Vordach plant, meldet sich am besten jetzt. Von der Anfrage bis zur Montage vergehen derzeit etwa zehn Wochen.",
        "Seit Februar läuft am Standort Bahnhofstraße unsere neue Pulverbeschichtungskabine. Wir können jetzt Bauteile bis sieben Meter Länge im eigenen Haus beschichten und müssen lange Geländer nicht mehr teilen oder außer Haus geben. Das spart Zeit und Transportwege. Die alte Kabine war 22 Jahre in Betrieb.",
        "Neu im Team ist seit Jänner Dipl.-Ing. Katrin Lesjak. Sie leitet unsere Stahlbauprojekte und war zuvor acht Jahre in einem Grazer Ingenieurbüro tätig. Herzlich willkommen! In den Ruhestand verabschiedet haben wir unseren langjährigen Lageristen Franz Url nach 31 Jahren im Betrieb.",
        "Am 26. April bleibt der Betrieb wegen einer Schulung aller Mitarbeiter in Erster Hilfe geschlossen. Der Notdienst für Tore ist erreichbar.",
        "Verzinkte Geländer und Zäune jetzt im Frühjahr mit klarem Wasser abspritzen. Streusalzreste greifen auch die beste Zinkschicht an. Hochdruckreiniger nur mit Abstand verwenden.")

zeitung(2, "Juni 2024",
        "Heuer wird unser Betrieb 37 Jahre alt. Das ist kein rundes Jubiläum, aber ein guter Anlass, wieder einmal die Tore aufzumachen. Am 14. September laden wir zum Tag der offenen Tür. Merken Sie sich den Termin vor, das Programm folgt in der nächsten Ausgabe.",
        "Unsere Bandsäge aus dem Jahr 1998 geht in Pension. Die Nachfolgerin ist bestellt und kommt im Spätsommer aus England. Sie schneidet Träger bis 460 mm Breite auf Gehrung und halbautomatisch. In der Übergangszeit kann es bei Zuschnitten zu kleinen Verzögerungen kommen.",
        "Wir gratulieren Lukas Ferstl! Unser Lehrling im dritten Lehrjahr hat beim Landeslehrlingswettbewerb der Metalltechniker den zweiten Platz erreicht. Sein Werkstück, ein geschmiedeter und geschweißter Kerzenständer, steht im Schaukasten beim Empfang. Ausgebildet hat ihn unser Werkstattleiter Elvir Hodžić.",
        "Betriebsurlaub im Sommer: 5. bis 16. August. In dieser Zeit ist das Büro vormittags besetzt, montiert wird nicht.",
        "Für barrierefreie Umbauten (Handläufe, Rampen) gibt es eine Förderung des Landes. Wir stellen die nötige Bestätigung über die normgerechte Ausführung gerne aus. Fragen Sie beim Aufmaß danach.")

zeitung(3, "September 2024",
        "Danke! Rund 620 Besucherinnen und Besucher sind am 14. September zu unserem Tag der offenen Tür gekommen, weit mehr als erwartet. Die Würstel waren um zwei Uhr aus, das Bier zum Glück nicht. Der Reinerlös der Verpflegung von 1.840 Euro geht an die Freiwillige Feuerwehr Sankt Veit am Forst für die neue Wärmebildkamera.",
        "Die neue Bandsäge ist da, mit etwas Verspätung, und seit Ende September in Betrieb. Außerdem arbeiten wir seit Kurzem mit einem Laserschneidbetrieb aus der Region zusammen. Für Sie heißt das: Zierbleche, Hausnummern und Füllungen nach Ihrem eigenen Muster sind jetzt ohne großen Aufpreis möglich.",
        "Im Herbst haben zwei neue Lehrlinge bei uns begonnen: Jana Kovačič und Tobias Reinisch, beide Metalltechnik. Für den Herbst 2025 vergeben wir wieder zwei Lehrstellen. Schnuppertage sind jederzeit möglich, Anmeldung bei Monika Stradner.",
        "Am 25. Oktober arbeiten wir wegen des Zwickeltags nicht. Zu Allerheiligen bleibt der Betrieb geschlossen.",
        "Vor dem Winter: Laufschienen von Schiebetoren von Laub und Schotter befreien und die Rollen mit einem Tropfen Öl versorgen. Elektrische Antriebe danken es mit einem ruhigen Lauf bei Frost.")

zeitung(4, "Dezember 2024",
        "Ein arbeitsreiches Jahr geht zu Ende. Wir haben heuer über 120 Aufträge für Sie ausgeführt, vom Handlauf bis zur Halle. Für Ihr Vertrauen bedanke ich mich im Namen der ganzen Belegschaft. Statt Weihnachtsgeschenken an Kunden spenden wir auch heuer wieder: 2.500 Euro gehen an den Verein Sonnenschein Murfeld, der Familien mit schwer kranken Kindern begleitet.",
        "Zwischen den Feiertagen wird bei uns nicht gearbeitet, aber umgebaut: Halle 2 bekommt eine neue Beleuchtung und einen zweiten Schweißrauchabzug. Ab 7. Jänner sind wir wieder voll für Sie da.",
        "25 Jahre bei Achleitner: Unser Obermonteur Anton Gschier hat im Dezember 1999 als Schlossergeselle bei uns angefangen. Viele von Ihnen kennen ihn von der Baustelle. Lieber Toni, danke für ein Vierteljahrhundert Verlässlichkeit!",
        "Betriebsurlaub von 23. Dezember 2024 bis 6. Jänner 2025. Der Notdienst für Tore und Schranken ist unter 0664 555 4031 erreichbar. Ab 1. Jänner gelten unsere neuen Regiesätze, die Liste senden wir auf Wunsch zu.",
        "Bei Schnee und Eis kein Streusalz auf verzinkten Außenstiegen und Gitterrosten verwenden. Splitt oder ein chloridfreies Taumittel schonen die Zinkschicht und Ihre Schuhe.")

dok(M + "Pressetext_Tag_der_offenen_Tuer.docx", "docx", """
!! Presseinformation

# Funken, Feuer und ein Schweißsimulator: Achleitner Metallbau öffnet die Werkstore

Sankt Veit am Forst, 2. September 2024. Am Samstag, dem 14. September 2024, lädt die Achleitner Metallbau GmbH von 10 bis 17 Uhr zum Tag der offenen Tür in das Werk in der Industriestraße 8. Der Familienbetrieb besteht seit 37 Jahren und beschäftigt 48 Mitarbeiterinnen und Mitarbeiter.

Besucher können zusehen, wie aus Stahlträgern eine Stiege wird: vom Zuschnitt über das Schweißen bis zur Pulverbeschichtung. Führungen durch die beiden Hallen beginnen zu jeder vollen Stunde. Am Schmiedefeuer zeigt Werkstattleiter Elvir Hodžić beim Schauschmieden, wie eine Rosette für ein Tor entsteht. Kinder dürfen unter Anleitung selbst einen Nagel schmieden und mitnehmen.

Besonders für Jugendliche gedacht ist der Schweißsimulator: Mit Helm und Brenner, aber ohne Hitze und Funken, kann jeder ausprobieren, ob er eine ruhige Hand hat. Die drei besten Nähte des Tages werden prämiert. „Wir suchen jedes Jahr Lehrlinge. Wer einmal selbst geschweißt hat, weiß, ob ihm das liegt“, sagt Geschäftsführer Gerhard Achleitner.

Für die Kleinsten gibt es eine Hüpfburg, für alle anderen Würstel, Getränke und Mehlspeisen der Landjugend. Der Reinerlös kommt der Freiwilligen Feuerwehr Sankt Veit am Forst zugute. Beim Gewinnspiel ist der Hauptpreis eine handgeschmiedete Feuerschale aus der Lehrwerkstatt.

Parkplätze stehen am Firmengelände und beim benachbarten Lagerhaus zur Verfügung. Der Eintritt ist frei. Die Veranstaltung findet bei jedem Wetter statt.

Rückfragen: Roswitha Temmel, Tel. 03453 555 40-0, office@achleitner-metallbau.example
Fotos zur honorarfreien Verwendung senden wir auf Anfrage.
""", autor="R. Temmel")

dok(M + "Referenzliste.xlsx", "xlsx", blaetter=[("Referenzen", [
    ["Referenzliste Achleitner Metallbau, Stand November 2024 (nur mit Zustimmung der Kunden weitergeben)"],
    [],
    ["Jahr", "Auftraggeber", "Ort", "Vorhaben", "Sparte", "Stahl t", "Ansprechperson bei uns"],
    [2022, "Sägewerk Hollerer GmbH", "Hochgreith", "Überdachung Rundholzplatz, 18 x 40 m", "Hallenbau", 46, "G. Achleitner"],
    [2022, "Marktgemeinde Kirchfeld ob Murfeld", "Kirchfeld", "Bushaltestellen, 5 Stück, Stahl und Glas", "Fassaden", 4, "M. Prettenthaler"],
    [2023, "Gemeinde Sankt Veit am Forst", "Sankt Veit am Forst", "Fußgängersteg über den Forstbach, Spannweite 22 m", "Stahlbau", 19, "G. Achleitner"],
    [2023, "Gästehaus Zirngast", "Kirchfeld", "Außenstiege als Fluchtweg, zwei Geschoße", "Stiegen", 4, "M. Prettenthaler"],
    [2023, "Obstbau Pronegg", "Lindegg", "Kühlhalle, Stahltragwerk 15 x 30 m", "Hallenbau", 31, "G. Achleitner"],
    [2024, "Raiffbau Wohnen GmbH", "Sankt Veit am Forst", "Balkone und Stiegengeländer, vier Häuser", "Geländer", 38, "M. Prettenthaler"],
    [2024, "Kernstock Logistik GmbH", "Murfeld", "Zubau Lagerhalle, Stahltragwerk", "Hallenbau", 112, "K. Lesjak"],
    [2024, "Landesklinikum Murfeld", "Murfeld", "Fluchtstiege Trakt C, vier Geschoße", "Stiegen", 14, "K. Lesjak"],
    [2024, "Weingut Tschermonegg", "Lindegg", "Verkostungspavillon, Stahl-Glas-Fassade", "Fassaden", 9, "M. Prettenthaler"],
    [2024, "Hotel-Gasthof Kirchenwirt", "Sankt Veit am Forst", "Außenstiege als zweiter Rettungsweg", "Stiegen", 6, "K. Lesjak"],
    [2024, "Röm.-kath. Pfarre Sankt Veit am Forst", "Sankt Veit am Forst", "Restaurierung Friedhofstor, Schmiedearbeit", "Schlosserei", 0.3, "M. Prettenthaler"],
    [],
    ["Fotos zu allen Vorhaben liegen am Server unter Marketing/Fotos/Referenzen."],
])], autor="R. Temmel")

dok(M + "Messe_Checkliste.txt", "txt", """
MURFELDER BAUMESSE 14.-16.03.2025 - CHECKLISTE STAND
Halle B, Stand 214, 6 x 4 m, Eckstand
Stand: 18.02.2025, Roswitha

ERLEDIGT
[x] Anmeldung und Standmiete bezahlt (Bestätigung vom Veranstalter 09.12.)
[x] Stromanschluss 400 V bestellt (für Schweißsimulator reicht 230 V, aber Beleuchtung!)
[x] Ausstellerausweise: 8 Stück bestellt
[x] Musterstiege: drei Stufen mit Podest, Geländer links Stab, rechts Glas, vorne Seil (Elvir, fertig bis 07.03.)
[x] Farbmuster Pulver: 12 Tafeln A4 vom Lackwerk, sind da
[x] Rollups: 2 Stück neu mit neuem Foto, Agentur liefert 28.02.

OFFEN
[ ] Teppich: anthrazit, 24 m2, beim Messebauer bestellen (Toni fragt nach Preis)
[ ] Prospekte: Referenzmappe 150 Stück, Lehrlingsfolder 200 Stück -> Druckerei bis 05.03.
[ ] Meterstäbe 300 Stück (Lieferung zugesagt KW 10)
[ ] Gewinnspiel: Karten drucken, Box, Preis = Feuerschale aus der Lehrwerkstatt (Lukas)
[ ] Kontaktformular Block, 5 Stück, mit Feld "Wie sind Sie auf uns gekommen?"
[ ] Standdienst einteilen:
      Fr 14.03. 9-18 Uhr: Prettenthaler, Hodzic
      Sa 15.03. 9-18 Uhr: Lesjak, Gschier, Lehrlinge Ferstl + Kovacic
      So 16.03. 9-17 Uhr: Achleitner G., Prettenthaler
[ ] Aufbau Do 13.03. ab 12 Uhr: Pritschenwagen + Bus, 3 Mann, Hubwagen mitnehmen
[ ] Abbau So ab 17 Uhr, Halle muss bis 22 Uhr leer sein
[ ] Kaffeemaschine, Wasser, Becher, Verlängerungskabel, Klebeband, Erste-Hilfe-Tasche
[ ] Firmenhemden für alle im Standdienst, Größen bei Monika melden

NICHT VERGESSEN
- Parkkarte für Aussteller gilt nur am Parkplatz Ost
- Schweißsimulator NICHT unbeaufsichtigt lassen (war beim Tag der offenen Tür fast kaputt)
- Nach der Messe: alle Kontakte binnen einer Woche anrufen!
""")

dok(M + "scan_0340.pdf", "scan", """
>> Murfelder Rundschau · Medienhaus Murfeld GmbH
>> Anzeigenabteilung · Hauptplatz 3, 8470 Murfeld
>> Tel. 03472 555 120 · Fax 03472 555 129

!! TELEFAX an Achleitner Metallbau, Frau Temmel

>> Murfeld, 15.01.2025

!! Ihr Inserat im Themenschwerpunkt „Lehre & Karriere“

Sehr geehrte Frau Temmel,

danke für das Telefonat. Wie besprochen unser Angebot für die Ausgabe vom 12. Februar 2025 (Auflage 21.400 Stück, an alle Haushalte):

| Format | Größe mm | Preis netto EUR |
| 1/8 Seite | 98 x 65 | 390,00 |
| 1/4 Seite | 98 x 135 | 680,00 |
| 1/2 Seite quer | 200 x 135 | 1.190,00 |
| 1/1 Seite | 200 x 275 | 2.150,00 |

Alle Preise vierfärbig, zuzüglich 5 % Anzeigenabgabe und 20 % USt.

Ab 1/4 Seite gibt es einen redaktionellen Beitrag über Ihren Betrieb in gleicher Größe kostenlos dazu. Text und Foto liefern Sie, wir gestalten.

Anzeigenschluss: Freitag, 31.01.2025. Druckunterlagen als PDF bis 04.02.2025.

Bei sechs Schaltungen im Kalenderjahr erhalten Sie 15 % Nachlass, bei drei Schaltungen 8 %.

Mit freundlichen Grüßen
Gabriele Strohmeier
Anzeigenberatung
""", guete="fax", nn=True, schrift="mono")

dok(M + "IMG_2755.jpg", "foto", """
>> SV Sankt Veit am Forst
>> Sektion Fußball · Nachwuchs

>> Sankt Veit, 4. November 2024

Sehr geehrter Herr Achleitner!

Unsere U12 spielt seit Herbst in der Leistungsklasse und braucht neue Dressen. Die alten sind sechs Jahre alt und den Burschen und Mädchen längst zu klein.

Wir möchten Sie höflich fragen, ob Ihre Firma als Sponsor für einen Satz Dressen zur Verfügung stehen würde. Benötigt werden 18 Garnituren (Leiberl, Hose, Stutzen) mit Nummern. Die Kosten betragen laut Angebot des Sporthauses 1.260 Euro.

Als Dank kommt Ihr Firmenlogo auf die Brust der Leiberl, und wir hängen für zwei Saisonen eine Bandenwerbung (3 x 1 m) an der Längsseite des Hauptplatzes auf. Bei der Dressenübergabe laden wir die Zeitung ein.

Drei Kinder Ihrer Mitarbeiter spielen übrigens in dieser Mannschaft.

Mit sportlichen Grüßen
Erwin Tatzl, Jugendleiter
Tel. 0664 555 7120
""", nn=True)

dok(M + "Company_Profile_EN.docx", "docx", """
# Achleitner Metallbau GmbH: Company Profile

!! Structural steel · Metalwork · Railings · Facades

## Who we are
Achleitner Metallbau is a family-owned steel construction and metalwork company based in Sankt Veit am Forst, Styria, Austria. Founded in 1987 by Gerhard Achleitner, the company today employs 48 people, including six apprentices, and has an annual turnover of about EUR 7.4 million.

## What we do
We design, manufacture, coat and install steel structures: industrial buildings and extensions, footbridges, escape staircases, balcony and stair railings in steel, stainless steel and glass, steel-and-glass facades, canopies and gates. Design and structural analysis are done in-house using 3D CAD. Fabrication takes place in two workshops with a total floor area of 2,400 m². Hot-dip galvanizing is carried out by a long-standing partner, powder coating in our own plant for parts up to 7 m in length.

## Certification
Our factory production control is certified to EN 1090-2 up to execution class EXC2, and our quality management system to ISO 9001. All welders hold valid qualifications to EN ISO 9606-1. Welding coordination is provided by our technical manager.

## For suppliers
We purchase about 600 tonnes of steel sections, hollow sections and plate per year. Material for load-bearing components must be supplied with inspection certificate 3.1 to EN 10204. Our purchasing conditions and delivery times are available on request from our purchasing department: einkauf@achleitner-metallbau.example

## Contact
Achleitner Metallbau GmbH, Industriestraße 8, 8472 Sankt Veit am Forst, Austria
Phone +43 3453 555 40-0 · office@achleitner-metallbau.example
Managing director: Gerhard Achleitner · Commercial manager: Sabine Achleitner-Roth
""", autor="S. Achleitner-Roth")

dok(M + "Mappe5.xlsx", "xlsx", blaetter=[("Auswertung", [
    ["Kundenbefragung Herbst 2024: Privatkunden und Hausverwaltungen mit Auftrag seit 2022"],
    ["Versendet: 180 Fragebögen, Rücklauf: 46 (25,6 %). Noten 1 (sehr gut) bis 5 (nicht genügend)."],
    [],
    ["Frage", "Note Durchschnitt", "Anzahl Antworten", "Anzahl Note 4 oder 5"],
    ["Freundlichkeit am Telefon und im Büro", 1.3, 46, 0],
    ["Beratung und Aufmaß vor Ort", 1.5, 45, 1],
    ["Wartezeit auf das Angebot", 2.9, 46, 14],
    ["Verständlichkeit des Angebots", 1.9, 44, 2],
    ["Einhaltung des zugesagten Montagetermins", 2.2, 46, 6],
    ["Sauberkeit und Auftreten der Monteure", 1.4, 46, 1],
    ["Qualität der Ausführung", 1.4, 46, 1],
    ["Preis im Verhältnis zur Leistung", 2.1, 43, 3],
    ["Erreichbarkeit nach der Montage", 1.8, 39, 2],
    [],
    ["Würden Sie uns weiterempfehlen? Ja: 43, vielleicht: 2, nein: 1"],
    ["Wie sind Sie auf uns gekommen? Empfehlung 28, Baumeister oder Architekt 9, Website 4, Inserat oder Fahrzeug 5"],
    [],
    ["Häufigste Anmerkungen im Freitext"],
    ["„Drei Wochen auf das Angebot gewartet, zweimal nachgefragt“ (sinngemäß 9 Mal)"],
    ["„Monteure sehr ordentlich, haben sogar gekehrt“ (sinngemäß 7 Mal)"],
    ["„Montage um eine Woche verschoben, erst am Vortag angerufen“ (4 Mal)"],
    ["„Rechnung kam erst nach zwei Monaten“ (3 Mal)"],
])], nn=True, autor="R. Temmel")


# ===========================================================================
# Fragen
# ===========================================================================
FRAGEN = [
    # --- wortgleich ---------------------------------------------------------
    ("Sicherheitsdatenblatt Schutzgas Argon Kohlendioxid Erstickungsgefahr",
     L + "Schweisstechnik_Hirschmugl/Sicherheitsdatenblatt_Ferromix_M21.pdf", "wortgleich"),
    ("Arbeitsnachweis Mobilkran Lindegg Einsatzzeit", L + "Kranverleih_Hoedl/IMG_1184.jpg", "wortgleich"),
    ("Reklamationsübersicht 2024 Verursacher Pulverbeschichtung Kosten", K + "Reklamationen/Reklamationsuebersicht_2024.xlsx", "wortgleich"),
    ("Bedarfsmeldung Hodžić Kontaktrohre Gasdüsen Zinkspray", E + "IMG_2040.jpg", "wortgleich"),
    ("Unternehmenspräsentation Maschinenpark Abkantpresse Presskraft", M + "Firmenpraesentation_2024.pptx", "wortgleich"),
    ("Preisanfrage Hohlprofile S355 Hallenzubau drei Händler", E + "Preisanfrage_PA-2024-019_Hohlprofile.docx", "wortgleich"),
    # --- umschrieben --------------------------------------------------------
    ("Welche Privatkundin droht uns wegen der Verfärbungen mit einem Sachverständigen?", K + "Hirzberger/scan_0412.pdf", "umschrieben"),
    ("Welcher Holzbetrieb will bei seiner Überdachung nachträglich noch einen Pfeiler dazu?", K + "Tischlerei_Draxler/fax_20240522.pdf", "umschrieben"),
    ("Wann wird das hergerichtete Eingangsgitter vom Gottesacker eingeweiht?", K + "Pfarre_Sankt_Veit/IMG_2291.jpg", "umschrieben"),
    ("Weshalb kamen die Mieter mit ihren Wagen plötzlich nicht aus dem Keller heraus?", K + "Kollmann_Immobilien/Schriftverkehr_Garagentor.txt", "umschrieben"),
    ("Müssen wir den neuen Aufschlag vom Eisenhändler auch für Material zahlen, das schon vorher geordert war?",
     L + "Stahlhandel_Murtal/scan_0087.pdf", "umschrieben"),
    ("Ab welcher Stückzahl sollen wir Flexscheiben fürs Nirosta nachordern?", E + "Mindestbestaende_Lager.xlsx", "umschrieben"),
    ("Aus welchen Gründen springen Interessenten nach unserem Offert meistens ab?", M + "Präsentation1.pptx", "umschrieben"),
    ("Was haben wir mit dem Trägerlieferanten an Rückvergütung ab Jänner ausgemacht?", E + "Dokument2.docx", "umschrieben"),
    ("Wer haftet für die beim Abladen zersprungene Scheibe?", L + "Glas_Lackner/Reklamation_Glasbruch_Oktober.docx", "umschrieben"),
    ("Wie teuer ist beim Lokalblatt eine halbseitige Einschaltung im Lehrlingsheft?", M + "scan_0340.pdf", "umschrieben"),
    # --- nummer -------------------------------------------------------------
    ("SO-51064", L + "Brightforge/Order_Acknowledgement.pdf", "nummer"),
    ("Angebot GL-24-1093", L + "Glas_Lackner/scan_0231.pdf", "nummer"),
    ("Lieferschein 2406-1187", L + "Schweisstechnik_Hirschmugl/IMG_0457.jpg", "nummer"),
    ("WE-2024-037", E + "scan_0155.pdf", "nummer"),
    # --- tippfehler ---------------------------------------------------------
    ("angbot fruhman windschuz gastgarten", K + "Baeckerei_Fruhmann/Angebot_AN-2024-212.pdf", "tippfehler"),
    ("preislste lohnverzinkng obersteier 2024", L + "Verzinkerei_Obersteier/Preisliste_Lohnverzinkung_2024.pdf", "tippfehler"),
    ("angebotsvergl bandsage brightforge wolfl", E + "Angebotsvergleich_Bandsaege.xlsx", "tippfehler"),
    ("sponsoring anfrge fussbal u12 dressen", M + "IMG_2755.jpg", "tippfehler"),
    # --- serie --------------------------------------------------------------
    ("Was haben wir dem Landwirt in Lindegg für die Dacheindeckung seines Unterstands angeboten?", K + "Schantl/Angebot_AN-2024-177.pdf", "serie"),
    ("Wie viele Zierteile sollen laut Angebot für das Friedhofstor nachgeschmiedet werden?", K + "Pfarre_Sankt_Veit/Angebot_AN-2024-189.pdf", "serie"),
    ("Bei welcher Reklamation war ein Zahlendreher zwischen Aufmaßblatt und Fertigungszeichnung schuld?",
     K + "Reklamationen/Reklamationsbericht_REK-2024-03.pdf", "serie"),
    ("Reklamationsbericht zum wackelnden Geländer auf der Holzstiege: Was war die Ursache?",
     K + "Reklamationen/Reklamationsbericht_REK-2024-05.pdf", "serie"),
    ("Was kostet Formrohr 120 x 120 x 5 laut Kundenpreisliste vom Stahlhandel im dritten Quartal 2024?",
     L + "Stahlhandel_Murtal/Preisliste_2024_Q3.xlsx", "serie"),
    ("Preis für IPE 200 beim Stahlhandel Murtal im zweiten Quartal 2024", L + "Stahlhandel_Murtal/Preisliste_2024_Q2.xlsx", "serie"),
    ("Wie viele Tafeln Tränenblech haben wir im Oktober 2024 beim Stahlhandel bestellt?", E + "Bestellungen/BE-2024-0445.pdf", "serie"),
    ("In welcher Ausgabe von Achleitner aktuell stand der zweite Platz unseres Lehrlings beim Landeslehrlingswettbewerb?",
     M + "Kundeninfo/Achleitner_aktuell_2024-2.docx", "serie"),
    # --- lang ---------------------------------------------------------------
    ("Was verlangen wir, wenn wir den Notabgang am Wirtshaus alle zwölf Monate kontrollieren kommen?",
     K + "Kirchenwirt_Paierl/Angebot_AN-2024-203_Aussenstiege.pdf", "lang"),
    ("Welche Reserveteile wollen wir uns für die britische Neuanschaffung vorsorglich hinlegen?",
     L + "Bewertung/Lieferantenbewertung_2024.pdf", "lang"),
    ("Darf ich die Flasche Wein annehmen, die mir ein Außendienstler zu Weihnachten mitbringt?", E + "Einkaufsrichtlinie_2024.pdf", "lang"),
    ("Bis wann müssen wir uns beim Zinkbetrieb rühren, wenn wir etwas zu bemängeln haben?", L + "Verzinkerei_Obersteier/scan_0102.pdf", "lang"),
    ("Wie viel Geld ist fürs Bekleben unserer Autos vorgesehen?", M + "Marketingplan_2025.pdf", "lang"),
    # --- fremdsprache -------------------------------------------------------
    ("Wie oft muss bei der neuen Bandsäge das Hydrauliköl gewechselt werden?", L + "Brightforge/BF-HBS-460_Operating_Manual.pdf", "fremdsprache"),
    ("Müssen wir den defekten Vorschubantrieb der Säge an den Hersteller zurückschicken, und bis wann?",
     L + "Brightforge/scan_0299.pdf", "fremdsprache"),
    ("What are the curing temperature and time for the facade powder coating?",
     L + "Lackwerk_Suedsteiermark/Technisches_Merkblatt_TM-4410.pdf", "fremdsprache"),
]
