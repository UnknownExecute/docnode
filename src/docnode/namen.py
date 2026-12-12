"""Namen natürlicher Personen im Text, nur mit Regeln und ohne Netz.

Erkannt wird, was wie ein Name geschrieben ist: nach einer Anrede oder einem
Titel („Herrn Ing. Josef Dallinger“), ein bekannter Vorname vor einem Nachnamen
(„Maria Stockinger“) oder dahinter („Reisinger, Lukas“). Firmen, die einen
Personennamen tragen („Elektro Brandner GmbH“), und Straßen („Hans-Sachs-Straße“)
zählen nicht. Das ist ein Hinweis, kein Beweis: Seltene Vornamen ohne Anrede
bleiben unerkannt, und ein Name allein sagt noch nichts über den Schutzbedarf.

Das Modul liefert außerdem die Merkmale, an denen `anschriften.py` eine Firma
oder Behörde von einer Person unterscheidet.
"""

from __future__ import annotations

import re

_VORNAMEN_ROH = """
Adam Adelheid Adrian Agnes Ahmed Ahmet Albert Albin Aleksandar Alexander Alexandra Alfons Alfred Ali
Alice Alina Alois Aloisia Amelie Amir Ana Anastasia Andrea Andreas Andrej Andrzej Angela Angelika
Anita Anja Anke Ann Anna Annalena Anne Annegret Anneliese Annemarie Annette Annika Anton Antonia
Armin Arnold Arthur August Aylin Ayse Barbara Bastian Beate Beatrix Ben Benedikt Benjamin Bernadette
Bernd Bernhard Berta Berthold Bettina Bianca Birgit Björn Bogdan Boris Brigitte Bruno Burkhard
Carina Carl Carla Carmen Carola Carolin Caroline Carsten Cem Charlotte Chiara Christa Christel
Christian Christiane Christina Christine Christoph Christopher Clara Claudia Claus Clemens Conny
Cornelia Dagmar Damir Daniel Daniela Dario David Denis Dennis Diana Dieter Dietmar Dirk Dominic
Dominik Dominika Doris Dorothea Dragan Dragana Eberhard Eckhard Edeltraud Edgar Edith Edmund Eduard
Edwin Egon Elena Eleonore Elfriede Elias Elif Elisa Elisabeth Elke Ella Ellen Elmar Elsa Else Emil
Emilia Emily Emina Emir Emma Engelbert Enrico Erhard Eric Erich Erik Erika Erna Erwin Esther Eugen
Eva Ewa Ewald Fabian Fatima Fatma Felix Ferdinand Filip Finn Florian Frank Franziska Franz Frauke
Frieda Friederike Friedrich Fritz Gabi Gabriel Gabriela Gabriele Georg Gerald Gerda Gerhard Gerlinde
Gernot Gerold Gertraud Gertrud Gisela Goran Gottfried Gregor Greta Gudrun Guido Günter Günther
Gunther Gustav Hakan Hanna Hannah Hannelore Hannes Hans Harald Harry Hartmut Hasan Hedwig Heidemarie
Heidi Heike Heiko Heiner Heinrich Heinz Helene Helga Helmut Helmuth Hendrik Henrik Henry Herbert
Heribert Hermann Hermine Herta Hertha Hilde Hildegard Holger Horst Hubert Hugo Ibrahim Ida Ignaz
Ilona Ilse Ina Ines Inge Ingeborg Ingo Ingrid Irene Irina Iris Irmgard Isabel Isabella Isabelle
Ivan Ivana Ivo Jakob Jana Janina Jannik Jannis Jaqueline Jasmin Jasmina Jelena Jennifer Jens Jessica
Joachim Jochen Johann Johanna Johannes Jonas Jonathan Jörg Josef Josefa Josefine Joseph Josip Judith
Julia Julian Juliane Julius Jürgen Jutta Kai Karin Karina Karl Karla Karolina Karoline Karsten
Katarina Katharina Kathrin Katja Katrin Kerstin Kevin Kilian Kirsten Klara Klaus Klemens Konrad
Konstantin Korbinian Kornelia Kristin Kristina Kurt Lara Lars Laura Lea Leah Lena Leni Leo Leon
Leonhard Leonie Leopold Leopoldine Lieselotte Lilli Lina Linda Lisa Lorenz Lothar Lotte Louis
Louisa Luca Lucas Ludwig Luis Luisa Luise Lukas Lydia Magdalena Maik Maja Manfred Manuel Manuela
Marc Marcel Marco Marcus Mareike Maren Margarete Margarethe Margit Margot Margret Maria Marian
Marianne Marie Marija Marijana Marina Mario Marion Marius Marko Markus Marlene Marlies Marta Martha
Martin Martina Marvin Mathias Matteo Matthias Max Maximilian Mehmet Meike Melanie Melissa Merve
Mia Michael Michaela Michel Michelle Milan Milena Mira Miriam Mirjam Mirko Miroslav Mohamed
Mohammad Mohammed Monika Moritz Murat Mustafa Nadine Nadja Natalia Natalie Natascha Nico Nicole
Niklas Nikola Nikolaus Nils Nina Noah Norbert Nora Oliver Olga Oskar Osman Oswald Otmar Ottilie
Otto Pascal Patricia Patrick Patrik Paul Paula Paulina Pauline Peter Petra Philip Philipp Pia Piotr
Rafael Raimund Rainer Ralf Ralph Ramona Raphael Rebecca Regina Reinhard Reinhold Renate Rene René
Resi Richard Rita Robert Roberta Robin Roland Rolf Roman Romana Ronald Ronja Rosa Rosalinde
Rosemarie Rosi Roswitha Rudi Rudolf Rupert Ruth Sabine Sabrina Samuel Sandra Sara Sarah Sascha
Sebastian Selina Sepp Serkan Severin Siegfried Sieglinde Sigrid Silke Silvia Simon Simone Sofia
Sofie Sonja Sophia Sophie Stefan Stefanie Steffen Steffi Stephan Stephanie Susanne Svea Sven
Svenja Svetlana Sylvia Tamara Tanja Tatjana Teresa Thea Theo Theodor Theresa Therese Theresia
Thomas Thorsten Tim Timo Tina Tobias Tom Toni Torsten Traudl Ulf Uli Ulla Ulrich Ulrike Ursula
Uschi Ute Uwe Valentin Valentina Valerie Vanessa Vera Verena Veronika Viktor Viktoria Vincent
Vinzenz Volker Walburga Waldemar Walter Waltraud Wendelin Werner Wilfried Wilhelm Wilhelmine Willi
Wolfgang Wolfram Xaver Yasemin Yusuf Yvonne Zeynep Zofia Zoran Zuzana
"""
VORNAMEN = frozenset(_VORNAMEN_ROH.split())

