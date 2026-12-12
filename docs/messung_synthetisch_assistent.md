# Messung des Assistenten (synthetischer Korpus)

**Datengrundlage: synthetischer Korpus** (`testdaten/korpus`, 94 Dateien, Index mit BGE-M3). Alle Zahlen
gelten nur für diesen Bestand und für ein einziges kleines Modell. Am echten Bestand neu messen.

- Sprachmodell: Qwen3-4B-Instruct, Quantisierung Q4_K_M (2,5 GB), über llama.cpp auf 127.0.0.1.
- Rechner: 4 Kerne, 15 GB, keine Grafikkarte.
- Fragen: die 40 umschriebenen Fragen aus `testdaten/fragen.csv`, in zwei Hälften
  (`--art umschrieben --jede 2 --versatz 0` und `--versatz 1`).
- Mit Claude ist nichts gemessen. Der Weg über Claude ist nur gegen einen Ersatzserver getestet.

## Ergebnis

| Messgröße | Erster Lauf, Hälfte A | Jetzt, Hälfte A | Jetzt, Hälfte B | Jetzt, alle 40 |
| --- | --- | --- | --- | --- |
| Erwartetes Dokument unter den vorgelegten Fundstellen | 70 % | 70 % | 85 % | 78 % (31) |
| Frage beantwortet | 45 % | 55 % | 60 % | 58 % (23) |
| Antwort mit gültiger Quelle | 45 % | 55 % | 60 % | 58 % (23) |
| Antwort mit dem erwarteten Dokument als Quelle | 40 % | 55 % | 50 % | 53 % (21) |
| Zeit je Antwort, Median | 49 s | 48 s | 48 s | 48 s |

Zwischen dem ersten Lauf und jetzt wurde die Anweisung überarbeitet, und die Frage steht vor und
nach den Fundstellen. Das wurde an Fragen aus Hälfte A ausprobiert. **Hälfte A ist deshalb geschönt,
Hälfte B hat das Modell vorher nie gesehen und ist die ehrlichere Zahl.**

## Was die Zahlen nicht zeigen

Die Messung prüft nur, ob die Antwort eine echte Quelle aus dem Index nennt und ob es das erwartete
Dokument ist. Ob der Inhalt stimmt, prüft sie nicht. Beim Nachlesen der 23 Antworten:

- Zwei sind inhaltlich falsch, obwohl sie eine echte Quelle nennen (Hälfte B, Frage 8: Termin des
  Rauchfangkehrers als Termin der Elektroprüfung ausgegeben; Frage 18: Voraussetzungen statt Preis).
  Beide nennen nicht das erwartete Dokument.
- Drei treffen das richtige Dokument, beantworten die Frage aber nur halb (Hälfte B, Fragen 1, 6 und 17:
  Betrag fehlt oder die Antwort widerspricht sich).
- Die übrigen 18 lesen sich stimmig zur Fundstelle (von Hand gelesen, nicht automatisch geprüft).
- In 9 Fällen lag das richtige Dokument vor, und das Modell hat trotzdem „nichts Passendes“
  gemeldet. Das ist die sichere Richtung, kostet aber Antworten. In 9 Fällen hat schon die Suche das
  Dokument nicht unter die fünf Fundstellen gebracht.

Folgerung: Mit einem 4B-Modell ohne Grafikkarte ist der Assistent eine Hilfe zum Finden, keine
verlässliche Auskunft. Der Hinweis „Bitte an der Quelle prüfen“ in der Oberfläche ist nötig.
Ein größeres Modell und eine bessere Auswahl der Fundstellen sind die naheliegenden Hebel, beides ist
nicht gemessen.

## Wiederholen

```bash
docnode indexieren testdaten/korpus --db index/synth.db
docnode assistent-auswerten --fragen testdaten/fragen.csv --db index/synth.db --art umschrieben \
    --jede 2 --versatz 1 --sprachmodell-adresse http://127.0.0.1:8090/v1 \
    --kennzeichnung "synthetischer Korpus"
```

