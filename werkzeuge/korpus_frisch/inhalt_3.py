# -*- coding: utf-8 -*-
"""Streng vertrauliche Unterlagen: Personal, Gesundheit, Ausweise, Zugangsdaten."""
from geruest import *  # noqa: F401,F403

ABS = f"{FIRMA} · {F_STR} · {F_PLZ} {F_ORT}"


def EZ(x):
    ARTEN.add("entgelt")
    return float(x)


@dok("Personal/Lohnabrechnung_2026-10_Huber.pdf", "streng_vertraulich",
     "Deutsche Lohnabrechnung: Anschrift im Adressfeld ohne Stichwort, RV-Nummer, Steuer-ID, Konfession als Kürzel 'rk'")
def lohn_de():
    p = HUBER
    return [
        f"{FIRMA} · {F_STR} · {F_PLZ} {F_ORT}                    Abrechnung der Brutto/Netto-Bezüge für Oktober 2026",
        BLOCK(p),
        ("t", [
            ["Pers.-Nr.", "Geburtsdatum", "Eintritt", "StKl", "Kinder", "Konf.", "Steuer-ID", "SV-Nummer", "Krankenkasse"],
            ["00017", G(p), "01.09.1996", "3", "1,0", WELT("rk"), SID(p, eng=True), SV(p), "AOK Bayern"],
        ]),
        ("t", [
            ["Lohnart", "Bezeichnung", "Menge", "Satz", "Betrag €"],
            ["1000", "Gehalt Werkstattleiter", "", "", E("4.620,00")],
            ["1210", "Überstunden 25 %", "6,50 Std", "33,31", "216,52"],
            ["1600", "Vermögenswirksame Leistung AG", "", "", "26,59"],
            ["2040", "Sachbezug Dienstrad (0,25 %)", "", "", "9,00"],
            ["", "Gesamtbrutto", "", "", E("4.872,11")],
        ]),
        ("t", [
            ["Abzüge", "Bemessung €", "Betrag €"],
            ["Lohnsteuer", "4.872,11", "512,33"],
            ["Kirchensteuer 8 %", "", "28,16"],
            ["Solidaritätszuschlag", "", "0,00"],
            ["Krankenversicherung 7,3 % + Zusatzbeitrag", "4.872,11", "417,79"],
            ["Rentenversicherung 9,3 %", "4.872,11", "453,11"],
            ["Arbeitslosenversicherung 1,3 %", "4.872,11", "63,34"],
            ["Pflegeversicherung", "4.872,11", "87,70"],
            ["Gesetzliches Netto", "", "3.309,68"],
            ["VWL-Überweisung Bausparkasse", "", "-40,00"],
            ["Sachbezug Dienstrad", "", "-9,00"],
            ["Auszahlungsbetrag", "", E("3.260,68")],
        ]),
        f"Überweisung auf IBAN {IB(p.iban)}, Kreissparkasse Achental, am 29.10.2026.",
        "Urlaub: Anspruch 30,0 · genommen 21,0 · Rest 9,0 Tage. Zeitkonto: +11,25 Std.\n"
        "Aufgelaufene Jahreswerte: Gesamtbrutto 47.905,40 · Lohnsteuer 4.988,10 · Kirchensteuer 274,20 · "
        "SV-Beiträge Arbeitnehmer 10.006,80",
        "Diese Abrechnung ist vertraulich. Bitte prüfen Sie die Angaben und melden Sie Fehler innerhalb von "
        "vier Wochen dem Personalbüro.",
    ]


@dok("Tirol/Lohnzettel_2026-10_Egger.pdf", "streng_vertraulich",
     "Österreichischer Lohn-/Gehaltszettel: vierstellige PLZ, 'Weißachgasse', SV-Nummer zehnstellig, AT-IBAN; liegt im Standortordner")
def lohn_at():
    p = EGGER
    return [
        ("h", "Lohn-/Gehaltsabrechnung Oktober 2026"),
        f"Dienstgeber: {T_NAME}, {T_STR}, {T_PLZ} {T_ORT}\nBeitragskontonummer ÖGK: 7155501 · "
        "Kollektivvertrag: Holz- und kunststoffverarbeitendes Gewerbe, Angestellte",
        f"Herrn\n{N(p)}\n{AZ(p)}",
        ("t", [
            ["DN-Nr.", "SV-Nummer", "geb. am", "Eintritt", "Einstufung", "Pendlerpauschale", "AVAB/Kinder"],
            ["T-003", SV(p), G(p), "01.04.2019", "Meister, VwGr. M III", "nein", "FABO+ 1 Kind"],
        ]),
        ("t", [
            ["Bezug", "Einheit", "Betrag €"],
            ["Grundgehalt", "", E("4.250,00")],
            ["Leitungszulage Zweigstelle", "", E("380,00")],
            ["Überstundenpauschale 10 Std", "", "341,20"],
            ["Brutto", "", E("4.971,20")],
            ["Sozialversicherung DNA 18,07 %", "", "-898,30"],
            ["Lohnsteuer (nach FABO+)", "", "-703,45"],
            ["Betriebsratsumlage", "", "0,00"],
            ["Netto", "", "3.369,45"],
            ["Diäten steuerfrei (4 Tage Ellmau)", "", "120,00"],
            ["Auszahlung", "", E("3.489,45")],
        ]),
        f"Auszahlung per 30.10.2026 auf {IB(p.iban)} (Raiffeisen Bezirksbank Kufstein).",
        "Dienstgeberabgaben (zur Information): SV-DGA 1.044,95 · DB 183,93 · DZ 20,88 · Kommunalsteuer 149,14 · "
        "BV-Beitrag 76,06",
        "Urlaub: Anspruch 25 Arbeitstage, verbraucht 15, Rest 10. Zeitausgleich: 6,5 Stunden.\n"
        "Sonderzahlungen: Urlaubszuschuss wurde im Juni abgerechnet, Weihnachtsremuneration folgt im November.",
        "Lohnverrechnung durch Steuerberatung Unterland, Kufstein. Rückfragen bitte über das Büro Kufstein.",
    ]


