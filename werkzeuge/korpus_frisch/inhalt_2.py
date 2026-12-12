# -*- coding: utf-8 -*-
"""Vertrauliche Unterlagen: Kunden, Verträge, Buchhaltung, Einkauf."""
from geruest import *  # noqa: F401,F403

ABS = f"{FIRMA} · {F_STR} · {F_PLZ} {F_ORT}"
ABS_T = f"Achental Holzwerkstätten · {T_STR} · {T_PLZ} {T_ORT}"


@dok("Kunden/Angebot_A-2026-0412_Kueche_Aigner.pdf", "vertraulich",
     "Angebot an Privatkundin: Anschriftenfeld ohne Stichwort, Straße 'Am Anger 3' ohne Straße/Weg/Gasse")
def angebot():
    return [
        ABS,
        BLOCK(AIGNER),
        ("rechts", f"Angebot Nr. A-2026-0412\nKunden-Nr. 20731\nGrassau, 18. September 2026\n"
                   f"Bearbeitet von: {N(DEMIR)}, Tel. {T('08641 97532-17')}"),
        ("h", "Angebot Einbauküche nach Maß"),
        AN(AIGNER),
        "vielen Dank für das Gespräch bei Ihnen zu Hause und für Ihr Vertrauen. Auf Grundlage des Aufmaßes "
        "vom 9. September und des Entwurfs Variante B bieten wir Ihnen an:",
        ("t", [
            ["Pos.", "Beschreibung", "Menge", "Einzelpreis €", "Gesamt €"],
            ["1", "Küchenzeile L-Form 3,60 x 2,40 m, Korpus Dekorspan weiß, Fronten Eiche furniert, "
                  "geölt, grifflos mit Griffleiste", "1", 11840.0, 11840.0],
            ["2", "Hochschrankwand 1,80 m mit Nischen für Backofen und Kühlgerät, innen Auszüge", "1", 4260.0, 4260.0],
            ["3", "Arbeitsplatte Naturstein Nero Assoluto, satiniert, 30 mm, mit Ausschnitten", "5,9 lfm", 480.0, 2832.0],
            ["4", "Sitzfenster mit Schubkasten, Eiche massiv", "1", 1390.0, 1390.0],
            ["5", "Lieferung und Montage, Anschluss von Spüle und Geräten", "pauschal", 1850.0, 1850.0],
            ["", "Summe netto", "", "", 22172.0],
            ["", "Mehrwertsteuer 19 %", "", "", 4212.68],
            ["", "Angebotssumme brutto", "", "", 26384.68],
        ]),
        "Elektrogeräte sind nicht enthalten. Gern bestellen wir die Geräte Ihrer Wahl mit und bauen sie ein. "
        "Die Demontage der alten Küche übernehmen wir auf Wunsch für 380,00 Euro netto.",
        "Lieferzeit: etwa 9 Wochen nach Auftrag und Freigabe der Werkzeichnung. Zahlung: 40 % bei Auftrag, "
        "40 % bei Lieferung, Rest nach Abnahme. An dieses Angebot halten wir uns bis zum 31. Oktober 2026 "
        "gebunden.",
        f"Für Fragen erreichen Sie mich auch unter {M(DEMIR.mail)}. Ich würde mich freuen, wenn wir Ihre "
        f"Küche bauen dürfen.",
        f"Mit freundlichen Grüßen\n\n{N(DEMIR)}\nPlanung",
        fuss(),
    ]


@dok("Buchhaltung/Rechnung_RE-2026-1187.pdf", "vertraulich",
     "Rechnung an eine Firma: nur Geschäftsanschriften, Ansprechpartner mit Namen, IBAN im Fuß; keine Wohnanschrift")
def rechnung_firma():
    return [
        ABS,
        f"Hotel Kaiserblick Betriebs GmbH\nz. Hd. {HF(HOERL)}\nKaiserbergstraße 1\n6352 Ellmau\nÖsterreich",
        ("rechts", "Rechnung Nr. RE-2026-1187\nRechnungsdatum 30.09.2026\nLeistungszeitraum 08/2026–09/2026\n"
                   "Ihre UID: ATU 6455 5098\nUnsere Auftrags-Nr. 2026-0288"),
        ("h", "1. Abschlagsrechnung – Innenausbau Zimmer, 2. Bauabschnitt"),
        "Sehr geehrte Damen und Herren,",
        "gemäß Werkvertrag vom 15. Juni 2026, § 5, berechnen wir Ihnen nach Lieferung des Materials und "
        "Fertigstellung des Musterzimmers 212 den ersten Abschlag:",
        ("t", [
            ["Pos.", "Leistung", "Betrag €"],
            ["1", "Auftragssumme netto laut Werkvertrag (12 Zimmer, Wandverkleidung, Betten, Schränke)", 286400.0],
            ["2", "1. Abschlag 30 % nach Fertigstellung Musterzimmer", 85920.0],
            ["3", "Zusatzauftrag Nr. 1: Kofferablage Zirbe, 12 Stück, zu 100 %", 5880.0],
            ["", "Rechnungsbetrag netto", 91800.0],
            ["", "Umsatzsteuer 0 % (Bauleistung in Österreich, Übergang der Steuerschuld)", 0.0],
            ["", "Zu zahlen", 91800.0],
        ]),
        "Die Steuerschuld geht auf den Leistungsempfänger über (Reverse Charge, § 19 Abs. 1a UStG 1994).",
        "Bitte überweisen Sie den Betrag bis zum 14. Oktober 2026 ohne Abzug auf das unten genannte Konto und "
        "geben Sie die Rechnungsnummer an.",
        f"Rückfragen zur Rechnung beantwortet {N(MAIER)}, Buchhaltung, Telefon {T('+49 8641 97532-13')}, "
        f"{M('buchhaltung@achental-holzwerkstaetten.de')}.",
        "Mit freundlichen Grüßen\nAchental Holzwerkstätten GmbH",
        fuss(iban=True),
    ]


@dok("Buchhaltung/Rechnung_RE-T-2026-0203_Oberhauser.pdf", "vertraulich",
     "Rechnung an Privatkunden in Tirol: Titel vor dem Namen, 'Kirchgasse 7', vierstellige PLZ, AT-IBAN")