_GROSS = "A-ZÄÖÜČĆŽŠĐÉ"
_KLEIN = "a-zäöüßčćžšđéèáóàíńłřý"
_WORT = rf"[{_GROSS}][{_KLEIN}]+"
# Nachname: ein großgeschriebenes Wort, auch mit Bindestrich oder Adelszusatz
_NACHNAME = rf"(?:(?:von|van|de|zu|vom)\s)?{_WORT}(?:-{_WORT})?"
_VORNAME = "(?:" + "|".join(sorted(VORNAMEN, key=len, reverse=True)) + ")"
_VORNAMEN_FOLGE = rf"{_VORNAME}(?:-{_VORNAME})?(?:\s{_VORNAME}|\s[{_GROSS}]\.)?(?:\s(?:und|u\.|&)\s{_VORNAME})?"
_TITEL = (r"(?:Dr\.|Mag\.|Ing\.|Dipl\.-?\s?Ing\.|DI|Prof\.|Dipl\.-?\s?Kfm\.|Dkfm\.|MMag\.|DDr\.|med\.|"
          r"jur\.|techn\.|rer\.\s?nat\.|Mag\.a|Dr\.in|BSc|MSc|MBA|M\.A\.|B\.A\.|\(FH\))")
_ANREDE = r"(?:Herrn|Herr|Frau|Hr\.|Fr\.|Familie|Fam\.|Eheleute|Ehepaar)"