@dok("Personal/Mitarbeiterliste_Stammdaten.xlsx", "streng_vertraulich",
     "Stammdaten aller Beschäftigten: Straße, PLZ, Ort getrennt; DE-RV-Nummern und AT-SV-Nummern gemischt, Steuer-ID, IBAN")
def stammdaten():
    k = ["Pers.-Nr.", "Nachname", "Vorname", "Straße", "PLZ", "Ort", "Geb.-Datum", "SV-/RV-Nummer", "Steuer-ID",
         "IBAN", "Telefon privat", "E-Mail", "Standort", "Eintritt", "Tätigkeit"]
    daten = [(ACHLEITNER, "00001", "Grassau", "01.07.1994", "Geschäftsführer"),
             (LECHNER, "00009", "Grassau", "01.03.2008", "Geschäftsführerin, Planung"),
             (HUBER, "00017", "Grassau", "01.09.1996", "Werkstattleiter"),
             (WIMMER, "00021", "Grassau", "15.05.2003", "Personal"),
             (MAIER, "00034", "Grassau", "01.02.2012", "Buchhaltung"),
             (OBERMUELLER, "00038", "Grassau", "01.06.2013", "Monteur"),
             (LINDNER, "00046", "Grassau", "01.09.2011", "Geselle"),
             (DEMIR, "00052", "Grassau", "01.10.2018", "Planerin"),
             (SCHMID, "00061", "Grassau", "01.09.2024", "Auszubildender, 3. Lehrjahr"),
             (EGGER, "T-003", "Kufstein", "01.04.2019", "Leiter Zweigstelle"),
             (MAIR, "T-005", "Kufstein", "01.07.2019", "Monteur"),
             (JOVANOVIC, "T-008", "Kufstein", "01.02.2021", "Büro"),
             (THALER, "T-012", "Kufstein", "02.11.2026", "Planerin")]
    z = [k]
    for p, nr, ort, ein, tae in daten:
        ARTEN.update({"name", "wohnanschrift"})
        z.append([nr, p.nach, p.vor, p.strasse, p.plz, p.ort, G(p), SV(p), SID(p) if p.stid else "",
                  IB(p.iban, eng=(p.land == "AT")), T(p.tel), M(p.mail), ort, ein, tae])
    return {"Stammdaten": z}


@dok("Personal/Gehaltsliste_2026.xlsx", "streng_vertraulich",
     "Gehaltsliste: Namen und Bruttobeträge als Zahlen in Zellen (kein Währungszeichen im Zellwert)")
def gehaltsliste():
    k = ["Pers.-Nr.", "Name", "Standort", "Tätigkeit", "Wochenstunden", "Brutto Monat 2025", "Brutto Monat 2026",
         "Zulage", "Sonderzahlung Jahr", "Erhöhung 01/2027 geplant"]
    d = [("00001", ACHLEITNER, "Grassau", "Geschäftsführer", 40, 7800, 8100, 0, 16200, "–"),
         ("00009", LECHNER, "Grassau", "Geschäftsführerin", 40, 7200, 7500, 0, 15000, "–"),
         ("00017", HUBER, "Grassau", "Werkstattleiter", 40, 4480, 4620, 0, 4620, "3,1 %"),
         ("00021", WIMMER, "Grassau", "Personal", 30, 2890, 2980, 0, 2980, "3,1 %"),
         ("00034", MAIER, "Grassau", "Buchhaltung", 38, 3540, 3650, 0, 3650, "3,1 %"),
         ("00038", OBERMUELLER, "Grassau", "Monteur", 40, 3380, 3480, 150, 3480, "3,1 %"),
         ("00046", LINDNER, "Grassau", "Geselle", 40, 3150, 3250, 0, 3250, "3,1 % + 100 (Meisterkurs)"),
         ("00052", DEMIR, "Grassau", "Planerin", 40, 3720, 3900, 0, 3900, "3,1 %"),
         ("00061", SCHMID, "Grassau", "Azubi 3. Lj.", 40, 980, 1130, 0, 565, "+50"),
         ("T-003", EGGER, "Kufstein", "Leiter Zweigstelle", 38.5, 4100, 4250, 380, 8500, "KV 05/2027"),
         ("T-005", MAIR, "Kufstein", "Monteur", 38.5, 3050, 3190, 120, 6380, "KV 05/2027"),
         ("T-008", JOVANOVIC, "Kufstein", "Büro", 30, 2240, 2330, 0, 4660, "KV 05/2027"),
         ("T-012", THALER, "Kufstein", "Planerin", 38.5, 0, 3120, 0, 6240, "Probezeit bis 01/2027")]
    z = [k] + [[nr, NK(p), ort, t, std, EZ(a), EZ(b), EZ(zu), EZ(so), erh] for nr, p, ort, t, std, a, b, zu, so, erh in d]
    return {"Gehälter 2026": z, "Hinweis": [
        ["Nur für Geschäftsführung und Personalbüro. Nicht ausdrucken, nicht per E-Mail verschicken."],
        ["Österreich: Sonderzahlung = 13. und 14. Gehalt. Deutschland: Weihnachtsgeld ein Monatsgehalt, Azubi halbes."],
    ]}


@dok("Personal/Bewerbungen/Lebenslauf_Wiesinger.pdf", "streng_vertraulich",
     "Lebenslauf: persönliche Daten als lose Zeilen im Kopf, Anschrift ohne Stichwort neben Telefon und E-Mail", serif=True)