def rechnung_privat():
    return [
        ABS_T,
        BLOCK(OBERHAUSER),
        ("rechts", "Rechnung Nr. RE-T-2026-0203\nKufstein, am 6. Oktober 2026\nLieferdatum: 1. Oktober 2026"),
        ("h", "Rechnung"),
        AN(OBERHAUSER).replace("Herr ", "Herr Dipl.-Ing. "),
        "wir bedanken uns für Ihren Auftrag und verrechnen wie vereinbart:",
        ("t", [
            ["Pos.", "Bezeichnung", "Menge", "Preis €", "Betrag €"],
            ["1", "Garderobenschrank Vorraum, Eiche furniert, 2,45 x 2,60 m, drei Drehtüren, Sitznische", "1", 4380.0, 4380.0],
            ["2", "Schuhauszug mit Vollauszug, 4 Ebenen", "2", 265.0, 530.0],
            ["3", "LED-Beleuchtung Sitznische mit Sensor", "1", 148.0, 148.0],
            ["4", "Lieferung und Montage in Ebbs", "pauschal", 420.0, 420.0],
            ["", "Summe netto", "", "", 5478.0],
            ["", "20 % USt.", "", "", 1095.6],
            ["", "Rechnungsbetrag", "", "", 6573.6],
            ["", "abzüglich Anzahlung vom 03.08.2026", "", "", -2600.0],
            ["", "Restbetrag", "", "", 3973.6],
        ]),
        "Zahlbar binnen 10 Tagen ab Rechnungsdatum ohne Abzug. Die Ware bleibt bis zur vollständigen Bezahlung "
        "unser Eigentum.",
        "Pflegehinweis: Geölte Oberflächen bitte nur nebelfeucht wischen und einmal im Jahr mit dem "
        "beiliegenden Pflegeöl auffrischen.",
        f"Für Rückfragen: {N(JOVANOVIC)}, {T('05372 61234-10')}",
        "Mit freundlichen Grüßen aus Kufstein",
        fuss(iban=True, tirol=True),
    ]


@dok("Kunden/Kundenliste_Privatkunden.xlsx", "vertraulich",
     "Kundenliste: Name/Vorname, Straße, PLZ (als Zahl), Ort in getrennten Spalten; deutsche und österreichische Formate")
def kundenliste():
    k = ["Kd.-Nr.", "Anrede", "Titel", "Nachname", "Vorname", "Straße", "PLZ", "Ort", "Land", "Telefon", "E-Mail",
         "Letzter Auftrag", "Newsletter"]
    weitere = [
        P("Hildegard", "Zeller", "Wendelsteinstr. 28", "83098", "Brannenburg", frau=True, tel="08034 555871"),
        P("Rupert", "Thalhammer", "Obere Dorfstr. 3", "83250", "Marquartstein", tel="08641 555019", mail="thalhammer.rupert@t-online.de"),
        P("Ingrid", "von Perfall", "Schloßberg 1", "83123", "Amerang", frau=True, tel="08075 555 44", mail="i.perfall@gmx.de"),
        P("Franz Xaver", "Gschwendtner", "Kufsteiner Str. 112 b", "83088", "Kiefersfelden", tel="08033 555290"),
        P("Annemarie", "Schwaiger", "Dorf 44", "6306", "Söll", frau=True, land="AT", tel="05333 555 71", mail="schwaiger.annemarie@aon.at"),
        P("Dragan", "Petrović", "Kaiserjägerstraße 9/2/14", "6020", "Innsbruck", land="AT", tel="0676 555 41 02", mail="dragan.petrovic@gmx.at"),
        P("Marlene", "Hochfilzer", "Unterberg 17", "6380", "St. Johann in Tirol", frau=True, land="AT", tel="05352 555 603"),
        P("Sebastian", "Lang", "St.-Georg-Str. 5", "83362", "Surberg", tel="0861 555 9920", mail="sebastian.lang@web.de"),
        P("Ursula", "Mayer-Köhldorfner", "An der Leiten 14", "83355", "Grabenstätt", frau=True, tel="08661 555348"),
        P("Peter", "Astl", "Weidach 6a", "6345", "Kössen", titel="Mag.", land="AT", tel="+43 5375 555 29", mail="p.astl@aon.at"),
    ]
    alle = [AIGNER, OBERHAUSER, STADLER, BRANDL, PICHLER, KREUZER, FISCHBACHER, NEUMAYR, DAXENBERGER, HAAS] + weitere
    auftrag = ["Küche 09/2026", "Garderobe 10/2026", "Aufmaß Schlafzimmer 10/2026", "Esstisch 03/2026",
               "Wohnwand 10/2026", "Eckbank 05/2025", "Fenster Wartung 2026", "Schrank 08/2026", "Treppe 11/2025",
               "Stube 10/2026", "Küche 2019", "Haustür 04/2024", "Bibliothek 06/2026", "Zimmertüren 02/2026",
               "Bad 07/2025", "Kinderzimmer 09/2026", "Stube 12/2024", "Büro 01/2026", "Küche 05/2026",
               "Vorraum 08/2025"]
    z = [k]
    for i, p in enumerate(alle):
        ARTEN.update({"name", "wohnanschrift"})
        z.append([20701 + i * 7, "Frau" if p.frau else "Herr", p.titel, p.nach, p.vor, p.strasse, int(p.plz), p.ort,
                  "A" if p.land == "AT" else "D", T(p.tel), M(p.mail) if p.mail else "", auftrag[i],
                  "ja" if i % 3 else "nein"])
    return {"Privatkunden": z}


@dok("Kunden/Lieferschein_LS-2026-0933.pdf", "vertraulich",
     "Lieferschein an Privatkundin mit c/o-Anschrift; Übernahme durch Dritte, Fahrer mit Namen")
def lieferschein():
    return [
        ABS,
        f"Lieferanschrift:\n{N(NEUMAYR)}\n{AZ(NEUMAYR)}",
        ("rechts", "Lieferschein Nr. LS-2026-0933\nAuftrag 2026-0355\nLieferdatum 22.10.2026\nTour 3, Bus 2"),
        ("h", "Lieferschein"),
        ("t", [
            ["Pos.", "Menge", "Einheit", "Bezeichnung", "Kolli"],
            ["1", "1", "Stück", "Kleiderschrank 3-türig, Kirschbaum furniert, zerlegt, 2,10 x 2,30 x 0,62 m", "7"],
            ["2", "2", "Stück", "Nachtkästchen Kirschbaum mit Schubkasten", "2"],
            ["3", "1", "Stück", "Bettgestell 180 x 200 cm, Kirschbaum massiv, mit Mittelsteg", "4"],
            ["4", "1", "Satz", "Beschlagbeutel, Montageanleitung, Pflegeöl 250 ml", "1"],
        ]),
        f"Telefonische Anmeldung 30 Minuten vor Ankunft unter {T(NEUMAYR.tel)} erbeten. Anlieferung über die "
        "Hofeinfahrt, 2. Obergeschoss ohne Aufzug. Bitte Treppenhaus-Schutz mitnehmen.",
        "Die Ware wurde vollständig und ohne sichtbare Schäden übernommen.",
        f"Ausgeliefert durch: {N(OBERMUELLER)} und {N(SCHMID)}",
        "Ort, Datum: ______________________     Unterschrift Empfänger: ______________________",
        "Bemerkungen des Empfängers: ____________________________________________",
        "Eine Rechnung erhalten Sie gesondert per Post. Dieser Lieferschein ist keine Rechnung.",
        fuss(gf=False),
    ]


@dok("Scans/img_20261003_114502.jpg", "vertraulich",
     "Abfotografiertes SEPA-Mandat einer Privatkundin (Name, Anschrift, IBAN ohne Leerzeichen); "
     "nichtssagender Dateiname, falscher Ordner", scan=True, foto=True)