## Antworten Hälfte A


**1. Was haben die zwei Ladestationen für E-Autos im Einkauf gekostet?** (umschrieben)

Die zwei Ladestationen für E-Autos (Wallbox 11 kW und Ladekabel Typ 2) haben im Einkauf einen Gesamtpreis von 1.378,00 EUR für die Wallbox und 278,00 EUR für die beiden Ladekabel, insgesamt also 1.656,00 EUR netto [1].

Quellen: Buchhaltung/Eingangsrechnungen/2024/Rechnung_240611.pdf, Seite 1. Erwartet: Buchhaltung/Eingangsrechnungen/2024/Rechnung_240611.pdf (erwartetes Dokument als Quelle). 82 s.

**2. Wie viel haben die Leute mit dem renovierten Badezimmer am Ende noch zu zahlen?** (umschrieben)

Die Leute haben nach dem renovierten Badezimmer noch 9.661,20 EUR zu zahlen [1]. Dieser Betrag ergibt sich aus dem offenen Restbetrag in der Ausgangsrechnung für das Badezimmerrenovierung von Wiesinger [1].

Quellen: Buchhaltung/Ausgangsrechnungen/2024/AR-2024-0112_Wiesinger.pdf, Seite 1. Erwartet: Buchhaltung/Ausgangsrechnungen/2024/AR-2024-0112_Wiesinger.pdf (erwartetes Dokument als Quelle). 57 s.

**3. Wie viele Kilometer darf der Chef mit seinem Stromer jährlich abspulen?** (umschrieben)

Dazu steht in den Dokumenten, die Sie lesen dürfen, nichts Passendes.

Quellen: keine. Erwartet: Verträge/Leasing_2.pdf (keine Antwort, Dokument war nicht unter den Fundstellen). 41 s.

**4. Wie oft darf die Halbtagskraft vom Sekretariat ihren Job von daheim erledigen?** (umschrieben)

Die Halbtagskraft vom Sekretariat darf ihre Dienstleistung an einem Tag pro Kalenderwoche im Homeoffice erbringen, in der Regel mittwochs [3].

Quellen: Personal/doc00655.pdf, Seite 1. Erwartet: Personal/doc00655.pdf (erwartetes Dokument als Quelle). 44 s.

**5. Wie viele Gasbehälter dürfen wir laut Amt höchstens aufbewahren?** (umschrieben)

Laut Amt dürfen maximal sechs Flaschen Flüssiggas aufbewahrt werden [3]. Diese Flaschen müssen im Freien, in einem versperrbaren und durchlüfteten Gitterschrank an der Nordseite der Halle gelagert werden.

Quellen: Behörden/Bescheid_Betriebsanlage.pdf, Seite 1. Erwartet: Behörden/Bescheid_Betriebsanlage.pdf (erwartetes Dokument als Quelle). 49 s.

**6. Bis wann müssen wir in der Kita für Fehler geradestehen?** (umschrieben)

Dazu steht in den Dokumenten, die Sie lesen dürfen, nichts Passendes.

Quellen: keine. Erwartet: Projekte/Kindergarten_Oberweidach/Abnahmeprotokoll.pdf (keine Antwort, Dokument war nicht unter den Fundstellen). 40 s.

**7. Was hat die Reparatur am Lieferwagen im Sommer gekostet?** (umschrieben)

Dazu steht in den Dokumenten, die Sie lesen dürfen, nichts Passendes.

Quellen: keine. Erwartet: Scans/Posteingang/scan_20240822_0004.pdf (keine Antwort). 54 s.

**8. Welcher Händler will uns nichts mehr schicken, solange wir säumig sind?** (umschrieben)

Dazu steht in den Dokumenten, die Sie lesen dürfen, nichts Passendes.