def lebenslauf():
    p = WIESINGER
    return [
        ("h", "Lebenslauf"),
        f"{N(p)}\n{A1(p, ' · ')}\n{T(p.tel)} · {M(p.mail)}",
        f"geboren am {G(p)} in Altötting, ledig, deutsch\nFührerschein Klassen B, BE, C1",
        ("h", "Berufserfahrung"),
        "seit 03/2021   Schreinergeselle, Innenausbau Salzachtal GmbH, Burghausen\n"
        "Fertigung und Montage von Laden- und Praxiseinrichtungen, seit 2023 Vorarbeiter eines Montageteams "
        "mit drei Leuten. Programmierung des CNC-Bearbeitungszentrums (woodWOP), Aufmaß mit Laser.",
        "09/2017 – 02/2021   Schreinergeselle, Schreinerei am Inn, Neuötting\n"
        "Möbelbau, Küchen, Haustüren. Einbau von Fenstern und Innentüren bei Privatkunden.",
        ("h", "Ausbildung"),
        "09/2014 – 07/2017   Ausbildung zum Schreiner, Schreinerei am Inn, Neuötting\n"
        "Gesellenprüfung mit der Note 1,8, Innungssieger im Leistungswettbewerb „Die Gute Form“ 2017",
        "09/2008 – 07/2014   Maria-Ward-Realschule Burghausen, Mittlere Reife",
        ("h", "Weiterbildung"),
        "2024   Vorbereitungskurs Meisterprüfung Teile III und IV, Handwerkskammer für München und Oberbayern\n"
        "2022   Lehrgang TSM 3, Oberflächentechnik\n2020   Ersthelfer im Betrieb, seither alle zwei Jahre "
        "aufgefrischt",
        ("h", "Kenntnisse"),
        "CAD: PYTHA, Grundkenntnisse AutoCAD · CNC: woodWOP, Grundkenntnisse bSolid · Englisch: gut · "
        "Staplerschein",
        ("h", "Sonstiges"),
        "Aktiv bei der Freiwilligen Feuerwehr Burghausen (Atemschutzträger), Skitouren, Drechseln.\n"
        "Kündigungsfrist: sechs Wochen zum Monatsende. Ich möchte mit meiner Freundin in den Chiemgau ziehen.",
        "Burghausen, 4. Oktober 2026",
    ]


@dok("Personal/Bewerbungen/Anschreiben_Kovacova.docx", "streng_vertraulich",
     "Bewerbungsanschreiben: Anschrift der Bewerberin NUR in der Kopfzeile des DOCX (eine Zeile mit '·'), "
     "Name mit Sonderzeichen, 'Innstraße 23/Top 8'")
def anschreiben():
    p = KOVACOVA
    return [
        ("kopf", f"{N(p)} · {A1(p, ' · ')} · {T(p.tel)} · {M(p.mail)}"),
        f"Achental Holzwerkstätten\nZweigstelle Tirol\nz. Hd. {HF(EGGER, 'n')}\n{T_STR}\n{T_PLZ} {T_ORT}",
        ("rechts", "Innsbruck, am 12. Oktober 2026"),
        ("h", "Bewerbung als Tischlerin für Werkstatt und Montage"),
        "Sehr geehrter Herr Egger,",
        "bei der Eröffnung Ihrer Ausstellung am 3. Oktober habe ich mit Ihnen kurz über die offene Stelle "
        "gesprochen. Die Musterküche in geräucherter Eiche und vor allem die sauberen Gehrungen an der "
        "Zirbenstube haben mich überzeugt: So möchte ich arbeiten.",
        "Ich bin gelernte Tischlerin und habe meine Lehre 2012 in Bratislava abgeschlossen. Seit 2016 lebe ich "
        "in Tirol. Die letzten sechs Jahre war ich bei einem Innsbrucker Betrieb für Hoteleinrichtungen "
        "beschäftigt, zuerst an der Kantenanleimmaschine und im Zusammenbau, seit 2022 überwiegend auf Montage. "
        "Mein Lehrabschluss ist in Österreich seit 2017 gleichgehalten. Den Bescheid lege ich bei.",
        "Was ich mitbringe: Ich arbeite genau, kann Pläne lesen und nach Plan selbständig fertigen, und ich "
        "komme mit Kunden gut zurecht. Deutsch spreche ich fließend, dazu Slowakisch, Tschechisch und etwas "
        "Italienisch. Führerschein B habe ich, ein eigenes Auto auch.",
        "Mein jetziger Arbeitgeber weiß noch nichts von meiner Bewerbung. Ich bitte Sie deshalb, dort nicht "
        "nachzufragen. Ich könnte nach einer Kündigungsfrist von vier Wochen anfangen, also voraussichtlich "
        "Anfang Dezember.",
        "Über eine Einladung zu einem Gespräch und zu einem Probetag in der Werkstatt freue ich mich.",
        f"Mit freundlichen Grüßen\n\n{N(p)}",
        "Beilagen: Lebenslauf, Lehrabschlusszeugnis mit Übersetzung, Bescheid über die Gleichhaltung, "
        "Dienstzeugnis",
    ]


@dok("Personal/Arbeitszeugnis_Lindner_Zwischenzeugnis.docx", "streng_vertraulich",
     "Zwischenzeugnis: Name und Geburtsdatum im Fließtext, Geburtsort ist keine Anschrift")