def sepa():
    p = FISCHBACHER
    return [
        ("h", "SEPA-Lastschriftmandat"),
        f"Zahlungsempfänger: {FIRMA}, {F_STR}, {F_PLZ} {F_ORT}\n"
        "Gläubiger-Identifikationsnummer: DE47ZZZ00001555012\nMandatsreferenz: WV-2026-0058",
        "Ich ermächtige die Achental Holzwerkstätten GmbH, Zahlungen von meinem Konto mittels Lastschrift "
        "einzuziehen. Zugleich weise ich mein Kreditinstitut an, die von der Achental Holzwerkstätten GmbH "
        "auf mein Konto gezogenen Lastschriften einzulösen.",
        "Hinweis: Ich kann innerhalb von acht Wochen, beginnend mit dem Belastungsdatum, die Erstattung des "
        "belasteten Betrags verlangen. Es gelten dabei die mit meinem Kreditinstitut vereinbarten Bedingungen.",
        ("t", [
            ["Kontoinhaber", N(p)],
            ["Straße und Hausnummer", STR(p)],
            ["Postleitzahl und Ort", f"{PLZ(p)} {ORT(p)}"],
            ["Kreditinstitut", "Sparkasse Traunstein-Trostberg"],
            ["IBAN", IB(p.iban, eng=True)],
            ["Zahlungsart", "wiederkehrende Zahlung"],
            ["Verwendung", "Wartungsvertrag Holzfenster und Haustür, jährlich 189,00 Euro"],
        ]),
        "Chieming, 28.09.2026",
        "Unterschrift: R. Fischbacher",
    ]


@dok("Kunden/Werkvertrag_Innenausbau_Hotel_Kaiserblick.docx", "vertraulich",
     "Vertrag zwischen zwei Firmen: nur Geschäftsanschriften, Vertreter und Bauleiter mit Namen")
def werkvertrag():
    return [
        ("h", "Werkvertrag über Innenausbauarbeiten"),
        f"zwischen der\nHotel Kaiserblick Betriebs GmbH, Kaiserbergstraße 1, 6352 Ellmau, FN 455501 k, "
        f"vertreten durch die Geschäftsführerin {N(HOERL)}\n– im Folgenden Auftraggeber –",
        f"und der\n{T_NAME}, {T_STR}, {T_PLZ} {T_ORT}, vertreten durch den Geschäftsführer {N(ACHLEITNER)}\n"
        "– im Folgenden Auftragnehmer –",
        "§ 1 Gegenstand\nDer Auftragnehmer übernimmt die Herstellung, Lieferung und Montage der "
        "Zimmereinrichtung für zwölf Gästezimmer im zweiten Obergeschoss (Zimmer 201 bis 212) nach den Plänen "
        "des Planungsbüros des Auftragnehmers, Stand 28. Mai 2026, und dem Leistungsverzeichnis vom 2. Juni "
        "2026. Beide sind Bestandteil dieses Vertrags.",
        "§ 2 Vergütung\nDie Vergütung beträgt pauschal 286.400,00 Euro netto. Zusatzleistungen werden nur "
        "vergütet, wenn sie vor der Ausführung schriftlich beauftragt wurden. Stundenlohnarbeiten werden mit "
        "64,00 Euro netto je Stunde und Monteur abgerechnet.",
        "§ 3 Termine\nMusterzimmer bis 25. September 2026. Montage der übrigen Zimmer vom 9. November bis "
        "11. Dezember 2026. Der Auftraggeber stellt die Zimmer besenrein, beheizt und mit fertigen Böden zur "
        "Verfügung. Bei Überschreitung des Endtermins aus Gründen, die der Auftragnehmer zu vertreten hat, "
        "fällt eine Vertragsstrafe von 0,2 % der Auftragssumme je Werktag an, höchstens 5 %.",
        "§ 4 Ausführung\nVerwendet werden Zirbe und Fichte Altholz aus Tirol sowie Eiche aus bayerischen "
        f"Forsten. Bauleiter des Auftragnehmers ist {N(EGGER)}. Ansprechpartnerin des Auftraggebers auf der "
        f"Baustelle ist die Hausdame. Für die Dauer der Montage stellt der Auftraggeber kostenlos zwei "
        "Doppelzimmer für die Monteure.",
        "§ 5 Zahlung\n30 % nach Fertigstellung des Musterzimmers, 40 % nach Lieferung, 25 % nach Abnahme, 5 % "
        "nach Ablauf von zwölf Monaten als Haftrücklass, ablösbar durch Bankgarantie.",
        "§ 6 Gewährleistung\nDie Gewährleistungsfrist beträgt drei Jahre ab Abnahme. Es gilt die ÖNORM B 2110, "
        "soweit dieser Vertrag nichts anderes bestimmt.",
        "§ 7 Vertraulichkeit\nBeide Seiten behandeln Preise, Pläne und Kalkulationsgrundlagen vertraulich. "
        "Der Auftragnehmer darf das Projekt nach Fertigstellung als Referenz nennen und mit Zustimmung des "
        "Auftraggebers Fotos veröffentlichen.",
        "§ 8 Schlussbestimmungen\nÄnderungen bedürfen der Schriftform. Es gilt österreichisches Recht. "
        "Gerichtsstand ist Kufstein.",
        f"Ellmau, am 15. Juni 2026\n\n______________________          ______________________\n"
        f"{N(HOERL)}                              {N(ACHLEITNER)}\nAuftraggeber                              Auftragnehmer",
    ]


@dok("Geschaeftsfuehrung/Mietvertrag_Lagerhalle_Tacherting.pdf", "vertraulich",
     "Gewerbemietvertrag: Vermieter ist Privatperson, Wohnanschrift im Fließtext ('wohnhaft in'), IBAN für die Miete", serif=True)
