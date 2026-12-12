# Härterer Testbestand der Suche: Auftrag an die Autoren

Dieser Bestand prüft, ob die Trefferquote der Suche aus dem ersten Bestand (94 Dokumente) auch
bei einem größeren, schwierigeren Firmenlaufwerk hält. Er wurde von Autoren geschrieben, die den
Suchcode nicht kannten. Dieses Blatt war ihr Auftrag.

## Unabhängigkeit

Autoren lesen **nicht**: `src/`, `tests/`, `docs/`, `testdaten/fragen.csv`, `werkzeuge/inhalte/fragen.py`.
Erlaubt und nötig: `werkzeuge/korpus_erzeugen.py` (Format der Dokumente), `werkzeuge/inhalte/*.py`
außer `fragen.py` (Beispiele für die Schreibweise), `werkzeuge/inhalte_hart/basis.py`,
`werkzeuge/korpus_hart_erzeugen.py`. Die Fragen sollen so sein, wie Büroleute wirklich suchen,
nicht so, wie eine Suche sie gern hätte.

## Der Betrieb

Achleitner Metallbau GmbH, Industriestraße 8, 8472 Sankt Veit am Forst (erfunden), Bezirk Murfeld,
Steiermark. Gegründet 1987, rund 48 Mitarbeitende, Umsatz rund 7,4 Mio. EUR. Stahlbau, Schlosserei,
Geländer und Stiegen, Fassaden, Hallenbau, Montage. Zertifiziert nach EN 1090 (EXC2) und ISO 9001.
Zweiter Standort: Lager und Pulverbeschichtung in der Bahnhofstraße 31. Zeitraum der Dokumente:
2022 bis 2025, Schwerpunkt 2024.

Alles ist frei erfunden. Mailadressen enden auf `.example`, Telefonnummern enthalten `555`,
IBAN beginnen mit `AT.. 9999`. Keine echten Firmen, keine echten Personen, keine echten Orte
außer großen Städten (Graz, Wien, Linz, Leibnitz ist zu vermeiden, lieber erfundene Orte).

### Personen (für alle Bereiche gleich)

| Name | Rolle |
| --- | --- |
| Gerhard Achleitner | Geschäftsführer, Eigentümer |
| Mag. Sabine Achleitner-Roth | kaufmännische Leitung, Prokuristin |
| Ing. Thomas Wurzinger | technischer Leiter, Schweißaufsicht |
| Petra Kaltenegger | Buchhaltung |
| Monika Stradner | Lohnverrechnung und Personal |
| Jürgen Feldhofer | Einkauf |
| Dipl.-Ing. Katrin Lesjak | Projektleitung Stahlbau |
| Markus Prettenthaler | Projektleitung Geländer und Fassaden |
| Elvir Hodžić | Werkstattleiter |
| Roswitha Temmel | Sekretariat, Empfang |
| Dominik Pölzl | IT und Arbeitsvorbereitung |
| Anton Gschier | Obermonteur |
| Sandra Zmugg | Qualitätsmanagement, Sicherheitsvertrauensperson |
| Lukas Ferstl | Lehrling Metalltechnik (3. Lehrjahr) |

Weitere Mitarbeitende darf jeder Bereich frei erfinden.

### Kunden und Projekte

| Kürzel | Kunde, Projekt |
| --- | --- |
| P-2023-041 | Gemeinde Sankt Veit am Forst: Fußgängersteg über den Forstbach |
| P-2024-007 | Raiffbau Wohnen GmbH: Wohnanlage Sonnleiten, Balkone und Stiegengeländer (4 Häuser) |
| P-2024-015 | Kernstock Logistik GmbH: Lagerhalle Zubau, Stahltragwerk |
| P-2024-022 | Landesklinikum Murfeld: Fluchtstiege Trakt C |
| P-2024-033 | Weingut Tschermonegg: Verkostungspavillon, Stahl-Glas-Fassade |
| P-2025-004 | Autohaus Pichlmaier: Vordach und Werbepylon |

Weitere Kunden (kleine Aufträge, Privatkunden) darf jeder Bereich erfinden.

### Lieferanten

Stahlhandel Murtal GmbH (Träger, Bleche, Rohre), Verzinkerei Obersteier GmbH (Feuerverzinken),
Schweißtechnik Hirschmugl KG (Gase, Zusatzwerkstoffe), Befestigungsprofi Kainz e.U. (Schrauben, Dübel),
Glas Lackner GmbH (Verglasung), Lackwerk Südsteiermark GmbH (Pulver und Lacke),
Brightforge Tooling Ltd., Sheffield (Maschinen und Werkzeuge, schreibt englisch),
Kranverleih Hödl GmbH, Steuerberatung Mag. Url & Partner, Murfelder Versicherung AG,
Volksbank Murfeld, Energie Murfeld GmbH.

## Bereiche (je Autor ein Modul)