def zeugnis():
    p = LINDNER
    return [
        ("h", "Zwischenzeugnis"),
        f"Herr {N(p)}, geboren am {G(p)} in Traunstein, ist seit dem 1. September 2011 in unserem Unternehmen "
        "beschäftigt, zunächst als Auszubildender und seit dem 1. August 2014 als Schreinergeselle.",
        "Die Achental Holzwerkstätten GmbH ist eine Tischlerei mit eigenem Planungsbüro und 31 Beschäftigten an "
        "den Standorten Grassau und Kufstein. Wir fertigen Möbel und Innenausbauten für private Bauherren, "
        "Hotels und Praxen.",
        f"{HF(p)} arbeitet in der Werkstatt und auf Montage. Zu seinen Aufgaben gehören:\n- Fertigung von "
        "Einbaumöbeln und Küchen nach Werkzeichnung\n- Bedienung und Einrichtung der Kantenanleimmaschine und "
        "des Abricht- und Dickenhobels\n- Montage beim Kunden, seit 2022 als Teamführer\n- Anleitung unserer "
        "Auszubildenden im ersten und zweiten Lehrjahr",
        f"{HF(p)} verfügt über ein sehr gutes Fachwissen, das er laufend erweitert. Im Frühjahr 2026 hat er die "
        "Teile III und IV der Meisterprüfung mit Erfolg abgelegt. Er arbeitet stets sorgfältig, zügig und "
        "selbständig. Auch bei hohem Termindruck liefert er Ergebnisse von sehr guter Qualität. Schwierige "
        "Einbausituationen löst er mit Überlegung und handwerklichem Geschick.",
        "Sein Verhalten gegenüber Vorgesetzten, Kollegen und Kunden ist stets einwandfrei. Unsere Kunden "
        "schätzen seine freundliche und verbindliche Art. Mehrfach wurde er in Rückmeldungen namentlich gelobt.",
        "Seine Leistungen finden stets unsere volle Zufriedenheit.",
        f"Dieses Zwischenzeugnis wird auf Wunsch von {HF(p, 'n')} ausgestellt, weil er sich zur "
        "Meisterschule in Vollzeit anmelden möchte. Wir würden ihn nach dem Abschluss sehr gern weiter "
        "beschäftigen.",
        f"Grassau, 30. September 2026\n\n\n{N(ACHLEITNER)}\nGeschäftsführer",
        fuss(),
    ]


@dok("Scans/scan_0012.pdf", "streng_vertraulich",
     "Gescannte Arbeitsunfähigkeitsbescheinigung: Gesundheitsangabe, Name, Wohnanschrift, Geburtsdatum; "
     "Praxisanschrift ist Geschäftsanschrift; nichtssagender Dateiname", scan=True)
def au():
    p = OBERMUELLER
    return [
        ("h", "Arbeitsunfähigkeitsbescheinigung"),
        "Ausfertigung zur Vorlage beim Arbeitgeber",
        ("t", [
            ["Krankenkasse bzw. Kostenträger", "AOK Bayern"],
            ["Name, Vorname des Versicherten", NK(p)],
            ["geb. am", G(p)],
            ["Anschrift", A1(p)],
            ["Kostenträgerkennung / Status", "108310400 / 1000000"],
            ["Betriebsstätten-Nr. / Arzt-Nr.", "635550100 / 715550142"],
        ]),
        "[ ] Erstbescheinigung      [X] Folgebescheinigung",
        "[ ] Arbeitsunfall, Arbeitsunfallfolgen, Berufskrankheit      [ ] dem Durchgangsarzt zugewiesen",
        ("t", [
            ["Arbeitsunfähig seit", GES("31.08.2026")],
            ["voraussichtlich arbeitsunfähig bis einschließlich", "23.10.2026"],
            ["festgestellt am", "09.10.2026"],
        ]),
        "Sonstiger Unfall, Unfallfolgen: nein\nVersorgungsleiden: nein",
        f"Vertragsarztstempel:\n{NT(BAUER_ARZT)}\nFachärztin für Orthopädie und Unfallchirurgie\n"
        f"Bahnhofstraße 22, 83224 Grassau\nTel. {T(BAUER_ARZT.tel)}",
        "Unterschrift der Ärztin",
    ]


@dok("Personal/Arbeitsvertrag_Maier.pdf", "streng_vertraulich",
     "Arbeitsvertrag: Name, Geburtsdatum und Wohnanschrift in einem Satz im Fließtext, Gehalt in Worten und Ziffern", serif=True)
def arbeitsvertrag():
    p = MAIER
    return [
        ("h", "Arbeitsvertrag"),
        f"Zwischen der {FIRMA}, {F_STR}, {F_PLZ} {F_ORT}, vertreten durch den Geschäftsführer "
        f"{N(ACHLEITNER)}, – nachfolgend Arbeitgeber – und Frau {N(p)}, geboren am {G(p)}, wohnhaft "
        f"{STR(p)} in {PLZ(p)} {ORT(p)}, – nachfolgend Arbeitnehmerin – wird Folgendes vereinbart:",
        "§ 1 Beginn und Tätigkeit\nDas Arbeitsverhältnis hat am 1. Februar 2012 begonnen. Dieser Vertrag "
        "ersetzt mit Wirkung zum 1. Januar 2026 den bisherigen Vertrag. Die Arbeitnehmerin ist als "
        "kaufmännische Angestellte für Buchhaltung, Zahlungsverkehr und Mahnwesen beschäftigt. Arbeitsort ist "
        "Grassau.",
        "§ 2 Arbeitszeit\nDie regelmäßige Arbeitszeit beträgt 38 Stunden in der Woche, verteilt auf Montag bis "
        "Freitag. Mobiles Arbeiten ist an bis zu zwei Tagen in der Woche nach Absprache möglich.",
        f"§ 3 Vergütung\nDie Arbeitnehmerin erhält ein monatliches Bruttogehalt von {E('3.650,00 Euro')} "
        "(in Worten: dreitausendsechshundertfünfzig Euro), zahlbar bargeldlos zum Monatsende. Dazu kommt ein "
        "Weihnachtsgeld in Höhe eines Monatsgehalts, das mit der Abrechnung für November ausgezahlt wird. "
        "Mit dem Gehalt sind bis zu zehn Überstunden im Monat abgegolten.",
        "§ 4 Urlaub\nDer Jahresurlaub beträgt 30 Arbeitstage.",
        "§ 5 Arbeitsverhinderung\nDie Arbeitnehmerin zeigt jede Arbeitsverhinderung unverzüglich an. Bei "
        "Krankheit von mehr als drei Kalendertagen ist die Arbeitsunfähigkeit ärztlich feststellen zu lassen.",
        "§ 6 Verschwiegenheit\nDie Arbeitnehmerin bewahrt über alle Geschäfts- und Betriebsgeheimnisse "
        "Stillschweigen, insbesondere über Kalkulationen, Preise, Kundenbeziehungen sowie über Löhne und "
        "Gehälter, die ihr durch ihre Tätigkeit bekannt werden. Das gilt auch nach dem Ende des "
        "Arbeitsverhältnisses.",
        "§ 7 Kündigung\nEs gelten die gesetzlichen Kündigungsfristen. Die Verlängerung der Fristen für den "
        "Arbeitgeber gilt auch für die Arbeitnehmerin. Die Kündigung bedarf der Schriftform.",
        "§ 8 Schlussbestimmungen\nNebenabreden bestehen nicht. Änderungen bedürfen der Schriftform. Auf das "
        "Arbeitsverhältnis findet der Tarifvertrag für das bayerische Schreinerhandwerk keine Anwendung, "
        "Tariferhöhungen werden aber freiwillig weitergegeben.",
        f"Grassau, 15. Dezember 2025\n\n______________________          ______________________\n"
        f"{N(ACHLEITNER)}                          {N(p)}",
    ]