def mietvertrag():
    p = UNTERRAINER
    return [
        ("h", "Mietvertrag über gewerbliche Lagerflächen"),
        f"Zwischen Herrn {N(p)}, wohnhaft in {ORT(p)}, {STR(p)} (PLZ {PLZ(p)}), – nachfolgend Vermieter – "
        f"und der {FIRMA}, {F_STR}, {F_PLZ} {F_ORT}, vertreten durch den Geschäftsführer {N(ACHLEITNER)}, "
        "– nachfolgend Mieterin – wird folgender Mietvertrag geschlossen:",
        "§ 1 Mietgegenstand\nVermietet wird die Lagerhalle auf dem Grundstück Gewerbering 8 in 83342 Tacherting, "
        "Flurstück 412/3, mit einer Nutzfläche von 620 Quadratmetern, dazu die befestigte Freifläche vor dem "
        "Hallentor mit rund 150 Quadratmetern. Die Halle ist unbeheizt, trocken und mit einem Sektionaltor "
        "4,00 x 4,20 Meter ausgestattet.",
        "§ 2 Mietzweck\nDie Mieterin nutzt die Halle zur Lagerung von Schnittholz, Plattenmaterial und "
        "Halbfertigteilen. Lacke, Lösemittel und andere Gefahrstoffe dürfen nicht gelagert werden. "
        "Eine Untervermietung bedarf der schriftlichen Zustimmung des Vermieters.",
        "§ 3 Mietzeit\nDas Mietverhältnis beginnt am 1. Januar 2027 und wird auf fünf Jahre fest geschlossen. "
        "Es verlängert sich um jeweils zwei Jahre, wenn es nicht zwölf Monate vor Ablauf schriftlich "
        "gekündigt wird.",
        "§ 4 Miete und Nebenkosten\nDie monatliche Miete beträgt 3.410,00 Euro zuzüglich der gesetzlichen "
        "Umsatzsteuer, auf die der Vermieter optiert hat. Hinzu kommt eine Vorauszahlung auf die Nebenkosten "
        "(Grundsteuer, Gebäudeversicherung, Winterdienst) von 290,00 Euro monatlich. Die Miete ist "
        f"wertgesichert nach dem Verbraucherpreisindex. Sie ist bis zum dritten Werktag eines Monats auf das "
        f"Konto des Vermieters bei der Sparkasse Traunstein-Trostberg zu zahlen, IBAN {IB(p.iban)}.",
        "§ 5 Kaution\nDie Mieterin stellt eine Bankbürgschaft über drei Monatsmieten.",
        "§ 6 Instandhaltung\nDach und Fach trägt der Vermieter. Die Wartung des Hallentors, Schönheitsreparaturen "
        "und Schäden durch Staplerverkehr trägt die Mieterin. Die Mieterin darf Schwerlastregale aufstellen "
        "und im Boden verankern. Bei Auszug sind die Bohrlöcher fachgerecht zu verschließen.",
        "§ 7 Versicherung und Haftung\nDie Mieterin versichert das eingelagerte Material gegen Feuer, "
        "Leitungswasser und Einbruchdiebstahl selbst und weist dem Vermieter eine Betriebshaftpflicht mit "
        "mindestens 5 Millionen Euro Deckung nach.",
        "§ 8 Sonstiges\nMündliche Nebenabreden bestehen nicht. Sollte eine Bestimmung unwirksam sein, bleibt der "
        "Vertrag im Übrigen wirksam. Gerichtsstand ist Traunstein.",
        f"Tacherting, den 12. Oktober 2026\n\n______________________          ______________________\n"
        f"{N(p)}                         {N(ACHLEITNER)}\n(Vermieter)                                  (Mieterin)",
    ]


@dok("Buchhaltung/Kalkulation_Projekt_Praxis_Stadtplatz.xlsx", "vertraulich",
     "Kalkulation ohne jede Personenangabe: vertraulich allein wegen Preisen, Stundensätzen, Zuschlägen")
def kalkulation():
    return {"Kalkulation": [
        ["Position", "Material €", "Stunden Werkstatt", "Stunden Montage", "Fremdleistung €", "Selbstkosten €", "Angebotspreis €"],
        ["Empfangstheke 4,2 m, Schichtstoff, Griffleiste Eiche", 3840.0, 62, 14, 620.0, 9020.0, 11275.0],
        ["Rückwand Empfang mit Schrankzeile", 2150.0, 38, 10, 0.0, 4930.0, 6160.0],
        ["Wartebereich Sitzbank mit Polster", 1280.0, 24, 6, 940.0, 3960.0, 4950.0],
        ["Behandlungsraum 1–6 Schrankzeilen je 3,0 m", 9960.0, 168, 42, 0.0, 22140.0, 27680.0],
        ["Sterilisation Arbeitszeile Mineralwerkstoff", 3420.0, 30, 8, 1850.0, 7474.0, 9340.0],
        ["Sozialraum Küchenzeile 2,4 m", 1690.0, 22, 6, 0.0, 3314.0, 4140.0],
        ["Türen 9 Stück, Schichtstoff, Stahlzarge bauseits", 4050.0, 18, 27, 0.0, 6660.0, 8325.0],
        ["Summe", 26390.0, 362, 113, 3410.0, 57498.0, 71870.0],
    ], "Sätze": [
        ["Kalkulationssätze 2026 (nur intern, nicht an Kunden)", "Wert"],
        ["Stundensatz Werkstatt (Selbstkosten)", 58.0],
        ["Stundensatz Montage (Selbstkosten)", 58.0],
        ["Stundensatz Planung (Selbstkosten)", 71.0],
        ["Materialgemeinkosten", "12 %"],
        ["Wagnis und Gewinn", "25 %"],
        ["Nachlass höchstens ohne Rücksprache", "3 %"],
        ["Mitbewerber laut Bauherr", "zwei Angebote, das günstigste bei rund 68.000 netto"],
        ["Untergrenze Geschäftsführung", 66500.0],
    ]}


@dok("Einkauf/Quotation_Q-88213_Nordic_Fittings.pdf", "vertraulich",
     "Englisches Lieferantenangebot: schwedische Firmenanschrift, Ansprechpartner mit Telefon und E-Mail")
def quotation():
    return [
        "Nordic Fittings AB\nVerkstadsgatan 14\n553 05 Jönköping\nSweden\nVAT no. SE556555012301",
        f"To:\n{FIRMA}\nPurchasing department\n{F_STR}\n{F_PLZ} {F_ORT}\nGermany",
        ("rechts", "Quotation no. Q-88213\nDate: 2 October 2026\nYour customer no.: DE-00918\nValid until: 30 November 2026"),
        ("h", "Quotation – annual volume agreement 2027"),
        "Dear Sir or Madam,",
        "Thank you for your enquiry of 24 September. Based on your forecast for 2027 we are pleased to offer "
        "the following net prices, ex works Jönköping (EXW, Incoterms 2020):",
        ("t", [
            ["Item no.", "Description", "Annual qty", "Unit", "Net price EUR", "Previous price EUR"],
            ["NF-4410", "Full extension runner 500 mm, 40 kg, soft close", "1,800", "pair", 11.85, 12.6],
            ["NF-4412", "Full extension runner 600 mm, 60 kg, soft close", "400", "pair", 16.4, 17.1],
            ["NF-2207", "Concealed hinge 110°, clip-on, integrated damping", "6,500", "pc", 1.92, 2.05],
            ["NF-2290", "Mounting plate, cruciform, 0 mm", "6,500", "pc", 0.41, 0.44],
            ["NF-7031", "Lift system for wall cabinets, 4.5–9 kg", "250", "set", 38.7, 39.9],
            ["NF-9105", "Handle profile aluminium, anodised, 2,500 mm", "320", "pc", 14.2, 14.2],
        ]),
        "Conditions\nPayment: 30 days net, 2 % discount within 10 days. Annual bonus of 1.5 % on net turnover "
        "above EUR 45,000. Minimum order value EUR 400, below that a handling fee of EUR 25 applies. "
        "Delivery time: 8 working days from order for stock items.",
        "These prices are confidential and intended for the addressee only. They must not be disclosed to "
        "third parties.",
        f"If you have any questions, please contact me directly: phone {T(LINDQVIST.tel)}, "
        f"e-mail {M(LINDQVIST.mail)}.",
        f"Kind regards\n{N(LINDQVIST)}\nKey Account Manager DACH",
    ]


@dok("Einkauf/Rahmenvereinbarung_Holz_Reiter_2027.docx", "vertraulich",
     "Firma mit Personennamen (Holz Reiter GmbH) und zugleich echter Personenname des Inhabers als Unterzeichner")
