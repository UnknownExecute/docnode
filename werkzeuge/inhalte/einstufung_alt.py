"""Erwartete Einstufung der 94 Dokumente des ersten Bestands (``testdaten/korpus``).

Von Hand aus den Inhalten in diesem Paket abgelesen, einschließlich Briefkopf
und Fußzeile: Steht dort eine Telefonnummer, Mailadresse oder IBAN, zählt sie.
Nicht gezählt sind Notrufnummern (122, 144), Durchwahlen ohne Stammnummer und
Anschriften von Firmen, Ordinationen und Behörden.

Eintrag: Pfad -> (Stufe, Arten personenbezogener Daten mit ``;`` getrennt, Anmerkung).
"""

V = "vertraulich"
I = "intern"  # noqa: E741
S = "streng_vertraulich"
OE = "oeffentlich"

ETI = "email;telefon;iban"
ET = "email;telefon"
TI = "telefon;iban"

ER = "Buchhaltung/Eingangsrechnungen/2024/"
AR = "Buchhaltung/Ausgangsrechnungen/2024/"
POST = "Scans/Posteingang/"
HANDY = "Scans/Handy/"
PB = "Projekte/Wohnanlage_Birkenweg/"
PK = "Projekte/Kindergarten_Oberweidach/"

EINSTUFUNG_ALT: dict[str, tuple[str, str, str]] = {
    # --- Buchhaltung -----------------------------------------------------------
    ER + "RE-2024-03187_Elektro_Brandner.pdf": (V, ETI, ""),
    ER + "Rechnung_240611.pdf": (V, ETI, ""),
    ER + "Ortner_Pichl_2024-02.pdf": (V, ETI, ""),
    ER + "doc03394.pdf": (V, ETI, ""),
    ER + "doc03412.pdf": (V, ETI, ""),
    POST + "scan_20240312_0007.pdf": (V, ETI, ""),
    POST + "scan_20240419_0002.pdf": (V, TI, ""),
    POST + "scan_20240503_0011.pdf": (V, ETI, ""),
    POST + "scan_20240822_0004.pdf": (V, TI, ""),
    POST + "scan_20241004_0001.pdf": (V, ETI, ""),
    POST + "scan_20240115_0003.pdf": (V, TI, ""),
    POST + "scan_20240628_0005.pdf": (V, ETI, ""),
    POST + "scan_20240318_0002.pdf": (V, ET, ""),
    AR + "AR-2024-0112_Wiesinger.pdf": (V, ETI + ";wohnanschrift", "Privatkunden mit Wohnanschrift"),
    AR + "AR-2024-0147.pdf": (V, ETI, ""),
    "Buchhaltung/Mahnwesen/Mahnung2_Kreuzmayr.pdf": (V, ETI, ""),
    "Buchhaltung/Mahnwesen/Zahlungserinnerung.pdf": (V, ETI, ""),
    "Buchhaltung/OP-Liste_2024-10.xlsx": (V, "", ""),
    # --- Verträge --------------------------------------------------------------
    "Verträge/Mietvertrag_Lager_Halle3.pdf": (V, "", ""),
    "Verträge/Mietvertrag_Buero_Gewerbepark14.pdf": (V, "wohnanschrift", "Vermieterin ist eine Privatperson mit Wohnanschrift"),
    "Verträge/Leasingvertrag_Transporter.pdf": (V, "", ""),
    "Verträge/Leasing_2.pdf": (V, "", ""),
    "Verträge/Wartungsvertrag_Heimstatt_Traun.pdf": (V, "telefon", ""),
    "Verträge/Wartungsvertrag_IT.pdf": (V, "", ""),
    "Verträge/Wartungsvertrag_Gabelstapler_unterschrieben.pdf": (V, "", ""),
    "Verträge/Software_Licence_Agreement.pdf": (V, "", ""),
    # --- Personal --------------------------------------------------------------
    "Personal/Arbeitsvertrag_Reisinger_Lukas.pdf": (S, "geburtsdatum;wohnanschrift;entgelt", ""),
    "Personal/doc00655.pdf": (S, "geburtsdatum;wohnanschrift;entgelt", "nichtssagender Dateiname"),
    "Personal/doc00871.pdf": (S, "geburtsdatum;wohnanschrift;entgelt",
                              "Lehrvertrag; Lehrlingseinkommen laut Kollektivvertrag als Entgelt gezählt"),
    "Personal/doc00902.pdf": (S, "wohnanschrift", "Kündigungsschreiben eines Mitarbeiters"),
    "Personal/Verwarnung_Entwurf.docx": (S, ET, "Kopfzeile „Personalakt · vertraulich“; nach dem Inhalt streng vertraulich"),
    "Personal/Neu Microsoft Word-Dokument.docx": (OE, ET, "Stellenausschreibung, falsch abgelegt: Öffentliches im Ordner Personal"),
    "Personal/Stunden_KW22.xlsx": (S, "gesundheit",
                                   "Stundenaufstellung als Lohngrundlage; Eintrag „Krank“ für einen Mitarbeiter; unsicher zwischen intern und streng vertraulich"),
    "Personal/Urlaubsplan_2024.xlsx": (I, "", "Plan mit Namen, keine heiklen Personendaten"),
    # --- Versicherungen, Behörden ----------------------------------------------
    "Versicherungen/Polizze_Betriebshaftpflicht.pdf": (V, "telefon", ""),
    "Versicherungen/doc03401.pdf": (V, "telefon", ""),
    "Versicherungen/Polizze_Lager_Inhalt.pdf": (V, "telefon", ""),
    "Versicherungen/scan_0044.pdf": (V, "telefon", ""),
    POST + "scan_20240207_0009.pdf": (V, "telefon", ""),
    "Korrespondenz/Brief1.docx": (V, ETI, ""),
    "Behörden/Bescheid_Betriebsanlage.pdf": (V, "telefon", ""),
    "Behörden/Bescheid_Kanalanschluss.pdf": (V, ET, ""),
    HANDY + "IMG_4471.jpg": (V, "", "Anonymverfügung (Behördenpost)"),
    # --- Kunden und Projekte ---------------------------------------------------
    "Kunden/Wiesinger/Angebot_A-2024-031_Badsanierung.pdf": (V, ETI + ";wohnanschrift", "Privatkunden mit Wohnanschrift"),
    "Kunden/Gasthof_Kreuzmayr/A-2024-058.pdf": (V, ETI, ""),
    "Kunden/Gasthof_Kreuzmayr/Dokument1.docx": (V, "", "Aktennotiz über eine Ratenvereinbarung"),
    "Kunden/Heimstatt_Traun/Brief_Preisanpassung.pdf": (V, ETI, ""),
    "Kunden/Heimstatt_Traun/Wartungsbericht_Ahornstrasse_2024.docx": (V, "", "Bericht an die Kundin mit Richtpreis; unsicher zwischen intern und vertraulich"),
    "Kunden/Baeckerei_Holzinger/Dokument3.docx": (V, ET, ""),
    "Kunden/Baeckerei_Holzinger/scan_auftrag.pdf": (V, ETI, ""),
    "Kunden/Zahnarztpraxis_Aigner/Angebot_Klima.docx": (V, ET, ""),
    "Kunden/Zahnarztpraxis_Aigner/doc01127.pdf": (V, "", "Reklamation eines Kunden"),
    PB + "Baubesprechung_07_Protokoll.pdf": (V, "", "Protokoll des Generalunternehmers; unsicher zwischen intern und vertraulich"),
    PB + "Besprechungsprotokoll_2024-05-14.docx": (I, "", "Kopfzeile „intern“; nennt Nachtragssummen, bleibt aber eine interne Besprechung"),
    PB + "scan_20240716_0003.pdf": (I, "", "Regiebericht; unsicher zwischen intern und vertraulich"),
    PB + "Projektvorstellung.pptx": (I, "", "Vorstellung für das eigene Team, nennt die Auftragssumme; unsicher zwischen intern und vertraulich"),
    PK + "Abnahmeprotokoll.pdf": (V, ETI, ""),
    PK + "Auftragsschreiben_Gemeinde.pdf": (V, ET, ""),
    PK + "Kalkulation_2024-011.xlsx": (V, "", ""),
    HANDY + "IMG_4502.jpg": (I, "", "Lieferschein ohne Preise"),
    HANDY + "WhatsApp Image 2024-06-03.jpeg": (V, "wohnanschrift", "Aufmaß in der Wohnung einer Mieterin; unsicher zwischen intern und vertraulich"),
    # --- Organisation ----------------------------------------------------------
    "Organisation/Arbeitsanweisungen/Arbeitsanweisung_Heissarbeiten.docx": (I, "", ""),
    "Organisation/Arbeitsanweisungen/AA_07.docx": (I, "", ""),
    "Organisation/Teambesprechung_KW38.docx": (I, "gesundheit", "Kopfzeile „intern“; Randangabe, dass ein Mitarbeiter auf Kur ist"),
    "Organisation/Dokument2.docx": (I, "telefon", "Bereitschaftsregelung; Vergütung allgemein, nicht einer Person"),
    "Organisation/Fuhrpark/DWO_2024-03.docx": (I, "", "redet über Tankkarten-PIN, enthält keine"),
    "Organisation/Checkliste_neu.docx": (I, "", ""),
    "Korrespondenz/Brief_Hallenpark_Tor.docx": (V, ETI, ""),
    "Kalkulation/Preisliste_2024.xlsx": (I, "", "Regiesätze ohne Hinweis auf Veröffentlichung; unsicher zwischen intern und oeffentlich"),
    "Organisation/Inventar_Werkzeug.xlsx": (I, "", ""),
    "Organisation/Fuhrpark/Mappe1.xlsx": (I, "", "Tankkartennummern, aber keine PIN"),
    "Lager/Tabelle_neu.xlsx": (I, "", ""),
    "Marketing/Firmenpraesentation_2024.pptx": (OE, "telefon", ""),
    "Organisation/Schulung_Arbeitssicherheit.pptx": (I, "", ""),
    "Marketing/Präsentation1.pptx": (OE, "", "Vortrag für einen öffentlichen Informationsabend"),
    "Lieferanten/Thermovent/Commissioning_Training.pptx": (I, "", "Schulungsunterlage eines Lieferanten für Partnerbetriebe"),
    "Lieferanten/Thermovent/Warranty_Terms_AeroTherm.docx": (OE, "", "allgemeine Garantiebedingungen eines Herstellers; unsicher zwischen oeffentlich und intern"),
    "Organisation/notizen.txt": (I, "wohnanschrift", "Notizen mit Namen und Wohnung einer Mieterin; erwähnt einen Alarmcode, ohne ihn zu nennen"),
    "Lieferanten/Nordfjord/mail_export.txt": (V, "email", "Lieferantenkorrespondenz mit Nachlass"),
    "IT/LIESMICH_Datensicherung.txt": (I, "telefon", "beschreibt die Datensicherung, enthält keine Zugangsdaten"),
    # --- Posteingang und Handyfotos --------------------------------------------
    POST + "scan_20240911_0006.pdf": (V, ET, ""),
    POST + "scan_20241118_0008.pdf": (I, ET, "Rückrufschreiben eines Herstellers; unsicher zwischen intern und vertraulich"),
    POST + "scan_20240529_0010.pdf": (I, "", "Prüfbefund der eigenen Elektroanlage; unsicher zwischen intern und vertraulich"),
    POST + "fax_0001.pdf": (I, "", "Lieferschein ohne Preise"),
    POST + "scan_20230922_0001.pdf": (V, TI, "Kreditzusage der Bank"),
    "Scans/Alt/kopie_alt_17.pdf": (I, "", "Garantieurkunde"),
    POST + "scan_20241202_0003.pdf": (V, ET, ""),
    HANDY + "IMG_4688.jpg": (I, "telefon", "Terminankündigung"),
    HANDY + "IMG_5013.jpg": (I, "wohnanschrift", "Rundschreiben der Vermieterin, einer Privatperson"),
    HANDY + "IMG_5120.jpg": (S, "geburtsdatum", "Zertifikat eines Mitarbeiters (Personalakt); unsicher zwischen vertraulich und streng vertraulich"),
    HANDY + "IMG_5177.png": (I, "telefon", "Rundschreiben der Gemeinde an alle Betriebe"),
    HANDY + "IMG_5302.jpg": (V, "", "Preise und Kundennummer eines Lieferanten"),
    HANDY + "Foto 12.03.24, 08 14 22.jpg": (I, "", "interner Unfallbericht ohne Personenschaden"),
    HANDY + "IMG_5544.png": (V, "", ""),
}