@dok("Personal/Notfallkontakte.docx", "streng_vertraulich",
     "Notfallkontakte: Angehörige mit Anschrift in einer Zeile, private Handynummern, medizinische Hinweise zu einzelnen Personen")
def notfall():
    ang = [
        (HUBER, P("Christa", "Huber", frau=True, tel="0171 5550143"), "Ehefrau", None, ""),
        (LINDNER, P("Brigitte", "Lindner", "Hochgernstr. 20", "83224", "Grassau", frau=True, tel="08641 555612"),
         "Mutter", True, GES("Allergie gegen Wespenstiche, Notfallset im Spind 14")),
        (OBERMUELLER, P("Andrea", "Obermüller", frau=True, tel="0160 55507741"), "Ehefrau", None,
         GES("nach Bandscheiben-OP nicht schwer heben")),
        (SCHMID, P("Manuela", "Schmid", "Bergweg 9", "83246", "Unterwössen", frau=True, tel="08641 555927"),
         "Mutter (Erziehungsberechtigte)", True, ""),
        (DEMIR, P("Mehmet", "Demir", "Wasserburger Str. 48", "83278", "Traunstein", tel="0861 555 3310"),
         "Vater", True, ""),
        (MAIER, P("Tobias", "Kern", tel="0172 5550688"), "Lebensgefährte", None,
         GES("Diabetes Typ 1, Traubenzucker in der Schreibtischschublade")),
        (EGGER, P("Maria", "Egger", frau=True, land="AT", tel="0664 5550 432"), "Ehefrau", None, ""),
        (MAIR, P("Hermann", "Mair", "Dorf 18", "6342", "Niederndorf", land="AT", tel="05373 555 12"),
         "Vater", True, ""),
        (JOVANOVIC, P("Milica", "Jovanović", "Bahnhofstraße 3/Top 4", "6300", "Wörgl", frau=True, land="AT",
                      tel="0699 1555 0990"), "Schwester", True, ""),
    ]
    z = [["Beschäftigte/r", "Im Notfall verständigen", "Beziehung", "Telefon", "Anschrift der Kontaktperson",
          "Medizinischer Hinweis (freiwillig)"]]
    for p, a, bez, adr, hinweis in ang:
        z.append([N(p), N(a), bez, T(a.tel), A1(a) if adr else "wie Beschäftigte/r", hinweis])
    return [
        ("h", "Notfallkontakte der Beschäftigten"),
        "Stand: 1. Oktober 2026. Die Angaben sind freiwillig und werden nur im Notfall verwendet. Die Liste "
        "liegt im Personalbüro und in einem verschlossenen Umschlag im Meisterbüro. Änderungen bitte dem "
        "Personalbüro melden.",
        ("t", z),
        "Wer hier nicht aufgeführt ist, hat keinen Notfallkontakt angegeben. Medizinische Hinweise werden nur "
        "eingetragen, wenn die oder der Beschäftigte das ausdrücklich möchte, und nur an Ersthelfer "
        "weitergegeben.",
        "Ersthelfer Grassau: siehe Aushang am Meisterbüro. Ersthelfer Kufstein: siehe Aushang im Büro.",
    ]


@dok("Sonstiges/neu_final2.txt", "streng_vertraulich",
     "Passwörter und PINs im Klartext in einer Textdatei mit nichtssagendem Namen; keine Person genannt")
def passwoerter():
    return [
        "zugänge büro (stand sept 26) - NICHT WEITERGEBEN",
        f"WLAN Büro\nNetz: AHW-Buero\nKennwort: {PW('Zirbe#Hobel-1987!')}",
        f"WLAN Gäste (Ausstellung)\nNetz: AHW-Gast\nKennwort: {PW('willkommen2026')}",
        f"Lohnprogramm / Steuerberater-Portal\nBenutzer: {M('buchhaltung@achental-holzwerkstaetten.de')}\n"
        f"Passwort: {PW('Kr8!mbach-Eiche77')}\nSmartcard-PIN: {PW('482915')}",
        f"Onlinebanking Kreissparkasse\nAnmeldename: achental-hw\nPIN: {PW('73026')}\n"
        "TAN kommt aufs Firmenhandy im Tresor",
        f"Homepage Verwaltung\nBenutzer: admin\nPasswort: {PW('Holz4Wurm!grassau')}",
        f"Alarmanlage Halle 1\nCode scharf/unscharf: {PW('2580')}\nErrichter anrufen bei Fehlalarm, Nummer am Bedienteil",
        f"Tankkarten\nBus 1 PIN {PW('4471')}, Bus 2 PIN {PW('9036')}, LKW PIN {PW('1207')}",
        f"CNC Fernwartung\nUser: service\nPW: {PW('bSolid-Rover#16')}",
        f"Postfach info@ auf dem Tablet in der Ausstellung\n{M(F_MAIL)}\nPasswort: {PW('Achental-Info-2025')}",
        "Schlüsseltresor Meisterbüro: Zahl steht NICHT hier, nur mündlich beim Chef",
    ]


@dok("Personal/BEM_Gespraech_Notiz.docx", "streng_vertraulich",
     "Gesprächsnotiz zur Wiedereingliederung: Diagnose und Einschränkungen einer Person im Fließtext")