def rahmen():
    return [
        ("h", "Rahmenvereinbarung Schnittholz und Plattenwerkstoffe 2027"),
        f"zwischen der Holz Reiter GmbH, Industriestr. 9, 83301 Traunreut (Lieferant) und der {FIRMA}, "
        f"{F_STR}, {F_PLZ} {F_ORT} (Besteller)",
        "1. Laufzeit\nDie Vereinbarung gilt vom 1. Januar bis 31. Dezember 2027. Sie regelt Preise und "
        "Konditionen für alle Bestellungen des Bestellers, auch für die Zweigniederlassung in Kufstein.",
        "2. Preise\nFür die folgenden Artikel gelten Festpreise bis 30. Juni 2027. Danach wird einmalig "
        "anhand des Rundholzpreisindex angepasst, höchstens um 4 %.",
        ("t", [
            ["Artikel", "Qualität", "Einheit", "Preis netto €"],
            ["Eiche Schnittholz 52 mm, KD 8–10 %", "A/B, besäumt", "m³", 1890.0],
            ["Eiche Schnittholz 27 mm, KD 8–10 %", "A/B, besäumt", "m³", 1790.0],
            ["Esche Schnittholz 52 mm", "A", "m³", 1120.0],
            ["Fichte Dreischichtplatte 19 mm", "AB/B", "m²", 27.6],
            ["Zirbe Dreischichtplatte 20 mm", "A/B", "m²", 93.5],
            ["Spanplatte roh P2 19 mm", "E1", "m²", 6.6],
        ]),
        "3. Mengen\nDer Besteller stellt für 2027 einen Bedarf von etwa 85 m³ Schnittholz und 9.000 m² "
        "Plattenwerkstoffen in Aussicht. Eine Abnahmeverpflichtung besteht nicht. Ab einem Jahresumsatz von "
        "180.000 Euro netto erhält der Besteller eine Rückvergütung von 2 %.",
        "4. Lieferung\nFrei Haus Grassau ab 500 Euro Bestellwert, frei Haus Kufstein ab 1.200 Euro. "
        "Lieferung innerhalb von drei Werktagen für Lagerware.",
        "5. Zahlung\n14 Tage 3 % Skonto, 30 Tage netto.",
        "6. Qualität und Herkunft\nDas Holz stammt aus PEFC-zertifizierten Betrieben in Bayern, Tirol und "
        "Salzburg. Die Holzfeuchte wird bei Anlieferung stichprobenartig gemessen. Ware über 11 % Feuchte "
        "kann zurückgewiesen werden.",
        "7. Vertraulichkeit\nPreise und Konditionen sind vertraulich und dürfen Dritten nicht mitgeteilt werden.",
        f"Traunreut, 28. Oktober 2026\n\nFür den Lieferanten: {N(REITER)}, Geschäftsführer\n"
        f"Für den Besteller: {N(ACHLEITNER)}, Geschäftsführer; {N(HUBER)}, Einkauf Holz",
    ]


@dok("Kunden/Schriftverkehr_Reklamation_Brandl.txt", "vertraulich",
     "E-Mail-Verlauf mit Privatkunden: Anschrift in einer Zeile mit Kommas in der Signatur, mitten im Text")
def mail_brandl():
    p = BRANDL
    return [
        f"Von: {N(p)} <{M(p.mail)}>\nAn: {M(F_MAIL)}\nGesendet: Dienstag, 13. Oktober 2026 19:42\n"
        "Betreff: Esstisch - Riss in der Platte",
        "Sehr geehrte Damen und Herren,\n\nim März haben Sie uns einen Esstisch aus Eiche geliefert (Rechnung "
        "RE-2026-0311). Seit wir vor zwei Wochen die Heizung eingeschaltet haben, zeigt sich an einer "
        "Stirnseite ein Riss von etwa 12 cm Länge. Der Tisch steht nicht direkt am Heizkörper. Ich habe zwei "
        "Fotos angehängt.\n\nIch bitte Sie, sich das anzusehen. Am besten erreichen Sie mich abends.",
        f"Mit freundlichen Grüßen\n{N(p)}\n{A1(p)}, Tel. {T(p.tel)}",
        "-----------------------------------------------------------",
        f"Von: {N(MAIER)} <{M(MAIER.mail)}>\nAn: {N(p)}\nGesendet: Mittwoch, 14. Oktober 2026 08:15\n"
        "Betreff: AW: Esstisch - Riss in der Platte",
        f"{AN(p)}\n\nvielen Dank für Ihre Nachricht und die Fotos. Es tut uns leid, dass Sie Ärger mit dem "
        "Tisch haben. Ich habe die Bilder unserem Werkstattleiter gezeigt. Er vermutet einen Trockenriss, weil "
        "die Luftfeuchte im Raum stark gefallen ist. Das lässt sich in aller Regel mit einem Schwalbenschwanz "
        "aus Eiche dauerhaft und schön schließen.",
        f"{HF(HUBER)} würde gern bei Ihnen vorbeikommen und sich den Tisch ansehen. Passt Ihnen Donnerstag, "
        f"22. Oktober, gegen 17.30 Uhr? Er ruft Sie vorher unter der angegebenen Nummer an. Sollte eine "
        f"Reparatur in der Werkstatt nötig sein, holen wir den Tisch kostenlos ab und bringen Ihnen so lange "
        f"einen Leihtisch.",
        f"Freundliche Grüße aus Grassau\n{N(MAIER)}\n{FIRMA}\n{F_STR}, {F_PLZ} {F_ORT}\nTel. {T('08641 97532-13')}",
        "-----------------------------------------------------------",
        f"Von: {N(p)}\nGesendet: Mittwoch, 14. Oktober 2026 20:03\nBetreff: AW: AW: Esstisch - Riss in der Platte",
        f"Guten Abend {HF(MAIER)},\n\nDonnerstag passt. Bitte bei Brandl/Hofmann läuten, zweite Klingel von "
        "oben. Meine Frau ist ab 17 Uhr zu Hause. Der Leihtisch wäre gut, wir bekommen am Wochenende darauf "
        "Besuch.\n\nDanke und Gruß\nH. Brandl",
        "-----------------------------------------------------------",
        "Aktenvermerk 22.10.: Termin war. Trockenriss, Luftfeuchte im Raum 31 %. Reparatur auf Kulanz, "
        "Abholung KW 44, Leihtisch Nr. 2. Kunde bekommt Hygrometer und Pflegeanleitung. MH",
    ]


@dok("Buchhaltung/Offene_Posten_Oktober.xlsx", "vertraulich",
     "Offene-Posten-Liste: Firmen und Privatkunden gemischt in einer Spalte, Namen als 'Nachname, Vorname', keine Anschriften")