# Wörter, die nach einem Vornamen keinen Nachnamen bilden
_KEIN_NACHNAME = frozenset("""
Straße Strasse Gasse Platz Weg Allee Ring Hof Schule Stiftung Preis Universität Gymnasium Kirche
Kapelle Kaserne Brücke Haus Heim Saal Halle Park Spital Stift Tag Fest Himmelfahrt Empfängnis
GmbH Und Oder Der Die Das Am Im Vom Zum Zur Bei Mit Für Ist Hat Wird War Sehr Bitte Danke Hallo
Liebe Lieber Guten Telefon Tel Mobil Fax Mail Email Seite Datum Betreff Rechnung Angebot Auftrag
Nr Str Januar Jänner Februar März April Mai Juni Juli August September Oktober November Dezember
Montag Dienstag Mittwoch Donnerstag Freitag Samstag Sonntag Urlaub Krank Krankenstand Schule Frei
""".split())
# Wörter, die vor einem Vornamen kein Nachname sind (für „Nachname Vorname“)
_KEIN_NAME_DAVOR = _KEIN_NACHNAME | frozenset("""
Herr Herrn Frau Familie Kollege Kollegin Chef Chefin Meister Geselle Lehrling Monteur Techniker
Mitarbeiter Mitarbeiterin Kunde Kundin Name Vorname Nachname Ansprechpartner Ansprechpartnerin
Inhaber Inhaberin Geschäftsführer Geschäftsführerin Bearbeiter Bearbeiterin Betreuer Betreuerin
Sachbearbeiter Sachbearbeiterin Fahrer Fahrerin Bauleiter Bauleiterin Projektleiter Projektleiterin
Tochter Sohn Mutter Vater Bruder Schwester Onkel Tante Oma Opa Gruß Grüße Gez Kontakt Leitung
Protokoll Teilnehmer Anwesend Verteiler Von An Cc Unterschrift Vertreten Vertretung Durch
""".split())

# Woran man eine Firma, Behörde oder Einrichtung erkennt
FIRMA = re.compile(
    r"(?<![\w])(?:GmbH|GesmbH|Ges\.\s?m\.\s?b\.\s?H\.?|AG|KG|OG|OHG|GbR|eG|UG|SE|e\.\s?U\.|e\.\s?K\.|e\.\s?V\.|"
    r"KEG|Ltd\.?|Inc\.?|S\.r\.l\.|S\.p\.A\.|B\.V\.|&\sCo\.?|&\sSöhne|&\sSohn|reg\.\s?Gen\.|Gen\.\s?m\.\s?b\.\s?H\.|"
    r"Genossenschaft|Verein|Stiftung|Verband|Gemeinde(?:amt)?|Marktgemeinde|Stadtgemeinde|Stadt(?:amt|werke|"
    r"verwaltung)|Magistrat|Finanzamt|Landratsamt|Amt|Bezirkshauptmannschaft|Behörde|Kammer|Wirtschaftskammer|"
    r"Handwerkskammer|Innung|Krankenkasse|Gesundheitskasse|ÖGK|AOK|Berufsgenossenschaft|Versicherung(?:en)?|"
    r"Bank|Sparkasse|Raiffeisen\w*|Volksbank|Schule|Volksschule|Mittelschule|Gymnasium|Kindergarten|"
    r"Universität|Hochschule|Klinik(?:um)?|Krankenhaus|Praxis|Ordination|Kanzlei|Notariat|Hotel|Gasthof|Gasthaus|"
    r"Pension|Restaurant|Café|Apotheke|Baustelle|Bauvorhaben|BV|Firma|Fa\.|Postfach|"
    r"Filiale|Zweigstelle|Niederlassung|Zentrale|Standort|Hausverwaltung|Pfarramt|Pfarre|Kirchengemeinde|"
    r"Gericht|Amtsgericht|Landesgericht|Bezirksgericht|Polizei\w*|Feuerwehr|Abteilung|Autohaus|Elektro|"
    r"z\.\s?Hd\.|Hd\.|z\.\s?H\.|zu\sHanden|Facharzt|Fachärztin|Zahnarzt|Zahnärztin|Arzt|Ärztin|Rechtsanwalt|"
    r"Rechtsanwältin|Rechtsanwälte|Steuerberater(?:in)?|Notar(?:in)?|Architekt(?:in)?|Wirtschaftstreuhänder(?:in)?|"
    r"Wirtschaftsprüfer(?:in)?|Ziviltechniker(?:in)?|Ingenieurbüro|Sachverständiger?|c/o\s(?=\S+\s(?:GmbH|AG|KG))|"
    r"\w+(?:werk|werke|erei|bau|technik|handel|großhandel|service|markt|zentrum|gesellschaft|verwaltung|betrieb|"
    r"betriebe|werkstätten|werkstatt|systeme|logistik|transporte|spedition|verlag|druck|studio|büro|"
    r"genossenschaft|beratung|planung|praxis|kanzlei|apotheke|hotel|kasse|bank|schule|verein|firma|institut|agentur|akademie|holding|gruppe|group))(?![\w])")