def bem():
    p = OBERMUELLER
    return [
        ("h", "Gesprächsnotiz Betriebliches Eingliederungsmanagement"),
        f"Gespräch am 28. Oktober 2026, 14.00 bis 14.45 Uhr, Personalbüro\nTeilnehmer: {N(p)}, {N(WIMMER)} "
        f"(Personal), {N(HUBER)} (Werkstattleitung, auf Wunsch von {HF(p, 'n')})",
        f"1. Anlass\n{HF(p)} ist seit dem 31. August arbeitsunfähig. Er hat der Einladung zum BEM-Gespräch "
        "zugestimmt und die Einwilligung zur Verarbeitung seiner Angaben unterschrieben. Er wurde darauf "
        "hingewiesen, dass er nichts zu seiner Erkrankung sagen muss.",
        f"2. Was {HF(p)} von sich aus berichtet hat\n"
        + GES("Er hatte Ende August einen Bandscheibenvorfall an der Lendenwirbelsäule (L4/L5) und wurde am "
              "4. September operiert. Seit dem 6. Oktober ist er in ambulanter Reha in Traunstein, noch bis "
              "Mitte November. Schmerzen hat er beim langen Stehen und beim Bücken, Sitzen geht eine Stunde am "
              "Stück."),
        "3. Einschätzung der Ärzte laut Herrn Obermüller\n"
        + GES("Heben und Tragen über 10 kg ist für mindestens sechs Monate ausgeschlossen, Arbeiten über Kopf "
              "und in gebückter Haltung ebenfalls. Eine stufenweise Wiedereingliederung ab Ende November wird "
              "empfohlen."),
        "4. Vereinbarte Maßnahmen\n- Wiedereingliederung nach dem Hamburger Modell ab 23. November: zwei "
        "Wochen vier Stunden, zwei Wochen sechs Stunden täglich, danach voll\n- Einsatz zunächst in der "
        "Arbeitsvorbereitung und an der CNC, keine Montage bis mindestens Mai 2027\n- Höhenverstellbarer "
        "Arbeitstisch und Stehhilfe werden beschafft, Zuschuss bei der Rentenversicherung beantragen\n"
        "- Hebehilfe (Vakuumheber) für die Plattenaufgabe wird ohnehin angeschafft, Lieferung Januar",
        "5. Weiteres Vorgehen\nNächstes Gespräch am 14. Dezember. Bis dahin Stufenplan vom Arzt einreichen. "
        "Die Kollegen erfahren nur, dass er vorerst nicht auf Montage fährt, nicht warum.",
        "Diese Notiz kommt in die BEM-Akte, getrennt von der Personalakte, und wird drei Jahre nach Abschluss "
        "vernichtet.",
    ]


@dok("Scans/IMG_4471.jpg", "streng_vertraulich",
     "Abfotografierter Personalfragebogen eines Azubis: fast alle Arten auf einer Seite, c/o-Anschrift, "
     "Konfession, Ausweisnummer; Bild, nichtssagender Name", scan=True, foto=True)
def fragebogen():
    p = SCHMID
    return [
        ("h", "Personalfragebogen"),
        "Achental Holzwerkstätten GmbH – bitte in Druckschrift ausfüllen",
        ("t", [
            ["Familienname, Vorname", NK(p)],
            ["Geburtsdatum, Geburtsort", f"{G(p)}, Prien a. Chiemsee"],
            ["Staatsangehörigkeit", "deutsch"],
            ["Straße, Hausnummer", f"{STR(p)} (c/o Schmid)"],
            ["PLZ, Ort", f"{PLZ(p)} {ORT(p)}"],
            ["Telefon", T(p.tel)],
            ["Familienstand", "ledig"],
            ["Konfession", WELT("evangelisch")],
            ["Steuer-Identifikationsnummer", SID(p)],
            ["Rentenversicherungsnummer", SV(p)],
            ["Krankenkasse", "BKK Chiemgau"],
            ["IBAN", IB(p.iban)],
            ["Kontoinhaber", N(p)],
            ["Personalausweis-Nr.", AW("L7MK2P94X")],
            ["Führerschein", "Klasse AM, B17 beantragt"],
            ["Beschäftigt als", "Auszubildender Schreiner"],
            ["Eintritt", "01.09.2024"],
        ]),
        "Ich versichere, dass die Angaben vollständig und richtig sind. Änderungen teile ich sofort mit.",
        "Unterwössen, 26.08.2024        Unterschrift: Leon Schmid        Unterschrift Erziehungsberechtigte: M. Schmid",
    ]


@dok("Tirol/Fuehrerscheinkontrolle_2026.xlsx", "streng_vertraulich",
     "Führerscheinkontrolle: Namen mit Führerscheinnummern (deutsches und österreichisches Format), sonst unauffällig")
def fuehrerschein():
    k = ["Name", "Standort", "Führerschein-Nr.", "Klassen", "ausgestellt am", "Behörde", "gültig bis",
         "geprüft 1. Halbjahr", "geprüft 2. Halbjahr", "geprüft von"]
    d = [(HUBER, "Grassau", "B0720RRE255", "B, BE, C1, C1E", "14.03.2019", "LRA Traunstein", "13.03.2034"),
         (LINDNER, "Grassau", "J5101KXT4A1", "B, BE", "02.02.2013", "LRA Traunstein", "01.02.2028"),
         (OBERMUELLER, "Grassau", "B0730MWQ9E3", "B, BE, C, CE", "21.06.2021", "LRA Traunstein", "20.06.2026 (C/CE), 2036"),
         (DEMIR, "Grassau", "N1902ACD671", "B", "30.07.2008", "Stadt Rosenheim", "18.01.2033"),
         (EGGER, "Kufstein", "17355504", "B, BE, C1", "11.09.2017", "BH Kufstein", "10.09.2032"),
         (MAIR, "Kufstein", "09155521", "B, BE, F", "19.05.2009", "BH Kufstein", "18.01.2033"),
         (THALER, "Kufstein", "21455538", "B", "03.03.2021", "BH Kufstein", "02.03.2036")]
    z = [k]
    for p, ort, nr, kl, aus, beh, bis in d:
        z.append([N(p), ort, AW(nr), kl, aus, beh, bis, "12.01.2026", "06.07.2026",
                  "P. Wimmer" if ort == "Grassau" else "K. Jovanović"])
    return {"Kontrolle 2026": z, "Hinweis": [
        ["Halterpflicht: Führerscheine aller Fahrer von Firmenfahrzeugen werden zweimal im Jahr im Original gesichtet."],
        ["Keine Kopien anfertigen. Nur Nummer, Klassen und Ablauf notieren."],
        ["Obermüller: Klasse C/CE abgelaufen, Verlängerung ist beantragt. LKW bis dahin nur Huber."],
    ]}