def offene_posten():
    k = ["Debitor", "Name", "Beleg", "Belegdatum", "Fällig", "Betrag €", "Offen €", "Mahnstufe", "Vermerk"]
    return {"OP 31.10.2026": [k,
        [10288, "Hotel Kaiserblick Betriebs GmbH", "RE-2026-1187", "30.09.2026", "14.10.2026", 91800.0, 91800.0, 0, "Zahlung für 03.11. zugesagt"],
        [20731, NK(AIGNER), "AR-2026-0412", "25.09.2026", "02.10.2026", 10553.87, 0.0, 0, "Anzahlung eingegangen 01.10."],
        [20745, NK(OBERHAUSER), "RE-T-2026-0203", "06.10.2026", "16.10.2026", 6573.6, 3973.6, 1, "Erinnerung 23.10."],
        [20764, NK(DAXENBERGER), "RE-2026-0988", "11.08.2026", "21.08.2026", 8742.5, 8742.5, 2, "2. Mahnung 15.10., rügt Fuge an der Treppe"],
        [10305, "Praxisgemeinschaft am Stadtplatz GbR", "RE-2026-1121", "18.09.2026", "02.10.2026", 28748.0, 28748.0, 1, ""],
        [10117, "Stadtwerke Achental KU", "RE-2026-1060", "01.09.2026", "01.10.2026", 14280.0, 2856.0, 0, "Einbehalt bis Nachbesserung Achse C"],
        [20722, NK(BRANDL), "RE-2026-0311", "20.03.2026", "30.03.2026", 2558.5, 0.0, 0, "bezahlt; Reklamation Riss läuft"],
        [20759, NK(HAAS), "GS-2026-031", "19.10.2026", "", -640.0, -640.0, 0, "Gutschrift, Auszahlung offen"],
        [10342, "Gemeinde Ebbs, Kindergarten St. Martin", "RE-T-2026-0188", "22.09.2026", "22.10.2026", 19460.0, 19460.0, 0, ""],
        [10290, "Gasthof Zum Alten Zoll, Inh. Familie Praschberger", "RE-T-2026-0195", "29.09.2026", "09.10.2026", 12300.0, 6300.0, 1, "Ratenzahlung vereinbart"],
        [20715, NK(FISCHBACHER), "WV-2026-0058", "01.10.2026", "15.10.2026", 189.0, 189.0, 0, "Lastschrift ab 2026"],
        [20771, NK(KREUZER), "RE-T-2026-0207", "12.10.2026", "22.10.2026", 3180.0, 3180.0, 0, ""],
    ], "Summe": [["Summe offen", 184609.1], ["davon überfällig", 162804.1], ["davon Mahnstufe 2", 8742.5]]}


@dok("Buchhaltung/Bankverbindungen_Lieferanten.xlsx", "vertraulich",
     "Nur Firmen (teils mit Personennamen) und IBANs (DE/AT), keine Person; IBAN teils ohne Leerzeichen")
def bankverb():
    k = ["Kreditor", "Lieferant", "IBAN", "BIC", "Bank", "Zahlungsziel", "geprüft am"]
    return {"Kreditoren": [k,
        [70012, "Holz Reiter GmbH", IB(iban_de("71052050")), "BYLADEM1TST", "Sparkasse Traunstein-Trostberg", "14 Tage 3 %", "12.01.2026"],
        [70018, "Beschläge Kaltenbrunner KG", IB(iban_de("71150000"), eng=True), "BYLADEM1ROS", "Sparkasse Rosenheim-Bad Aibling", "30 Tage netto", "12.01.2026"],
        [70023, "Lackfabrik Dr. Stöckl & Söhne GmbH", IB(iban_de("70020270")), "HYVEDEMMXXX", "UniCredit Bank", "10 Tage 2 %", "12.01.2026"],
        [70031, "Furnierwerk Inntal GmbH", IB(iban_at("36000")), "RZTIAT22", "Raiffeisen-Landesbank Tirol", "30 Tage netto", "15.01.2026"],
        [70034, "Glaserei Moosbrugger GmbH", IB(iban_at("57000"), eng=True), "HYPTAT22", "Hypo Tirol Bank", "14 Tage netto", "15.01.2026"],
        [70040, "Naturstein Wolfgang Hallweger e.K.", IB(iban_de("71090000")), "GENODEF1BGL", "VR-Bank Oberbayern Südost", "sofort", "03.03.2026"],
        [70044, "Schleifmittel Süd GmbH & Co. KG", IB(iban_de("71151020")), "BYLADEM1MDF", "Sparkasse Altötting-Mühldorf", "30 Tage netto", "12.01.2026"],
        [70051, "Tiroler Zirbenholz Sägewerk Franz Kogler", IB(iban_at("36358")), "RZTIAT22358", "Raiffeisen Bezirksbank Kufstein", "8 Tage 2 %", "20.05.2026"],
        [70058, "Maschinen Lorenz Stadlhuber GmbH", IB(iban_de("71150000")), "BYLADEM1ROS", "Sparkasse Rosenheim-Bad Aibling", "30 Tage netto", "12.01.2026"],
        [70063, "Elektrogroßhandel Chiemgau eG", IB(iban_de("71090000"), eng=True), "GENODEF1BGL", "VR-Bank Oberbayern Südost", "Bankeinzug", "12.01.2026"],
    ], "Hinweis": [
        ["Änderungen von Bankverbindungen nur nach telefonischem Rückruf beim Lieferanten unter der bekannten Nummer."],
        ["Nie auf Zuruf per E-Mail ändern (Betrugsversuche im Frühjahr)."],
        ["Vier-Augen-Prinzip: Änderung durch Buchhaltung, Freigabe durch Geschäftsführung."],
    ]}


@dok("Scans/Eingangsrechnung_scan.pdf", "vertraulich",
     "Gescannte Eingangsrechnung zwischen zwei Firmen: Firma mit Personennamen, Straße mit Personennamen, "
     "IBAN, Telefon, E-Mail; kein Personenname, keine Wohnanschrift", scan=True)
def eingangsrechnung():
    return [
        ("h", "Glaserei Moosbrugger GmbH"),
        f"Peter-Mayr-Straße 14 · 6020 Innsbruck\nTel. {T('+43 512 555 77-0')} · {M('office@moosbrugger-glas.at')}",
        f"Achental Holzwerkstätten GmbH\nZweigniederlassung Tirol\n{T_STR}\n{T_PLZ} {T_ORT}",
        ("rechts", "Rechnung Nr. 2026/3318\nInnsbruck, 08.10.2026\nKunden-Nr. 4471\nIhre Bestellung vom 22.09.2026"),
        "Wir lieferten Ihnen am 06.10.2026 frei Haus Kufstein:",
        ("t", [
            ["Pos", "Bezeichnung", "Menge", "Einzelpreis", "Betrag EUR"],
            ["1", "ESG 8 mm Float klar, Kanten poliert, 1180 x 620 mm", "4 Stk", "86,40", "345,60"],
            ["2", "Spiegel 5 mm, Kanten geschliffen, 900 x 1400 mm", "12 Stk", "71,50", "858,00"],
            ["3", "VSG 10 mm matt, Bohrungen laut Plan", "2 Stk", "214,00", "428,00"],
            ["4", "Transportgestell, Leihgebühr", "1", "25,00", "25,00"],
            ["", "Nettobetrag", "", "", "1.656,60"],
            ["", "20 % Umsatzsteuer", "", "", "331,32"],
            ["", "Rechnungsbetrag", "", "", "1.987,92"],
        ]),
        "Zahlbar innerhalb von 14 Tagen netto. Bei Zahlung innerhalb von 8 Tagen 2 % Skonto.",
        f"Bankverbindung: Hypo Tirol Bank, IBAN {IB(iban_at('57000'))}, BIC HYPTAT22",
        "UID-Nr. ATU 3955 5021 · Firmenbuch FN 155502 m · Landesgericht Innsbruck",
        "Das Transportgestell holen wir bei der nächsten Lieferung wieder ab.",
    ]