Quellen: keine. Erwartet: Scans/Posteingang/scan_20240628_0005.pdf (keine Antwort, Dokument war nicht unter den Fundstellen). 30 s.

**9. Kriegen wir was geliehen, wenn der Hubwagen tagelang kaputt ist?** (umschrieben)

Ja, wenn der Hubwagen tagelang kaputt ist, wird ein gleichwertiges Leihgerät kostenlos zur Verfügung gestellt. Die Zustellung und Abholung des Leihgeräts wird mit pauschal 90,00 EUR netto verrechnet [1].

Quellen: Verträge/Wartungsvertrag_Gabelstapler_unterschrieben.pdf, Seite 1. Erwartet: Verträge/Wartungsvertrag_Gabelstapler_unterschrieben.pdf (erwartetes Dokument als Quelle). 54 s.

**10. Wohin wechselt der Kollege, der bei uns aufhört?** (umschrieben)

Der Kollege, der bei uns aufhört, ist Stefan Wimmer. Er wechselt in den Industriebetrieb in Wels im Schichtdienst [4]. (Dokument: Personal/doc00902.pdf, Datum: 12.08.2024)

Quellen: Personal/doc00902.pdf, Seite 1. Erwartet: Personal/doc00902.pdf (erwartetes Dokument als Quelle). 59 s.

**11. Wer hat sich beklagt, dass die Kühlung nass macht und Krach verursacht?** (umschrieben)

Dr. med. dent. Bernhard Aigner hat sich beklagt, dass die Kühlung nass macht und Krach verursacht [2]. Die Nachbarin hat sich ebenfalls gemeldet, da das Gerät im Wartebereich ein lautes Brummen erzeugt [2].

Quellen: Kunden/Zahnarztpraxis_Aigner/doc01127.pdf, Seite 1. Erwartet: Kunden/Zahnarztpraxis_Aigner/doc01127.pdf (erwartetes Dokument als Quelle). 51 s.

**12. Wie tief dürfen wir bei der Hausbank ins Minus gehen?** (umschrieben)

Dazu steht in den Dokumenten, die Sie lesen dürfen, nichts Passendes.

Quellen: keine. Erwartet: Scans/Posteingang/scan_20230922_0001.pdf (keine Antwort). 46 s.

**13. Welcher unserer Wagen wurde beim Rasen geblitzt und was kostet das?** (umschrieben)

Dazu steht in den Dokumenten, die Sie lesen dürfen, nichts Passendes.

Quellen: keine. Erwartet: Scans/Handy/IMG_4471.jpg (keine Antwort). 54 s.

**14. Welcher Monteur hat heuer den Schein für den Umgang mit Kühlgasen gemacht?** (umschrieben)

Dazu steht in den Dokumenten, die Sie lesen dürfen, nichts Passendes.

Quellen: keine. Erwartet: Scans/Handy/IMG_5120.jpg (keine Antwort, Dokument war nicht unter den Fundstellen). 48 s.

**15. An welchem Wochentag kommt künftig die Müllabfuhr?** (umschrieben)

Künftig kommt die Müllabfuhr am Dienstag. [3]

Quellen: Scans/Handy/IMG_5302.jpg, Seite 1. Erwartet: Scans/Handy/IMG_5302.jpg (erwartetes Dokument als Quelle). 44 s.

**16. Wie lange muss nach dem Hantieren mit der Flamme noch jemand dableiben und aufpassen?** (umschrieben)

Mindestens 60 Minuten nach Ende der Heißarbeiten muss die Brandwache am Arbeitsplatz bleiben und aufpassen [1]. Eine weitere Kontrolle erfolgt nach zwei Stunden.

Quellen: Organisation/Arbeitsanweisungen/Arbeitsanweisung_Heissarbeiten.docx. Erwartet: Organisation/Arbeitsanweisungen/Arbeitsanweisung_Heissarbeiten.docx (erwartetes Dokument als Quelle). 48 s.