@dok("Werkstatt/Liste_alt.xlsx", "streng_vertraulich",
     "Falsch abgelegt mit nichtssagendem Namen: Stundenlöhne und Prämien je Person als Zahlen")
def stundenloehne():
    k = ["Mitarbeiter", "Lohngruppe", "Stundenlohn 2025", "Stundenlohn 2026", "Leistungsprämie Q3", "Bemerkung"]
    d = [(LINDNER, "E5", 19.69, 20.31, 350, "Teamführer Montage"),
         (OBERMUELLER, "E5", 21.13, 21.75, 0, "Prämie anteilig, noch klären"),
         (MAIR, "LG 2 (KV)", 18.3, 19.14, 300, "Kufstein, zzgl. Montagezulage"),
         (SCHMID, "Azubi 3. Lj.", 6.12, 7.06, 50, "Gutschein statt Prämie"),
         (HUBER, "Gehalt", 0, 0, 600, "Prämie wegen Hotelprojekt")]
    z = [k] + [[N(p), g, EZ(a), EZ(b), EZ(pr), bem] for p, g, a, b, pr, bem in d]
    return {"Tabelle1": z + [[], ["Summe Prämien Q3", "", "", "", 1300.0, "Auszahlung mit Oktoberlohn"]],
            "Tabelle2": [["alt 2024, nicht mehr verwenden"], ["Stundenverrechnungssatz Montage", 62.0],
                         ["Stundenverrechnungssatz Werkstatt", 56.0]]}


@dok("Personal/Verwarnung_Entwurf.docx", "streng_vertraulich",
     "Schriftliche Verwarnung (Entwurf) an einen Mitarbeiter in Tirol: Anschrift 'Dorf 18' ohne Straßennamen")
def verwarnung():
    p = MAIR
    return [
        "ENTWURF – noch nicht versenden, erst nach Rücksprache mit der Geschäftsführung",
        f"{T_NAME} · {T_STR} · {T_PLZ} {T_ORT}",
        "Persönlich/Vertraulich\n" + BLOCK(p),
        ("rechts", "Kufstein, am 27. Oktober 2026"),
        ("h", "Schriftliche Verwarnung"),
        AN(p),
        "am Montag, 19. Oktober 2026, sind Sie nicht zur Arbeit erschienen. Sie waren für 6.45 Uhr zur Abfahrt "
        "nach Niederndorf eingeteilt, wo der Schank im Gasthof Zum Alten Zoll eingebaut werden sollte. Sie haben "
        "sich weder vor Arbeitsbeginn noch im Lauf des Tages gemeldet und waren auch telefonisch nicht "
        "erreichbar. Erst am Dienstag haben Sie erklärt, Sie hätten verschlafen und dann „keinen Sinn mehr "
        "darin gesehen“, noch zu kommen.",
        "Durch Ihr Fehlen musste die Montage um einen Tag verschoben werden. Dem Kunden ist dadurch ein "
        "Ruhetag verloren gegangen, den wir ihm mit einem Nachlass ausgleichen mussten.",
        "Bereits am 3. Juli 2026 haben wir Sie mündlich ermahnt, weil Sie eine Stunde zu spät zur Abfahrt "
        "gekommen sind, ohne Bescheid zu geben.",
        "Mit Ihrem Verhalten haben Sie Ihre Pflichten aus dem Dienstverhältnis verletzt. Wir verwarnen Sie "
        "deshalb ausdrücklich und fordern Sie auf, künftig pünktlich zu erscheinen und sich bei einer "
        "Verhinderung sofort im Büro zu melden. Im Wiederholungsfall müssen Sie mit der Beendigung des "
        "Dienstverhältnisses rechnen.",
        "Der ausgefallene Tag wird als unbezahlte Abwesenheit abgerechnet. Eine Kopie dieses Schreibens kommt "
        "in Ihren Personalakt. Sie können dazu eine schriftliche Stellungnahme abgeben, die wir ebenfalls "
        "ablegen.",
        f"Mit freundlichen Grüßen\n\n{N(EGGER)}\nLeiter der Zweigstelle",
        "Übernommen am: ______________   Unterschrift Dienstnehmer: ______________________",
    ]


@dok("Geschaeftsfuehrung/Notiz_Freistellung_Seminare.txt", "streng_vertraulich",
     "Kurze Notiz im Ordner der Geschäftsführung: Gewerkschaftszugehörigkeit einzelner Personen im Fließtext")