_MUSTER = [
    # Anrede (und Titel) vor dem Namen, der Vorname darf fehlen
    re.compile(rf"(?<!\w){_ANREDE}\s(?:{_TITEL}\s)*((?:{_VORNAMEN_FOLGE}\s)?{_NACHNAME})(?![\w-])"),
    # Titel vor dem Namen
    re.compile(rf"(?<![\w.]){_TITEL}\s(?:{_TITEL}\s)*((?:{_VORNAMEN_FOLGE}\s)?{_NACHNAME})(?![\w-])"),
    # Vorname Nachname
    re.compile(rf"(?<![\w-])({_VORNAMEN_FOLGE}\s{_NACHNAME})(?![\w-])"),
    # Nachname, Vorname
    re.compile(rf"(?<![\w-])({_NACHNAME},\s{_VORNAMEN_FOLGE})(?![\w-])"),
]
# Nachname Vorname ohne Komma: nur, wenn die Zelle oder Zeile nichts anderes enthält
_ZELLE_NACHNAME_VORNAME = re.compile(rf"\s*({_NACHNAME}\s{_VORNAMEN_FOLGE})\s*")
_TRENNER = re.compile(r"[|\t]")
# Formulare: „Familienname | Thaler“, „Vorname Magdalena“
_FELD_NACHNAME = re.compile(rf"(?<!\w)(?:Familienname|Nachname|Zuname)\s*[:|]?\s*({_NACHNAME})(?![\w-])")
_FELD_VORNAME = re.compile(rf"(?<!\w)Vorname[n]?\s*[:|]?\s*({_VORNAME})(?![\w-])")
# Abkürzungen, nach denen der Index eine Zeile umbricht, obwohl sie weitergeht
_ABKUERZUNG_AM_ENDE = re.compile(r"(?:(?<![\w])[A-Za-zäöü]|[Ss]tr|Nr|Fam|Hr|Fr|Dr|Mag|Ing|Hd|Tel|med|dent|Dipl|Prof|"
                                 r"geb|bzw|ca|inkl|zzgl|St|Bgm|Dkfm)\.$")


def verbinde_zeilen(text: str) -> str:
    """Der Index trennt lange Absätze an Satzenden und hält dabei auch Abkürzungen
    für ein Satzende („Jahnstr.“ / „6“, „Bernau a.“ / „Chiemsee“). Solche Zeilen
    werden hier wieder verbunden."""
    zeilen: list[str] = []
    for zeile in text.split("\n"):
        if zeilen and zeile.strip() and _ABKUERZUNG_AM_ENDE.search(zeilen[-1].rstrip()):
            zeilen[-1] = zeilen[-1].rstrip() + " " + zeile.lstrip()
        else:
            zeilen.append(zeile)
    return "\n".join(zeilen)


def _ist_nachname(wort: str) -> bool:
    letztes = wort.split()[-1].split("-")[-1]
    return letztes not in _KEIN_NACHNAME


def _firma_daneben(zeile: str, anfang: int, ende: int) -> bool:
    """Steht der Name als Teil eines Firmennamens? Geprüft wird das Stück der Zeile
    um den Fund, begrenzt durch Satz- und Spaltentrenner."""
    links = max(zeile.rfind(t, 0, anfang) for t in (",", "|", ";", ":", "·", "(", "\t")) + 1
    rechts = min((p for p in (zeile.find(t, ende) for t in (",", "|", ";", "·", ")", "\t")) if p >= 0),
                 default=len(zeile))
    davor, danach = zeile[links:anfang], zeile[ende:rechts]
    # danach: Rechtsform direkt hinter dem Namen („Franz Kreuzmayr e.U.“, „Huber & Söhne“)
    if FIRMA.match(danach.lstrip()[:40].lstrip("- ")) or re.match(r"\s*(?:&|\+)\s", danach):
        return True
    # davor: Firmenwort unmittelbar vor dem Namen („Sägewerk Franz Kogler“, „Elektro Brandner“)
    letztes = re.search(r"(\S+)\s*$", davor)
    return bool(letztes and FIRMA.fullmatch(letztes.group(1)))