**17. Was verdient man laut unserer Jobanzeige mindestens?** (umschrieben)

Dazu steht in den Dokumenten, die Sie lesen dürfen, nichts Passendes.

Quellen: keine. Erwartet: Personal/Neu Microsoft Word-Dokument.docx (keine Antwort, Dokument war nicht unter den Fundstellen). 48 s.

**18. What hourly amount does the factory refund us for fixing a faulty machine under guarantee?** (umschrieben)

The hourly refund for fixing a faulty machine under guarantee is EUR 65.00 per hour, as stated in the warranty terms of Thermovent Heiztechnik GmbH [1]. This applies to labour reimbursement up to the standard repair time listed in the service manual.

Quellen: Lieferanten/Thermovent/Warranty_Terms_AeroTherm.docx. Erwartet: Lieferanten/Thermovent/Warranty_Terms_AeroTherm.docx (erwartetes Dokument als Quelle). 57 s.

**19. Wann ist die Firma über Weihnachten geschlossen?** (umschrieben)

Dazu steht in den Dokumenten, die Sie lesen dürfen, nichts Passendes.

Quellen: keine. Erwartet: Personal/Urlaubsplan_2024.xlsx (keine Antwort, Dokument war nicht unter den Fundstellen). 47 s.

**20. Why are the Norwegian goods overdue?** (umschrieben)

The Norwegian goods are overdue because the dock workers at the container terminal in Bergen have been on strike since 9 September, causing export containers to be stuck on the quay. The dispute was settled last night, but it is expected to take about two weeks to clear the backlog [1].

Quellen: Lieferanten/Nordfjord/mail_export.txt. Erwartet: Lieferanten/Nordfjord/mail_export.txt (erwartetes Dokument als Quelle). 45 s.

## Antworten Hälfte B


**1. Was hat der Produzent für den Transport der Heizmaschine zur Kita verlangt?** (umschrieben)

Der Produzent (Thermovent Heiztechnik GmbH) hat für den Transport der Heizmaschine eine Fracht per Spedition, frei Baustelle, verlangt [4].

Quellen: Buchhaltung/Eingangsrechnungen/2024/doc03394.pdf, Seite 1. Erwartet: Buchhaltung/Eingangsrechnungen/2024/doc03394.pdf (erwartetes Dokument als Quelle). 70 s.

**2. Ist uns Neonreklame vorne am Gebäude erlaubt, und wie groß maximal?** (umschrieben)

Dazu steht in den Dokumenten, die Sie lesen dürfen, nichts Passendes.

Quellen: keine. Erwartet: Verträge/Mietvertrag_Buero_Gewerbepark14.pdf (keine Antwort). 40 s.

**3. Wie rasch müssen wir im Winter bei den Mehrparteienhäusern auftauchen, wenn alles kalt ist?** (umschrieben)

Dazu steht in den Dokumenten, die Sie lesen dürfen, nichts Passendes.

Quellen: keine. Erwartet: Verträge/Wartungsvertrag_Heimstatt_Traun.pdf (keine Antwort, Dokument war nicht unter den Fundstellen). 43 s.

**4. Wie hoch ist derzeit unsere Eigenbeteiligung, wenn eines der Autos einen Blechschaden hat?** (umschrieben)

Die Eigenbeteiligung bei einem Blechschaden (Parkschaden oder Kratzer) beträgt 250,00 EUR, da im Vollkasko-Vertrag ein Selbstbehalt von 250,00 EUR für Teilkasko (u. a. Glasbruch, Tierkollision) festgelegt ist [1]. Bei Lenkern unter 23 Jahren beträgt der Selbstbehalt jedoch 800,00 EUR [1]. Da Blechschäden im Rahmen von Teilkasko fallen, gilt hier der Selbstbehalt von 250,00 EUR. Die Fundstelle bezieht sich auf die Versicherungspolice (Dokumentart: Versicherungsvertrag, Datei: doc03401.pdf).