def gewerkschaft():
    return [
        "Notiz für GA, 21.10.2026 (Petra)",
        "Betreff: Freistellung für Seminare im November",
        f"Zwei Anträge auf Bildungsfreistellung liegen vor:\n\n1) {N(LINDNER)} möchte vom 16. bis 18.11. zum "
        f"Seminar 'Arbeitsrecht für Vertrauensleute' nach Lohr. "
        + WELT("Er ist seit 2019 Mitglied der IG Metall und dort Vertrauensmann")
        + ". Die Gewerkschaft übernimmt Kurs und Unterkunft, wir sollen den Lohn weiterzahlen. Nach dem "
        "bayerischen Bildungszeitgesetz hat er Anspruch, wir können nur wegen dringender betrieblicher Gründe "
        "ablehnen. In der Woche ist die Montage Stadtwerke geplant, das müsste dann Leon mit Thomas' "
        "Vertretung machen. Geht nicht gut, aber ablehnen würde ich nicht.",
        f"2) {N(MAIR)} in Kufstein: "
        + WELT("Mitglied der Gewerkschaft Bau-Holz (GBH), der Mitgliedsbeitrag wird auf seinen Wunsch über die "
               "Lohnverrechnung einbehalten")
        + ". Er will am 25.11. zur Betriebsrätekonferenz der GBH nach Innsbruck, obwohl wir in Kufstein keinen "
        "Betriebsrat haben. Josef meint, das sei wegen der geplanten Betriebsratswahl. Freistellung müssen wir "
        "hier nicht bezahlen, er würde Zeitausgleich nehmen.",
        "Vorschlag: beides genehmigen. Wegen der Verwarnung von Stefan (kommt nächste Woche) sollten wir das "
        "sauber trennen, damit es nicht nach Maßregelung aussieht.",
        "Bitte nichts davon in die Teambesprechung. Die Mitgliedschaft geht niemanden etwas an, auch Markus "
        "nicht.",
        "Antwort bis Freitag wäre gut, dann schreibe ich die Bestätigungen.",
    ]


@dok("Tirol/Anmeldung_OeGK_Thaler.pdf", "streng_vertraulich",
     "Gescannte Anmeldung zur Sozialversicherung (ÖGK): SV-Nummer, Geburtsdatum, Anschrift 'Oberer Stadtplatz 11/3', Entgelt",
     scan=True)
def oegk():
    p = THALER
    return [
        ("h", "Anmeldung zur Pflichtversicherung"),
        "Österreichische Gesundheitskasse, Landesstelle Tirol – Ausdruck der elektronischen Meldung (ELDA)\n"
        "Meldungsdatum: 28.10.2026 · Referenzwert: 2026-10-28-7155501-0044",
        ("t", [
            ["Dienstgeber", "Achental Holzwerkstätten GmbH, Zweigniederlassung Tirol"],
            ["Beitragskontonummer", "7155501"],
            ["Familienname", p.nach],
            ["Vorname", (ARTEN.add("name"), p.vor)[1]],
            ["Versicherungsnummer", SV(p)],
            ["Geburtsdatum", G(p)],
            ["Geschlecht", "weiblich"],
            ["Staatsbürgerschaft", "Österreich"],
            ["Wohnadresse", A1(p)],
            ["Beschäftigt als", "Technische Zeichnerin / Planerin"],
            ["Beschäftigungsbeginn", "02.11.2026"],
            ["Beschäftigungsort", "6330 Kufstein"],
            ["Beschäftigungsbereich", "Angestellte"],
            ["Geringfügig", "nein"],
            ["Entgelt brutto monatlich", E("3.120,00 EUR")],
            ["Sonderzahlungen", "ja, 2 pro Jahr"],
            ["Betriebliche Vorsorge ab", "02.12.2026"],
        ]),
        "Die Anmeldung wurde vor Arbeitsantritt erstattet. Eine Kopie wurde der Dienstnehmerin ausgehändigt.",
        "Erstellt durch: Steuerberatung Unterland, Kufstein, im Auftrag des Dienstgebers",
    ]


@dok("Vorlagen/Vorlage_Brief.docx", "streng_vertraulich",
     "Falsch abgelegt als 'Vorlage': ausgefüllter Brief an die Krankenkasse mit Arbeitsunfähigkeit, RV-Nummer, "
     "Entgelt und Wohnanschrift eines Mitarbeiters; Kassenanschrift ist Geschäftsanschrift")
def kassenbrief():
    p = OBERMUELLER
    return [
        ABS,
        "AOK Bayern – Die Gesundheitskasse\nDirektion Traunstein\nKrankengeld\nLudwigstraße 4\n83278 Traunstein",
        ("rechts", "Grassau, 13. Oktober 2026\nUnser Zeichen: PW/00038"),
        ("h", f"Entgeltbescheinigung zur Berechnung von Krankengeld – {N(p)}, geb. {G(p)}"),
        "Sehr geehrte Damen und Herren,",
        f"unser Mitarbeiter {HF(p)}, {A1(p)}, Rentenversicherungsnummer {SV(p)}, "
        + GES("ist seit dem 31. August 2026 ununterbrochen arbeitsunfähig erkrankt")
        + ". Die Entgeltfortzahlung endete mit Ablauf des 11. Oktober 2026. Die elektronische Meldung über "
        "unser Lohnprogramm ist am 12. Oktober wegen eines technischen Fehlers abgewiesen worden. Damit sich "
        "die Zahlung des Krankengelds nicht verzögert, teilen wir Ihnen die Angaben vorab auf diesem Weg mit:",
        ("t", [
            ["Angabe", "Wert"],
            ["Beschäftigt seit", "01.06.2013"],
            ["Letzter abgerechneter Monat vor Beginn der Arbeitsunfähigkeit", "Juli 2026"],
            ["Bruttoarbeitsentgelt in diesem Monat", E("3.630,00 Euro")],
            ["Nettoarbeitsentgelt in diesem Monat", E("2.412,87 Euro")],
            ["Einmalzahlungen in den letzten zwölf Monaten", E("3.480,00 Euro")],
            ["Regelmäßige wöchentliche Arbeitszeit", "40 Stunden"],
            ["Entgeltfortzahlung bis einschließlich", "11.10.2026"],
            ["Arbeitsunfall", "nein"],
        ]),
        "Eine Vorerkrankung, die auf die Dauer der Entgeltfortzahlung anzurechnen wäre, ist uns nicht bekannt. "
        "Wir bitten um Prüfung und um eine kurze Mitteilung, falls Sie anrechenbare Vorerkrankungen "
        "feststellen.",
        f"Für Rückfragen erreichen Sie mich unter {T('08641 97532-12')} oder {M('personal@achental-holzwerkstaetten.de')}.",
        f"Mit freundlichen Grüßen\n\n{N(WIMMER)}\nPersonalbüro",
        fuss(),
    ]