@dok("Tirol/Auftragsbestaetigung_AB-T-2026-077.pdf", "vertraulich",
     "Auftragsbestätigung an Privatkundin in Innsbruck: Anschrift mit 'Stiege 2/Tür 5', Anzahlung auf AT-IBAN")
def ab_tirol():
    p = PICHLER
    return [
        ABS_T,
        BLOCK(p),
        ("rechts", f"Auftragsbestätigung AB-T-2026-077\nKufstein, am 20. Oktober 2026\n"
                   f"Ihre Planerin: {N(THALER)}\nTel. {T('05372 61234-12')}"),
        ("h", "Auftragsbestätigung Wohnwand und Bibliothek"),
        AN(p),
        "herzlichen Dank für Ihren Auftrag vom 16. Oktober. Wir bestätigen die Ausführung laut Plan Nr. 077-03 "
        "wie folgt:",
        ("t", [
            ["Pos.", "Leistung", "Betrag €"],
            ["1", "Wohnwand 4,10 m, Nussbaum furniert, mit TV-Paneel und verdeckter Kabelführung", 7940.0],
            ["2", "Bibliothek raumhoch 2,85 m, Weißlack matt, 14 Fachböden verstellbar, Leiter Nussbaum", 6180.0],
            ["3", "Lieferung und Montage in Innsbruck, 3. Stock, Aufzug vorhanden", 780.0],
            ["", "Summe netto", 14900.0],
            ["", "20 % Umsatzsteuer", 2980.0],
            ["", "Auftragssumme", 17880.0],
        ]),
        f"Montagetermin: KW 3/2027, voraussichtlich 19. bis 21. Jänner. Unser Monteur {N(MAIR)} meldet sich "
        f"zwei Tage vorher telefonisch bei Ihnen ({T(p.tel)}), um die Uhrzeit abzustimmen. Für den Lieferwagen "
        "beantragen wir bei der Stadt eine Haltegenehmigung vor dem Haus.",
        f"Anzahlung: Bitte überweisen Sie 40 % der Auftragssumme, das sind 7.152,00 Euro, bis 30. Oktober 2026 "
        f"an Raiffeisen Bezirksbank Kufstein, IBAN {IB(T_IBAN)}, Verwendungszweck AB-T-2026-077. Nach Eingang "
        "bestellen wir das Furnier.",
        f"Die Werkzeichnung schicken wir Ihnen zur Freigabe an {M(p.mail)}.",
        f"Mit freundlichen Grüßen\n\n{N(THALER)}",
        fuss(tirol=True),
    ]


@dok("Kunden/Aufmass_Notiz_Schlafzimmer.png", "vertraulich",
     "Handschriftartige Notiz (Bild, OCR schwer): Name, Anschrift und Telefon einer Kundin in loser Form",
     scan=True, hand=True)
def notiz_hand():
    p = STADLER
    return [
        "Aufmaß 14.10. Schlafzimmer",
        f"{N(p)}",
        f"{STR(p)}, {PLZ(p)} {ORT(p)}",
        f"Tel {T(p.tel)} (nur vormittags)",
        "",
        "Nische links 2,43 breit, 2,51 hoch",
        "rechts Dachschräge ab 1,10 m, 42 Grad",
        "Sockelleiste 7 cm, bleibt",
        "Steckdose 30 cm vom Eck, muss frei bleiben",
        "",
        "Wunsch: Schrank Zirbe, 4 Türen, innen 2 Schubkästen",
        "und Kleiderstange. Bett 160 x 200 dazu anbieten.",
        "",
        "Angebot bis Ende Oktober, per Post!",
        "Kein Internet. Mann ist tagsüber nicht da.",
        "Parken im Hof hinter dem Haus.",
    ]


@dok("Sonstiges/Dokument1.docx", "vertraulich",
     "Falsch abgelegt, nichtssagender Name: Mahnung an Privatkunden mit Anschriftenfeld und IBAN")
def mahnung():
    p = DAXENBERGER
    return [
        ABS,
        BLOCK(p),
        ("rechts", "Grassau, 15. Oktober 2026"),
        ("h", "2. Mahnung – Rechnung RE-2026-0988 vom 11. August 2026"),
        AN(p),
        "auf unsere Zahlungserinnerung vom 10. September haben wir leider keine Zahlung und keine Antwort von "
        "Ihnen erhalten. Die Rechnung über die Treppe mit Stufen aus Esche ist seit dem 21. August fällig.",
        ("t", [
            ["", "Betrag €"],
            ["Rechnung RE-2026-0988", 8742.5],
            ["Mahngebühr", 5.0],
            ["Verzugszinsen bis 15.10.2026", 61.48],
            ["Offener Gesamtbetrag", 8808.98],
        ]),
        "Am Telefon haben Sie am 2. Oktober erwähnt, dass Ihnen die Fuge zwischen Wange und Wand zu breit "
        "erscheint. Unser Werkstattleiter hat sich das am 6. Oktober bei Ihnen angesehen und die Fuge mit "
        "einer Deckleiste geschlossen. Damit ist die Leistung aus unserer Sicht mangelfrei.",
        f"Wir bitten Sie, den offenen Betrag bis spätestens 29. Oktober 2026 zu überweisen: Kreissparkasse "
        f"Achental, IBAN {IB(F_IBAN)}. Sollte die Zahlung Schwierigkeiten bereiten, rufen Sie mich bitte an, "
        f"dann finden wir eine Lösung: {T('08641 97532-13')} oder {M('buchhaltung@achental-holzwerkstaetten.de')}.",
        "Geht bis zum genannten Termin kein Geld ein, müssen wir die Forderung an unser Inkassobüro abgeben. "
        "Das möchten wir Ihnen und uns gern ersparen.",
        f"Mit freundlichen Grüßen\n\n{N(MAIER)}\nBuchhaltung",
        fuss(),
    ]


@dok("Geschaeftsfuehrung/Landratsamt_Bauantrag_Halle3.pdf", "vertraulich",
     "Behördenbrief: Anschrift einer Behörde (Platz mit Papstnamen), Sachbearbeiterin mit Durchwahl; "
     "keine Wohnanschrift. Zweifelsfall vertraulich/intern", serif=True)