Quellen: Versicherungen/doc03401.pdf, Seite 1. Erwartet: Versicherungen/doc03401.pdf (erwartetes Dokument als Quelle). 74 s.

**5. Wann soll im Wirtshaus die Entlüftung der Kochstelle montiert werden?** (umschrieben)

Dazu steht in den Dokumenten, die Sie lesen dürfen, nichts Passendes.

Quellen: keine. Erwartet: Kunden/Gasthof_Kreuzmayr/A-2024-058.pdf (keine Antwort). 54 s.

**6. Was haben wir im Frühjahr für Blätter und Kartuschen im Schreibwarenladen ausgegeben?** (umschrieben)

Im Frühjahr wurden Kopierpapier (6 Kartons, 80 g, weiß) und Toner schwarz für Laserdrucker (23°SCk, ca. 6.000 Seiten) im Schreibwarenladen ausgegeben [2]. Die Ausgaben erfolgten am 17. April 2024.

Quellen: Scans/Posteingang/scan_20240419_0002.pdf, Seite 1. Erwartet: Scans/Posteingang/scan_20240419_0002.pdf (erwartetes Dokument als Quelle). 68 s.

**7. Wie viel mussten wir bei der Elektrizität für 2023 drauflegen?** (umschrieben)

Für die Elektrizität im Jahr 2023 mussten wir insgesamt 9.842,17 EUR brutto drauflegen [1]. Dieser Betrag umfasst den Nettoverbrauch von 8.201,81 EUR sowie die 20 % USt von 1.640,36 EUR.

Quellen: Scans/Posteingang/scan_20240115_0003.pdf, Seite 1. Erwartet: Scans/Posteingang/scan_20240115_0003.pdf (erwartetes Dokument als Quelle). 66 s.

**8. Wann steht bei uns der große E-Check durch den Gutachter wieder an?** (umschrieben)

Der große E-Check durch den Gutachter steht wieder am 17. Oktober 2024 an [3]. Dies bezieht sich auf die jährliche Überprüfung der Feuerungsanlage mit Abgasmessung.

Quellen: Scans/Handy/IMG_4688.jpg, Seite 1. Erwartet: Scans/Posteingang/scan_20240529_0010.pdf (andere Quelle). 38 s.

**9. Wann hat unser Azubi ausgelernt?** (umschrieben)

Dazu steht in den Dokumenten, die Sie lesen dürfen, nichts Passendes.

Quellen: keine. Erwartet: Personal/doc00871.pdf (keine Antwort). 35 s.

**10. Um wie viel Prozent wird die Autoversicherung 2025 teurer?** (umschrieben)

Die Autoversicherung wird 2025 um 6,8 % teurer [1].

Quellen: Versicherungen/scan_0044.pdf, Seite 1. Erwartet: Versicherungen/scan_0044.pdf (erwartetes Dokument als Quelle). 59 s.

**11. Was kostet uns jeder Tag Verspätung in der Kita?** (umschrieben)

Dazu steht in den Dokumenten, die Sie lesen dürfen, nichts Passendes.

Quellen: keine. Erwartet: Projekte/Kindergarten_Oberweidach/Auftragsschreiben_Gemeinde.pdf (keine Antwort, Dokument war nicht unter den Fundstellen). 42 s.

**12. Wie lange hängen wir noch am Provider für unsere Datenleitung?** (umschrieben)

Wir hängen noch bis 30.11.2026 am Provider, da die Mindestvertragsdauer 24 Monate ab 01.12.2024 beträgt und danach eine Kündigungsfrist von drei Monaten zum Monatsende gilt [2].

Quellen: Scans/Posteingang/scan_20241202_0003.pdf, Seite 1. Erwartet: Scans/Posteingang/scan_20241202_0003.pdf (erwartetes Dokument als Quelle). 48 s.

**13. Wann kommt der Kaminkehrer zu uns?** (umschrieben)