def finde_in_zeile(zeile: str) -> list[str]:
    """Die Namen in einer Zeile, jeder einmal."""
    funde: dict[tuple[int, int], str] = {}
    for nummer, muster in enumerate(_MUSTER):
        for fund in muster.finditer(zeile):
            name = fund.group(1)
            if nummer in (0, 1, 2) and not _ist_nachname(name):
                continue
            if nummer == 3 and name.split(",")[0].split()[-1] in _KEIN_NAME_DAVOR:
                continue
            if nummer == 2 and len(name.split()) == 2 and name.split()[1] in VORNAMEN \
                    and name.split()[0] not in VORNAMEN:
                continue
            if _firma_daneben(zeile, fund.start(1), fund.end(1)):
                continue
            if any(a <= fund.start(1) < e or a < fund.end(1) <= e for a, e in funde):
                continue
            funde[(fund.start(1), fund.end(1))] = name
    for zelle in _TRENNER.split(zeile):
        fund = _ZELLE_NACHNAME_VORNAME.fullmatch(zelle)
        if fund and fund.group(1).split()[0] not in _KEIN_NAME_DAVOR \
                and fund.group(1).split()[0] not in VORNAMEN:
            ort = zeile.find(fund.group(1))
            if not any(a <= ort < e for a, e in funde):
                funde[(ort, ort + len(fund.group(1)))] = fund.group(1)
    zellen = [z.strip() for z in _TRENNER.split(zeile)]
    for links, rechts in zip(zellen, zellen[1:]):
        for vorname, nachname in ((links, rechts), (rechts, links)):
            if vorname in VORNAMEN and re.fullmatch(_NACHNAME, nachname) and nachname not in VORNAMEN \
                    and nachname not in _KEIN_NAME_DAVOR:
                ort = zeile.find(links)
                if not any(a <= ort < e for a, e in funde):
                    funde[(ort, ort + 1)] = f"{vorname} {nachname}"
    for muster, verboten in ((_FELD_NACHNAME, _KEIN_NAME_DAVOR), (_FELD_VORNAME, frozenset())):
        for fund in muster.finditer(zeile):
            if fund.group(1) not in verboten and not any(a <= fund.start(1) < e for a, e in funde):
                funde[(fund.start(1), fund.end(1))] = fund.group(1)
    return [" ".join(n.split()) for _, n in sorted(funde.items())]


def finde(text: str) -> list[str]:
    """Alle Namen im Text in der Reihenfolge des Auftretens (mit Wiederholungen)."""
    namen: list[str] = []
    for zeile in verbinde_zeilen(text).split("\n"):
        if zeile.strip():
            namen.extend(finde_in_zeile(zeile))
    return namen


def ist_anrede(zeile: str) -> bool:
    """Eine Zeile, die nur aus einer Anrede besteht („Herrn“, „Familie“, „Herrn Ing.“)."""
    return bool(re.fullmatch(rf"\s*{_ANREDE}(?:\s{_TITEL})*\s*", zeile))


def nennt_person(zeile: str) -> bool:
    return bool(finde_in_zeile(zeile))


_ADRESSE_IM_NETZ = re.compile(r"\S+@\S+|(?:https?://|www\.)\S+")


def nennt_firma(zeile: str) -> bool:
    """Firmenwörter in E-Mail- und Webadressen zählen nicht (die Absenderzeile mit
    „office@…-haustechnik“ steht oft direkt über dem Empfänger)."""
    return bool(FIRMA.search(_ADRESSE_IM_NETZ.sub(" ", zeile)))


def schluessel(name: str) -> str:
    """Gleiche Person in verschiedener Schreibweise („Reisinger, Lukas“, „Lukas Reisinger“)."""
    return " ".join(sorted(w.casefold() for w in re.findall(r"\w+", name) if w not in ("und", "u")))