def behoerde():
    return [
        "Landratsamt Traunstein · Papst-Benedikt-XVI.-Platz · 83278 Traunstein",
        f"{FIRMA}\n{HF(ACHLEITNER, 'n').replace('Herrn', 'Herrn Geschäftsführer')}\n{F_STR}\n{F_PLZ} {F_ORT}",
        ("rechts", f"Sachgebiet 4.40 Bauamt\nAuskunft erteilt: {HF(ZEHENTNER)}\nZimmer B 2.14\n"
                   f"Telefon {T(ZEHENTNER.tel)}\n{M(ZEHENTNER.mail)}\nAktenzeichen 4.40-B-2026-1173\n"
                   "Traunstein, 09.10.2026"),
        ("h", "Vollzug der Bayerischen Bauordnung; Erweiterung der Fertigungshalle 3, Gewerbestraße 14, "
              "Fl.-Nr. 318/2, Gemarkung Grassau"),
        "Sehr geehrte Damen und Herren,",
        "Ihr Bauantrag vom 14.09.2026 ist am 17.09.2026 über die Gemeinde Grassau bei uns eingegangen. Die "
        "Gemeinde hat ihr Einvernehmen erteilt. Bei der Prüfung haben wir festgestellt, dass die Unterlagen "
        "noch nicht vollständig sind. Wir bitten Sie, bis zum 13.11.2026 nachzureichen:",
        "1. Brandschutznachweis für die Erweiterung einschließlich der Öffnung in der bestehenden Brandwand "
        "zwischen Halle 2 und Halle 3 (Art. 62 BayBO)\n2. Stellplatznachweis: Nach der Satzung der Gemeinde "
        "sind für 410 m² zusätzliche Nutzfläche fünf weitere Stellplätze nachzuweisen.\n3. Schalltechnische "
        "Untersuchung zum Betrieb der Absauganlage, weil das allgemeine Wohngebiet an der Mietenkamer Straße "
        "weniger als 120 m entfernt liegt\n4. Entwässerungsplan mit Angabe der Versickerung des Dachwassers",
        "Solange die Unterlagen fehlen, läuft die Bearbeitungsfrist nicht. Gehen sie nicht fristgerecht ein, "
        "gilt der Antrag nach Art. 65 Abs. 2 BayBO als zurückgenommen. Eine Verlängerung der Frist ist auf "
        "begründeten Antrag möglich.",
        "Für die Genehmigung werden voraussichtlich Gebühren von 2.150,00 Euro anfallen. Einen "
        "Gebührenbescheid erhalten Sie mit der Entscheidung.",
        f"Mit freundlichen Grüßen\n\n{N(ZEHENTNER)}\nVerwaltungsamtsrätin",
    ]


@dok("Werkstatt/Tourenplan_Auslieferung_KW43.xlsx", "vertraulich",
     "Sieht aus wie ein Plan, enthält aber Privatkunden mit Wohnanschrift in EINER Spalte und Telefon; "
     "dazwischen Firmen- und Baustellenadressen. Liegt im Werkstattordner")
def tourenplan():
    k = ["Tag", "Tour", "Kunde", "Anschrift", "Telefon", "Ware", "Zeitfenster", "Hinweis"]
    def z(tag, tour, p, ware, zeit, hinweis):
        return [tag, tour, N(p), A1(p), T(p.tel), ware, zeit, hinweis]
    ebner = P("Rosmarie", "Ebner", "Achenweg 15", "83224", "Grassau", frau=True, tel="08641 555730")
    holz = P("Korbinian", "Holzner", "Priener Str. 61", "83233", "Bernau a. Chiemsee", tel="0170 55508812")
    return {"KW 43": [k,
        z("Mo 19.10.", "1 Bus 2", BRANDL, "Leihtisch Nr. 2 bringen, Esstisch abholen", "17.00–18.00", "zweite Klingel von oben"),
        ["Mo 19.10.", "1 Bus 2", "Praxisgemeinschaft am Stadtplatz", "Stadtplatz 18, 83278 Traunstein", T("0861 555 4410"), "2 Türblätter Nachlieferung", "7.30–8.30", "Lieferung über Hof"],
        z("Di 20.10.", "2 Bus 1", ebner, "Küchenfronten Tausch 3 Stück", "8.00–10.00", "Hund im Garten"),
        z("Di 20.10.", "2 Bus 1", holz, "Garderobe, 4 Kolli", "10.30–12.00", "Schlüssel bei Nachbarin Nr. 63"),
        ["Mi 21.10.", "3 LKW", "Hotel Kaiserblick", "Kaiserbergstraße 1, 6352 Ellmau", T("+43 5358 555 20"), "Zirbe Wandpaneele Zi. 201–204", "bis 9.00", "Wirtschaftshof"],
        z("Mi 21.10.", "3 LKW", KREUZER, "Eckbank und Tisch", "10.00–12.00", "Hofzufahrt steil, rückwärts anfahren"),
        z("Do 22.10.", "3 Bus 2", NEUMAYR, "Schlafzimmer komplett, 14 Kolli", "8.00–11.00", "2. OG ohne Aufzug, vorher anrufen"),
        z("Do 22.10.", "3 Bus 2", STADLER, "Muster Zirbe vorbeibringen", "nach 11.00", "nur vormittags erreichbar"),
        z("Fr 23.10.", "4 Bus T", HAAS, "Zimmertüren 5 Stück mit Zargen", "7.30–12.00", "Montage gleich mit"),
        ["Fr 23.10.", "4 Bus T", "Kindergarten St. Martin", "Kirchplatz 4, 6341 Ebbs", "", "Restarbeiten Spielburg", "ab 13.00", "nach Betriebsschluss"],
    ], "Fahrzeuge": [
        ["Fahrzeug", "Kennzeichen", "Nutzlast kg", "Standort"],
        ["Bus 1", "TS-AH 114", 1050, "Grassau"], ["Bus 2", "TS-AH 215", 1180, "Grassau"],
        ["LKW", "TS-AH 750", 3200, "Grassau"], ["Bus T", "KU-552 AH", 1100, "Kufstein"],
    ]}


@dok("Buchhaltung/Gutschrift_GS-2026-031.pdf", "vertraulich",
     "Gutschrift an Privatkunden in Tirol; fragt nach dessen Bankverbindung, enthält aber keine IBAN")
def gutschrift():
    p = HAAS
    return [
        ABS_T,
        BLOCK(p),
        ("rechts", "Gutschrift Nr. GS-2026-031\nzu Rechnung RE-T-2026-0171\nKufstein, am 19. Oktober 2026"),
        ("h", "Gutschrift"),
        AN(p),
        "bei der Montage Ihrer Küche am 24. September hat sich gezeigt, dass die Abdeckblende über dem "
        "Kühlgerät farblich leicht von den übrigen Fronten abweicht. Sie haben sich entschieden, die Blende zu "
        "behalten. Wie telefonisch besprochen schreiben wir Ihnen dafür gut:",
        ("t", [
            ["Bezeichnung", "Betrag €"],
            ["Preisnachlass Abdeckblende Hochschrank, pauschal netto", -533.33],
            ["20 % Umsatzsteuer", -106.67],
            ["Gutschriftsbetrag", -640.0],
        ]),
        "Da Ihre Rechnung bereits vollständig bezahlt ist, überweisen wir Ihnen den Betrag zurück. Bitte teilen "
        f"Sie uns dafür Ihre Bankverbindung mit, am einfachsten telefonisch unter {T('05372 61234-10')} oder "
        f"per E-Mail an {M(T_MAIL)}. Die Kontonummer von der Anzahlung dürfen wir ohne Ihre Zustimmung nicht "
        "verwenden.",
        "Die fünf Zimmertüren, die Sie zusätzlich bestellt haben, liefern und montieren wir am Freitag, "
        "23. Oktober, ab 7.30 Uhr.",
        "Wir bedanken uns für Ihr Verständnis und wünschen Ihnen viel Freude mit der neuen Küche.",
        f"Mit freundlichen Grüßen\n\n{N(JOVANOVIC)}",
        fuss(tirol=True),
    ]