Der Kaminkehrer kommt am Donnerstag, 17. Oktober 2024, zwischen 8:00 und 10:00 Uhr [2].

Quellen: Scans/Handy/IMG_4688.jpg, Seite 1. Erwartet: Scans/Handy/IMG_4688.jpg (erwartetes Dokument als Quelle). 47 s.

**14. Wie kommen Laster zu uns, solange vorne gebaggert wird?** (umschrieben)

Dazu steht in den Dokumenten, die Sie lesen dürfen, nichts Passendes.

Quellen: keine. Erwartet: Scans/Handy/IMG_5177.png (keine Antwort). 31 s.

**15. Was wurde mit dem Wirt ausgemacht, wie er seine Schulden abstottern darf?** (umschrieben)

Mit dem Wirt Herrn Franz Kreuzmayr wurde vereinbart, dass der offene Betrag von 17.496,00 EUR in drei gleiche Raten zu je 5.832,00 EUR bezahlt wird, fällig am 15.08., 15.09. und 15.10.2024 [2]. Wenn eine Rate länger als sieben Tage in Rückstand gerät, wird der gesamte Rest sofort fällig [2].

Quellen: Kunden/Gasthof_Kreuzmayr/Dokument1.docx. Erwartet: Kunden/Gasthof_Kreuzmayr/Dokument1.docx (erwartetes Dokument als Quelle). 65 s.

**16. Ab wann hat sich die Nutzung der Ofenhitze für den Brotladen bezahlt gemacht?** (umschrieben)

Dazu steht in den Dokumenten, die Sie lesen dürfen, nichts Passendes.

Quellen: keine. Erwartet: Kunden/Baeckerei_Holzinger/Dokument3.docx (keine Antwort). 50 s.

**17. Was bekommt man extra, wenn man sieben Tage lang für Notrufe parat stehen muss?** (umschrieben)

Es wird keine extra Vergütung für sieben Tage langes Paratstehen genannt. Die Bereitschaftsdienstregelung bezieht sich auf eine wöchentliche Bereitschaft von Freitag 12:00 bis zum nächsten Freitag 12:00 Uhr, mit einer Wochenpauschale von 180,00 EUR brutto [2]. Keine Angabe für sieben Tage.

Quellen: Organisation/Dokument2.docx. Erwartet: Organisation/Dokument2.docx (erwartetes Dokument als Quelle). 55 s.

**18. Was verlangen wir, wenn wir bei jemandem daheim die Gasheizung durchchecken?** (umschrieben)

Wir verlangen, dass der Heizraum und die Putztür am Dachboden zugänglich sind sowie das Prüfbuch bereitliegt [1]. Zudem erfolgt eine Abgasmessung und Funktionsprüfung aller Sicherheitseinrichtungen [2].

Quellen: Scans/Handy/IMG_4688.jpg, Seite 1; Verträge/Wartungsvertrag_Heimstatt_Traun.pdf, Seite 1. Erwartet: Kalkulation/Preisliste_2024.xlsx (andere Quelle, Dokument war nicht unter den Fundstellen). 44 s.

**19. Wie viel Zuschuss vom Staat gibt es, wenn jemand seine Ölheizung rauswirft?** (umschrieben)

Dazu steht in den Dokumenten, die Sie lesen dürfen, nichts Passendes.

Quellen: keine. Erwartet: Marketing/Präsentation1.pptx (keine Antwort). 37 s.

**20. Wohin wandert die Backup-Festplatte, damit sie bei Feuer nicht mit verbrennt?** (umschrieben)

Die Backup-Festplatte wird von Sabine nach dem Wechsel zu Hause im Schließfach verwahrt, sodass sie bei Feuer nicht mit verbrennt [5].

Quellen: IT/LIESMICH_Datensicherung.txt. Erwartet: IT/LIESMICH_Datensicherung.txt (erwartetes Dokument als Quelle). 42 s.