| Modul | Ordner im Korpus | Inhalt |
| --- | --- | --- |
| `buchhaltung.py` | `Buchhaltung/`, `Steuer/`, `Bank/` | Eingangs- und Ausgangsrechnungen in Serien, Mahnungen, Gutschriften, Kontoauszüge, OP-Listen, Kassabuch, UVA, Bilanzunterlagen, Schriftverkehr mit dem Steuerberater |
| `vertraege.py` | `Verträge/`, `Versicherungen/`, `Behörden/`, `Recht/` | Miet-, Leasing-, Wartungs-, Rahmen- und Werkverträge (auch Entwurf und Endfassung), AGB, Polizzen, Schadensmeldungen, Bescheide, Anwaltsschreiben |
| `personal.py` | `Personal/` | Dienstverträge, Zeugnisse, Schulungsnachweise, Urlaubs- und Stundenlisten, Lohnübersichten, Stellenanzeigen, Betriebsvereinbarungen, Mitarbeiterhandbuch, Lehrlingsunterlagen |
| `projekte.py` | `Projekte/` | Je Projekt aus der Tabelle oben: Angebot, Auftrag, nummerierte Baubesprechungsprotokolle, Aufmaß, Statik, Abnahme, Mängelliste, Nachträge, Bautagesberichte |
| `vertrieb_einkauf.py` | `Kunden/`, `Lieferanten/`, `Einkauf/`, `Marketing/` | Angebote an Klein- und Privatkunden, Reklamationen, Schriftverkehr, Preislisten, Lieferantenbewertung, Bestellungen, Datenblätter (auch englisch), Präsentationen |
| `betrieb.py` | `Organisation/`, `QM/`, `IT/`, `Fuhrpark/`, `Werkstatt/`, `Scans/` | QM-Handbuch, nummerierte Arbeitsanweisungen, Prüf- und Wartungsprotokolle, Schweißerprüfungen, Besprechungsprotokolle nach Kalenderwoche, IT-Doku, Fahrzeuge, unsortierter Posteingang und Handyfotos |

Jeder Autor bleibt in seinen Ordnern und schreibt nur sein eigenes Modul. Themen der anderen
Bereiche nur am Rand berühren, damit eine Frage nicht versehentlich von einem fremden Dokument
beantwortet wird.

## Was den Bestand schwierig macht (Pflicht je Modul)

1. **Umfang:** mindestens 60 Dokumente.
2. **Serien:** mindestens drei Serien aus je vier oder mehr fast gleichen Dokumenten (Monatsrechnungen
   desselben Lieferanten, Protokolle Nr. 1 bis 8, Fassungen desselben Vertrags, Stundenlisten je Woche).
   Die Dokumente einer Serie teilen Aufbau und Wortschatz und unterscheiden sich in Einzelheiten.
   Serien dürfen in einer Schleife entstehen, aber jedes Dokument braucht eigene, feste Inhalte
   (keine Zufallszahlen, keine Uhrzeit).
3. **Lange Dokumente:** mindestens vier Dokumente mit fünf oder mehr Seiten (Seitenumbruch `===`
   oder genug Text), in denen die gefragte Einzelheit weit hinten steht.
4. **Verwechselbares:** Dokumente, die dasselbe Thema aus verschiedener Sicht behandeln
   (Angebot, Auftragsbestätigung, Rechnung, Mahnung zum selben Vorgang).
5. **Dateitypen:** mindestens 12 `scan` oder `foto` (davon mindestens 3 mit `guete="schlecht"` oder
   `"fax"`), 8 `docx`, 6 `xlsx`, 2 `pptx`, 2 `txt`, der Rest `pdf`.
6. **Dateinamen:** mindestens ein Viertel nichtssagend (`scan_0031.pdf`, `Dokument4.docx`,
   `IMG_2291.jpg`, `Mappe2.xlsx`, `neu (2).docx`), mit `nn=True` markiert.
7. **Sprache:** mindestens drei englische Dokumente. Österreichisches Geschäftsdeutsch,
   echte Längen, echte Floskeln, auch Belangloses. Nicht jedes Dokument ist Ziel einer Frage.

## Fragen (40 je Modul, Liste `FRAGEN` im Modul)

Jede Frage hat **genau ein** richtiges Dokument im eigenen Bereich, und sie verrät den Dateinamen
nicht. Vor dem Abgeben jede Frage gegen die eigenen Dokumente prüfen: Gibt es ein zweites Dokument,
das sie ebenso gut beantwortet, dann die Frage schärfen oder ersetzen.

| Art | Anzahl | Bedeutung |
| --- | --- | --- |
| `wortgleich` | 6 | Stichwörter, die wörtlich im Zieldokument stehen |
| `umschrieben` | 10 | Ganzer Satz in Alltagssprache. Kein Inhaltswort der Frage (auch nicht dessen erste fünf Buchstaben) steht im Zieldokument |
| `nummer` | 4 | Nur eine Kennung, höchstens ein Wort dazu („Rechnung 240817“) |
| `tippfehler` | 4 | Kurz und schlampig: Tippfehler, keine Umlaute, Abkürzungen („rechnug stahlhandl juni trager“) |
| `serie` | 8 | Ziel ist ein Dokument einer Serie. Natürliche Frage, die nur über ein Detail entscheidbar ist (Monat, Nummer, Betrag, Name, ein Beschluss) |
| `lang` | 5 | Einzelheit ab Seite 3 eines Dokuments mit mindestens fünf Seiten, umschrieben gefragt |
| `fremdsprache` | 3 | Frage deutsch und Dokument englisch, oder umgekehrt |

Mindestens 12 der 40 Fragen zielen auf `scan` oder `foto`, mindestens 10 auf Dateien mit
nichtssagendem Namen, mindestens 6 auf `xlsx` oder `pptx`.

## Ausprobieren

```bash
python werkzeuge/korpus_hart_erzeugen.py --nur MODUL --nur-pruefen
python werkzeuge/korpus_hart_erzeugen.py --nur MODUL --ziel /tmp/hart_MODUL/korpus --fragen /tmp/hart_MODUL/fragen.csv
```
