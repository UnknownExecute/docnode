"""Kommandozeile: docnode modell-laden | indexieren | suchen | auswerten | bericht | einstufen |
klassifizierung | bericht-auswerten | dienst | mcp | fragen."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import netzsperre
from .einbettung import STANDARD_MODELLPFAD, erzeuge_einbetter
from .ocr import CLAUDE_MODELL, claude_installiert
from .ocr import QUELLEN as OCR_QUELLEN
from .sprachmodell import CLAUDE_MODELL as ASSISTENT_CLAUDE_MODELL
from .sprachmodell import STANDARD_ADRESSE as MODELL_ADRESSE

STANDARD_DB = "index/docnode.db"
STANDARD_DIENST_DB = "index/dienst.db"
STANDARD_PORT = 8765


def _parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="docnode", description="Lokale Dokumentensuche")
    befehle = p.add_subparsers(dest="befehl", required=True)

    m = befehle.add_parser("modell-laden", help="BGE-M3 einmalig lokal ablegen (einziger Netzwerkzugriff)")
    m.add_argument("--ziel", default=str(STANDARD_MODELLPFAD))

    i = befehle.add_parser("indexieren", help="Ordner einlesen und Index aufbauen")
    i.add_argument("ordner", nargs="?", default="korpus")
    i.add_argument("--db", default=STANDARD_DB)
    i.add_argument("--einbetter", choices=["bge-m3", "hash", "keiner"], default="bge-m3")
    i.add_argument("--modell", default=str(STANDARD_MODELLPFAD))
    i.add_argument("--ohne-ocr", action="store_true")
    i.add_argument("--ocr-jobs", type=int, default=None,
                   help="Prozessorkerne für die OCR, verteilt auf mehrere Dateien (Standard: alle)")
    i.add_argument("--ocr-quelle", choices=list(OCR_QUELLEN), default="lokal",
                   help="lokal (Standard, Tesseract) oder claude (Cloud: sendet Seiten ohne "
                        "Textschicht an die Anthropic-API)")
    i.add_argument("--claude-modell", default=CLAUDE_MODELL,
                   help=f"Modell für --ocr-quelle claude (Standard: {CLAUDE_MODELL})")
    i.add_argument("--leise", action="store_true")

    s = befehle.add_parser("suchen", help="Im Index suchen")
    s.add_argument("frage")
    s.add_argument("--db", default=STANDARD_DB)
    s.add_argument("-k", type=int, default=10)
    s.add_argument("--modus", choices=["hybrid", "volltext", "vektor"], default="hybrid")

    a = befehle.add_parser("auswerten", help="fragen.csv auswerten: Trefferquote und Durchsatz")
    a.add_argument("--fragen", default="fragen.csv")
    a.add_argument("--db", default=STANDARD_DB)
    a.add_argument("--bericht", default=None, help="Bericht zusätzlich als Markdown-Datei speichern")
    a.add_argument("--kennzeichnung", default="",
                   help='Datengrundlage im Bericht nennen, z. B. "synthetischer Korpus"')
    a.add_argument("--ziel", type=float, default=0.8, help="Zielwert Top 5 (Standard 0.8)")

    b = befehle.add_parser("bericht", help="Klassifizierungsbericht: Vorschlag je Dokument und Ordner, "
                                           "personenbezogene Daten, Duplikate")
    b.add_argument("--db", default=STANDARD_DB)
    b.add_argument("--format", choices=["md", "html", "csv", "xlsx"], default=None,
                   help="Standard: nach der Endung von --ausgabe, sonst md")
    b.add_argument("--ausgabe", default=None, metavar="DATEI",
                   help="Bericht in diese Datei schreiben (ohne: Markdown auf die Standardausgabe)")
    b.add_argument("--ordner", default=None, metavar="KENNUNG", help="Nur dieser Quellordner")
    b.add_argument("--kennzeichnung", default="",
                   help='Datengrundlage im Bericht nennen, z. B. "synthetischer Korpus"')

    e = befehle.add_parser("einstufen", help="Stufe für eine Datei oder einen Ordner bestätigen "
                                             "(Entscheidung eines Menschen, wird mit Namen vermerkt)")
    e.add_argument("pfad", help="Indexpfad der Datei oder des Ordners, wie im Bericht")
    e.add_argument("stufe", help='Name oder Kennung der Stufe, „vorschlag“ übernimmt den Vorschlag, '
                                 '„-“ nimmt die Einstufung zurück')
    e.add_argument("--db", default=STANDARD_DB)
    e.add_argument("--als-ordner", action="store_true", help="Der Pfad ist ein Ordner")
    e.add_argument("--anmerkung", default="")

    le = befehle.add_parser("lenken", help="Freigabe und Prüfdatum für eine Datei oder einen Ordner eintragen")
    le.add_argument("pfad", help="Indexpfad der Datei oder des Ordners, wie im Bericht")
    le.add_argument("--db", default=STANDARD_DB)
    le.add_argument("--als-ordner", action="store_true", help="Der Pfad ist ein Ordner")
    freigabe = le.add_mutually_exclusive_group()
    freigabe.add_argument("--freigeben", action="store_true", help="Freigabe durch den angemeldeten Benutzer")
    freigabe.add_argument("--freigabe-zuruecknehmen", action="store_true")
    le.add_argument("--pruefdatum", default=None, metavar="DATUM",
                    help='Nächste Prüfung fällig am (JJJJ-MM-TT oder TT.MM.JJJJ), "-" löscht es')
    le.add_argument("--anmerkung", default="")

    li = befehle.add_parser("lenkung-import", help="Vertraulichkeit, Freigabe und Prüfdatum aus einer "
                                                   "CSV-Datei einlesen (z. B. Export eines anderen Programms)")
    li.add_argument("datei", help="CSV mit den Spalten pfad, ziel, vertraulichkeit, freigegeben_von, "
                                  "freigegeben_am, pruefdatum (nur pfad ist Pflicht)")
    li.add_argument("--quelle", required=True, help="Name der Quelle, steht danach an jeder Angabe")
    li.add_argument("--db", default=STANDARD_DB)
    li.add_argument("--nur-pruefen", action="store_true", help="Nichts schreiben, nur melden")

    kl = befehle.add_parser("klassifizierung", help="Stufen und Regeln als JSON zeigen oder laden")
    kl.add_argument("--db", default=STANDARD_DB)
    kl.add_argument("--laden", default=None, metavar="DATEI", help="Stufen und Regeln aus dieser JSON-Datei")

    ba = befehle.add_parser("bericht-auswerten", help="Vorschläge, Erkennung und Duplikate gegen eine "
                                                      "Erwartungsdatei messen")
    ba.add_argument("--erwartung", default="testdaten/einstufung.csv")
    ba.add_argument("--db", default=STANDARD_DB)
    ba.add_argument("--bericht", default=None, help="Messung zusätzlich als Markdown-Datei speichern")
    ba.add_argument("--kennzeichnung", default="")

    d = befehle.add_parser("dienst", help="Lokalen Dienst mit Web-Oberfläche starten")
    d.add_argument("--db", default=STANDARD_DIENST_DB)
    d.add_argument("--einbetter", choices=["bge-m3", "hash", "keiner"], default="bge-m3")
    d.add_argument("--modell", default=str(STANDARD_MODELLPFAD))
    d.add_argument("--port", type=int, default=STANDARD_PORT)
    d.add_argument("--ordner", action="append", default=[], metavar="PFAD",
                   help="Quellordner aufnehmen (mehrfach möglich); wird nur gelesen")
    d.add_argument("--ohne-ocr", action="store_true")
    d.add_argument("--abgleich-sekunden", type=float, default=300.0,
                   help="Abstand des regelmäßigen Abgleichs (Standard 300)")
    d.add_argument("--kein-browser", action="store_true", help="Den Browser nicht selbst öffnen")
    d.add_argument("--firmenbetrieb", default=None, metavar="DATEI",
                   help="Phase 3: Dienst für das Firmennetz mit Anmeldung am Verzeichnis und Treffern nach "
                        "Windows-Rechten. DATEI sind die Einstellungen (TOML, docs/firmenbetrieb.md). "
                        "--port gilt dann nicht, Adresse und Port stehen in den Einstellungen")

    _assistent_angaben(d, "--assistent", mit_aus=True)

    f = befehle.add_parser(
        "fragen", help="Assistent: Frage in natürlicher Sprache, Antwort aus den Dokumenten mit "
                       "Quellen (Pfad und Seite). Braucht ein Sprachmodell: lokal oder Claude")
    f.add_argument("frage")
    f.add_argument("--db", default=STANDARD_DB)
    _assistent_angaben(f, "--sprachmodell", mit_aus=False)
    f.add_argument("--ordner", action="append", default=[], metavar="KENNUNG",
                   help="Nur aus diesen Quellordnern antworten (mehrfach möglich)")
    f.add_argument("--json", action="store_true", help="Antwort als JSON ausgeben")

    fa = befehle.add_parser("assistent-auswerten", help="Assistent gegen fragen.csv messen: Anteil der "
                                                         "Antworten mit dem erwarteten Dokument als Quelle")
    fa.add_argument("--fragen", default="fragen.csv")
    fa.add_argument("--db", default=STANDARD_DB)
    _assistent_angaben(fa, "--sprachmodell", mit_aus=False)
    fa.add_argument("--art", default=None, help="Nur Fragen dieser Art (z. B. umschrieben)")
    fa.add_argument("--jede", type=int, default=1, metavar="N", help="Nur jede N-te Frage (Standard: alle)")
    fa.add_argument("--versatz", type=int, default=0, metavar="N",
                    help="Mit --jede: bei der N-ten Frage beginnen (0 oder 1 bei --jede 2 ergibt zwei Hälften)")
    fa.add_argument("--bericht", default=None, help="Messung zusätzlich als Markdown-Datei speichern")
    fa.add_argument("--kennzeichnung", default="")
    fa.add_argument("--umgebung", default="", help='Angabe zur Hardware für den Bericht')

    r = befehle.add_parser(
        "rechte-abgleich",
        help="Phase 3: Windows-Rechte der Freigaben und Konten der Domäne in den Index übernehmen. "
             "Nur ein Hilfsprozess spricht dabei mit Dateiserver und Verzeichnis")
    r.add_argument("--db", default=STANDARD_DIENST_DB)
    r.add_argument("--einstellungen", required=True, metavar="DATEI",
                   help="Server, Freigaben und Dienstkonto als TOML (Aufbau: docs/rechtepruefung.md)")
    r.add_argument("--alle-minuten", type=float, default=0.0, metavar="N",
                   help="Den Abgleich alle N Minuten wiederholen, bis Strg+C (Standard: einmal)")

    c = befehle.add_parser(
        "mcp", help="Claude-Anbindung: Index als MCP-Server für Claude Desktop (sendet "
                    "Trefferinhalte an Anthropic, deshalb nur mit --an-claude-freigeben)")
    c.add_argument("--db", default=STANDARD_DIENST_DB)
    c.add_argument("--an-claude-freigeben", action="store_true",
                   help="Pflicht: bestätigt, dass Suchtreffer und gelesene Dokumenttexte "
                        "an Claude und damit an Anthropic gehen")
    c.add_argument("--ordner", action="append", default=[], metavar="KENNUNG",
                   help="Nur diese Quellordner freigeben (mehrfach möglich). Standard: alle im Index")
    c.add_argument("--protokoll", default=None, metavar="DATEI",
                   help="Protokoll der Abfragen (Standard: neben dem Index)")
    c.add_argument("--windows-rechte", action="store_true",
                   help="Prototyp: Treffer nach den im Index gespeicherten Windows-Rechten "
                        "filtern (Abgleich siehe docs/rechtepruefung.md). Ohne gespeicherte "
                        "Rechte gibt es keine Treffer")
    c.add_argument("--als-benutzer", default=None, metavar="NAME",
                   help="Nur zum Testen mit --windows-rechte: als dieses Domänenkonto abfragen "
                        "statt als der am Rechner angemeldete Benutzer")
    return p


def _assistent_angaben(p: argparse.ArgumentParser, schalter: str, *, mit_aus: bool) -> None:
    """Die Angaben zum Sprachmodell, gleich für `dienst` und `fragen`."""
    p.add_argument(schalter, dest="sprachmodell", choices=(["aus"] if mit_aus else []) + ["lokal", "claude"],
                   default="aus" if mit_aus else "lokal",
                   help=("Assistent für Fragen mit Quellenangabe: aus (Standard), " if mit_aus else "")
                        + "lokal (Modellserver auf diesem Rechner, z. B. Ollama oder llama.cpp) oder "
                          "claude (Cloud: sendet Frage und Fundstellen an die Anthropic-API)")
    p.add_argument("--sprachmodell-adresse", default=MODELL_ADRESSE, metavar="URL",
                   help=f"Adresse des lokalen Modellservers (Standard: {MODELL_ADRESSE}, nur dieser Rechner)")
    p.add_argument("--sprachmodell-name", default=None, metavar="NAME",
                   help="Name des Modells: beim lokalen Server wie dort geführt (bei Ollama Pflicht), "
                        f"bei claude das Claude-Modell (Standard: {ASSISTENT_CLAUDE_MODELL})")
    p.add_argument("--an-claude-freigeben", action="store_true",
                   help="Pflicht für claude: bestätigt, dass Fragen und Fundstellen an Anthropic gehen")
    p.add_argument("--cloud-stufen", default="", metavar="STUFEN",
                   help='Nur für claude: Stufen, deren Dokumente an Claude gehen dürfen, mit Komma '
                        '(z. B. "öffentlich,intern"). Es zählt die bestätigte Stufe. Ohne Angabe geht nichts hinaus')


ASSISTENT_FREIGABE_FEHLT = """\
Der Assistent mit Claude ist ausgeschaltet.

Mit ihm gehen jede Frage und die dazu gefundenen Textstellen an die Anthropic-API und verlassen
den Rechner. docnode selbst bleibt vom Netz getrennt, nur ein Hilfsprozess spricht mit der API.

Einschalten: zusätzlich --an-claude-freigeben und --cloud-stufen "öffentlich,intern"
Ohne Cloud: ein lokales Sprachmodell, siehe docs/assistent.md"""


def _sprachmodell(args):
    """Baut das Sprachmodell aus den Angaben. Liefert (Modell oder None, Liste der Cloud-Stufen)
    oder wirft SystemExit(2) mit Meldung."""
    from . import sprachmodell

    if args.sprachmodell == "aus":
        return None, []
    stufen = [t.strip() for t in args.cloud_stufen.split(",") if t.strip()]
    if args.sprachmodell == "claude":
        if not args.an_claude_freigeben:
            print(ASSISTENT_FREIGABE_FEHLT, file=sys.stderr)
            raise SystemExit(2)
        if not sprachmodell.claude_installiert():
            print('Für den Assistenten mit Claude fehlt die Bibliothek anthropic. '
                  'Installieren mit: uv pip install -e ".[cloud]"', file=sys.stderr)
            raise SystemExit(2)
        if not stufen:
            print("Hinweis: Ohne --cloud-stufen geht keine Fundstelle an Claude, der Assistent "
                  "findet dann nichts.", file=sys.stderr)
    try:
        return sprachmodell.erzeuge(args.sprachmodell, adresse=args.sprachmodell_adresse,
                                    modell=args.sprachmodell_name), stufen
    except sprachmodell.SprachmodellFehler as fehler:
        print(fehler, file=sys.stderr)
        raise SystemExit(2) from fehler


def _fragen(args) -> int:
    """Eine Frage an den Assistenten, als der am Rechner angemeldete Benutzer."""
    import json

    from . import assistent, einstufung
    from .auskunft import Auskunft
    from .protokoll import Protokoll, standardpfad
    from .rechte import OrdnerFreigabe, angemeldeter_benutzer
    from .speicher import Speicher
    from .sprachmodell import SprachmodellFehler

    if not Path(args.db).is_file():
        print(f"Index {args.db} nicht gefunden. Zuerst `docnode indexieren` ausführen.", file=sys.stderr)
        return 2
    try:
        modell, stufen = _sprachmodell(args)
    except SystemExit as ende:
        return int(ende.code or 2)
    speicher = Speicher(args.db, nur_lesen=True)
    try:
        cloud_stufen = einstufung.cloud_stufen(speicher, stufen)
        einbetter = _einbetter_zum_index(speicher)
    except einstufung.EinstufungsFehler as fehler:
        print(fehler, file=sys.stderr)
        return 2
    finally:
        speicher.schliessen()
    # Was an Claude geht, wird protokolliert. Beim lokalen Modell verlässt nichts den Rechner.
    protokoll = Protokoll(standardpfad(args.db) if modell.ort != "lokal" else None)
    auskunft = Auskunft(args.db, rechte=OrdnerFreigabe(getattr(args, "ordner", None) or None),
                        protokoll=protokoll, einbetter=einbetter)
    try:
        if modell.ort != "lokal":
            print(f"ACHTUNG, Cloud aktiv: Frage und Fundstellen gehen an die Anthropic-API "
                  f"(Modell {modell.name}). Protokoll: {protokoll.pfad}", file=sys.stderr, flush=True)
        if args.befehl == "assistent-auswerten":
            return _assistent_auswerten(args, auskunft, modell, cloud_stufen)
        antwort = auskunft.frage(angemeldeter_benutzer(), args.frage, modell, cloud_stufen=cloud_stufen)
    except (SprachmodellFehler, ValueError) as fehler:
        print(fehler, file=sys.stderr)
        return 1
    finally:
        auskunft.schliessen()
    print(json.dumps(assistent.als_dict(antwort), ensure_ascii=False, indent=2) if args.json
          else assistent.als_text(antwort))
    return 0 if antwort.gefunden else 1


def _assistent_auswerten(args, auskunft, modell, cloud_stufen) -> int:
    from . import auswertung_assistent
    from .auswertung import lies_fragen
    from .rechte import angemeldeter_benutzer

    fragen = [f for f in lies_fragen(Path(args.fragen)) if not args.art or f.art == args.art]
    fragen = fragen[max(0, args.versatz):: max(1, args.jede)]
    if not fragen:
        print(f"Keine Fragen in {args.fragen}.", file=sys.stderr)
        return 2

    def fortschritt(nummer, m):
        print(f"[{nummer}/{len(fragen)}] {m.sekunden:.0f} s, "
              f"{'Fehler' if m.fehler else 'richtig belegt' if m.richtig_belegt else 'anders'}: "
              f"{m.frage.frage}", file=sys.stderr, flush=True)

    messungen = auswertung_assistent.werte_aus(auskunft, angemeldeter_benutzer(), fragen, modell,
                                               cloud_stufen=cloud_stufen, fortschritt=fortschritt)
    text = auswertung_assistent.bericht_text(messungen, modell, kennzeichnung=args.kennzeichnung,
                                             umgebung=args.umgebung)
    print(text)
    if args.bericht:
        Path(args.bericht).parent.mkdir(parents=True, exist_ok=True)
        Path(args.bericht).write_text(text, encoding="utf-8")
    return 0


FREIGABE_FEHLT = """\
Die Claude-Anbindung ist ausgeschaltet.

Mit ihr kann Claude in den indexierten Dokumenten suchen und lesen. Alles, was Claude dabei
als Treffer oder Dokumenttext bekommt, wird an Anthropic übertragen und verlässt den Rechner.
docnode selbst baut weiterhin keine Verbindung nach außen auf.

Einschalten: docnode mcp --an-claude-freigeben
Einschränken auf einzelne Ordner: zusätzlich --ordner KENNUNG
Anleitung: docs/claude_anbindung.md"""


def _mcp(args) -> int:
    """Startet den MCP-Server auf Standardein- und -ausgabe. Meldungen gehen nach stderr,
    weil auf der Standardausgabe nur das Protokoll stehen darf."""
    if not args.an_claude_freigeben:
        print(FREIGABE_FEHLT, file=sys.stderr)
        return 2
    try:
        import mcp  # noqa: F401
    except ImportError:
        print('Für die Claude-Anbindung fehlt die Bibliothek mcp. '
              'Installieren mit: uv pip install -e ".[claude]"', file=sys.stderr)
        return 2
    from .auskunft import Auskunft
    from .mcp_server import erzeuge_server
    from .protokoll import Protokoll, standardpfad
    from .rechte import OrdnerFreigabe, angemeldeter_benutzer

    if not Path(args.db).is_file():
        print(f"Index {args.db} nicht gefunden. Zuerst `docnode dienst` oder "
              "`docnode indexieren` ausführen.", file=sys.stderr)
        return 2
    protokoll = Protokoll(args.protokoll or standardpfad(args.db))
    regel = OrdnerFreigabe(args.ordner or None)
    benutzer = angemeldeter_benutzer()
    rechte_speicher = None
    if args.als_benutzer and not args.windows_rechte:
        print("--als-benutzer gilt nur zusammen mit --windows-rechte.", file=sys.stderr)
        return 2
    if args.windows_rechte:
        from .rechte import AclPruefung, AlleRegeln, verzeichnis_benutzer
        from .speicher import Speicher

        rechte_speicher = Speicher(args.db, nur_lesen=True, mehrere_threads=True)
        benutzer = verzeichnis_benutzer(rechte_speicher, args.als_benutzer or benutzer.name)
        if not benutzer.sid:
            print(f"docnode: Das Konto {benutzer.name} steht nicht im Index oder ist gesperrt. "
                  "Es bekommt keine Treffer.", file=sys.stderr)
        regel = AlleRegeln(regel, AclPruefung(rechte_speicher))
    auskunft = Auskunft(args.db, rechte=regel, protokoll=protokoll)
    unbekannt = sorted(set(args.ordner) - set(auskunft.ordner_kennungen()))
    if unbekannt:
        print(f"Unbekannte Ordner: {', '.join(unbekannt)}. Im Index stehen: "
              f"{', '.join(auskunft.ordner_kennungen()) or 'keine Quellordner mit Kennung'}.",
              file=sys.stderr)
        auskunft.schliessen()
        return 2
    print(f"docnode: Claude-Anbindung aktiv für {benutzer.name}. Freigegeben: "
          f"{', '.join(args.ordner) if args.ordner else 'alle Ordner im Index'}"
          f"{', gefiltert nach Windows-Rechten' if args.windows_rechte else ''}. "
          f"Treffer und gelesene Texte gehen an Anthropic. Protokoll: {protokoll.pfad}",
          file=sys.stderr, flush=True)
    auskunft.starten()
    try:
        erzeuge_server(auskunft, lambda: benutzer).run("stdio")
    except KeyboardInterrupt:
        pass
    finally:
        auskunft.schliessen()
        if rechte_speicher is not None:
            rechte_speicher.schliessen()
    return 0


def _rechte_abgleich(args) -> int:
    """Liest Rechte und Konten über den Hilfsprozess und schreibt sie in den Index."""
    import time

    from . import rechteabgleich
    from .speicher import Speicher

    if not Path(args.db).is_file():
        print(f"Index {args.db} nicht gefunden. Zuerst `docnode dienst` oder "
              "`docnode indexieren` ausführen.", file=sys.stderr)
        return 2
    try:
        auftrag, kennwort_datei = rechteabgleich.lade_einstellungen(args.einstellungen)
        kennwort = rechteabgleich.lies_kennwort(kennwort_datei)
    except rechteabgleich.EinstellungsFehler as fehler:
        print(str(fehler), file=sys.stderr)
        return 2
    speicher = Speicher(args.db)
    try:
        while True:
            ergebnis = rechteabgleich.gleiche_ab(speicher, auftrag, kennwort)
            for kennung, z in ergebnis.freigaben.items():
                print(f"{kennung}: {z['pfade']} Pfade in {z['sekunden']:.1f} s, {z['geaendert']} geändert, "
                      f"{z['entfernt']} entfernt, {z['nicht_lesbar']} nicht lesbar, "
                      f"{z['verschiedene']} verschiedene Zugriffslisten. Freigaberechte: {z['freigaberechte']}")
            if auftrag.verzeichnis:
                print(f"Konten: {ergebnis.konten} gelesen, davon {ergebnis.konten_gesperrt} gesperrt, "
                      f"{ergebnis.konten_entfernt} nicht mehr im Verzeichnis")
            for meldung in ergebnis.fehler:
                print(f"Fehler: {meldung}", file=sys.stderr)
            if args.alle_minuten <= 0:
                return 0 if ergebnis.in_ordnung else 1
            sys.stdout.flush()
            time.sleep(args.alle_minuten * 60)
    except KeyboardInterrupt:
        return 0
    finally:
        speicher.schliessen()


def _dienst(args) -> int:
    """Startet den Dienst und blockiert, bis er mit Strg+C beendet wird."""
    import threading
    import webbrowser

    import uvicorn

    from .dienst import Dienst, QuellenFehler
    from .web import erzeuge_app

    try:
        modell, stufen = _sprachmodell(args)
    except SystemExit as ende:
        return int(ende.code or 2)
    try:
        dienst = Dienst(args.db, einbetter_name=args.einbetter, modellpfad=Path(args.modell),
                        mit_ocr=not args.ohne_ocr, abgleich_sekunden=args.abgleich_sekunden,
                        sprachmodell=modell, cloud_stufen=stufen)
    except ValueError as fehler:  # auch: unbekannte Stufe in --cloud-stufen
        print(fehler, file=sys.stderr)
        return 2
    if modell is not None:
        stand = dienst.assistent_stand()
        if modell.ort == "lokal":
            print(f"Assistent an: lokales Sprachmodell unter {modell.adresse}.", flush=True)
        else:
            print(f"ACHTUNG, Assistent mit Claude: Fragen und Fundstellen gehen an die Anthropic-API "
                  f"(Modell {modell.name}). Freigegebene Stufen: "
                  f"{', '.join(stand['cloud_stufen']) or 'keine'}.", flush=True)
    bekannt = {o.pfad for o in dienst.quellordner()}
    for ordner in args.ordner:
        pfad = Path(ordner).expanduser().resolve()
        if str(pfad) in bekannt:
            continue
        try:
            dienst.ordner_hinzufuegen(str(pfad))
        except QuellenFehler as fehler:
            print(fehler, file=sys.stderr)
            dienst.stoppen()
            return 2
    if args.firmenbetrieb:
        return _firmenbetrieb(args, dienst)
    dienst.starten()
    adresse = f"http://127.0.0.1:{args.port}"
    print(f"docnode läuft unter {adresse} (beenden mit Strg+C)", flush=True)
    if not args.kein_browser:
        zeitgeber = threading.Timer(1.0, webbrowser.open, args=(adresse,))
        zeitgeber.daemon = True
        zeitgeber.start()
    try:
        uvicorn.run(erzeuge_app(dienst, port=args.port), host="127.0.0.1", port=args.port,
                    log_level="warning")
    finally:
        dienst.stoppen()
    return 0


def _firmenbetrieb(args, dienst) -> int:
    """Dienst für das Firmennetz: Anmeldung, Rechte je Benutzer, Rechteabgleich im Hintergrund."""
    import ipaddress

    import uvicorn

    from . import rechteabgleich
    from .anmeldung import Zugang, pruefe_am_verzeichnis
    from .protokoll import Protokoll
    from .speicher import Speicher
    from .web import erzeuge_app

    try:
        auftrag, kennwort_datei = rechteabgleich.lade_einstellungen(args.firmenbetrieb)
        angaben = rechteabgleich.lade_serverangaben(args.firmenbetrieb)
        if auftrag.verzeichnis is None:
            raise rechteabgleich.EinstellungsFehler(
                "Für den Firmenbetrieb fehlt der Abschnitt [verzeichnis] (Anmeldung der Benutzer).")
        try:
            nur_lokal = ipaddress.ip_address(angaben.adresse).is_loopback
        except ValueError:
            nur_lokal = angaben.adresse == "localhost"
        if not nur_lokal and not angaben.tls_zertifikat and not angaben.ohne_tls:
            raise rechteabgleich.EinstellungsFehler(
                "Im Firmennetz gehen Kennwörter über die Leitung. Bitte tls_zertifikat und tls_schluessel "
                "angeben, oder ohne_tls = true setzen, wenn ein Proxy davor verschlüsselt.")
        kennwort = rechteabgleich.lies_kennwort(kennwort_datei) if angaben.abgleich_minuten > 0 else ""
    except rechteabgleich.EinstellungsFehler as fehler:
        print(str(fehler), file=sys.stderr)
        dienst.stoppen()
        return 2
    verzeichnis, domaene = auftrag.verzeichnis, auftrag.domaene
    db = Path(args.db)
    zugang = Zugang(
        Speicher(db, nur_lesen=True, mehrere_threads=True), angaben,
        lambda name, wort: pruefe_am_verzeichnis(verzeichnis, domaene, name, wort),
        dienst.merke_verzeichniskonto,
        protokoll=Protokoll(db.with_name(db.stem + ".protokoll.jsonl")))
    takt = rechteabgleich.Rechtetakt(db, auftrag, kennwort, angaben.abgleich_minuten)
    dienst.starten()
    takt.starten()
    sicher = bool(angaben.tls_zertifikat)
    print(f"docnode läuft im Firmenbetrieb unter {'https' if sicher else 'http'}://{angaben.adresse}:"
          f"{angaben.port} (beenden mit Strg+C). Rechteabgleich "
          + (f"alle {angaben.abgleich_minuten:g} Minuten." if angaben.abgleich_minuten > 0 else "aus."),
          flush=True)
    try:
        uvicorn.run(erzeuge_app(dienst, port=angaben.port, zugang=zugang, rechtetakt=takt),
                    host=angaben.adresse, port=angaben.port, log_level="warning",
                    ssl_certfile=angaben.tls_zertifikat, ssl_keyfile=angaben.tls_schluessel)
    finally:
        takt.stoppen()
        zugang.schliessen()
        dienst.stoppen()
    return 0


def _phase2(args, speicher) -> int:
    """Bericht, Einstufung, Stufen und Regeln. Liest und schreibt nur den Index."""
    import json

    from . import analyse, bericht, einstufung, klassifizierung, quellen
    from .pipeline import pruefe_trennung
    from .rechte import angemeldeter_benutzer

    if args.befehl == "klassifizierung":
        if args.laden:
            try:
                schema = klassifizierung.aus_dict(json.loads(Path(args.laden).read_text(encoding="utf-8")))
                klassifizierung.schreibe(speicher, schema)
            except (OSError, ValueError) as fehler:  # SchemaFehler ist ein ValueError
                print(f"Nicht übernommen: {fehler}", file=sys.stderr)
                return 2
        print(json.dumps(klassifizierung.als_dict(klassifizierung.lies(speicher)),
                         ensure_ascii=False, indent=2))
        return 0

    if args.befehl == "lenken":
        from . import lenkung

        freigabe = "erteilen" if args.freigeben else ("zuruecknehmen" if args.freigabe_zuruecknehmen else None)
        pruefdatum = "" if args.pruefdatum == "-" else args.pruefdatum
        try:
            n = lenkung.setze(speicher, angemeldeter_benutzer(), "ordner" if args.als_ordner else "datei",
                              [args.pfad], freigabe=freigabe, pruefdatum=pruefdatum, anmerkung=args.anmerkung)
        except lenkung.LenkungsFehler as fehler:
            print(fehler, file=sys.stderr)
            return 2
        print("Vermerkt." if n else "Nichts geändert, diese Angaben gelten schon.")
        return 0

    if args.befehl == "lenkung-import":
        from . import lenkung

        try:
            e = lenkung.importiere(speicher, angemeldeter_benutzer(), Path(args.datei), args.quelle,
                                   nur_pruefen=args.nur_pruefen)
        except lenkung.LenkungsFehler as fehler:
            print(fehler, file=sys.stderr)
            return 2
        wort = "würden übernommen" if args.nur_pruefen else "übernommen"
        print(f"{e['zeilen']} Zeilen gelesen. {e['einstufungen']} Stufen und {e['lenkungen']} Angaben zu "
              f"Freigabe oder Prüfdatum {wort}, {len(e['fehler'])} Zeilen mit Fehler.")
        if e["nicht_verwendete_spalten"]:
            print("Nicht verwendete Spalten: " + ", ".join(e["nicht_verwendete_spalten"]))
        for f in e["fehler"][:50]:
            print(f"  Zeile {f['zeile']}: {f['fehler']}", file=sys.stderr)
        return 1 if e["fehler"] else 0

    if args.befehl == "einstufen":
        schema = klassifizierung.lies(speicher)
        try:
            uebernehmen = args.stufe == "vorschlag"
            stufe = None if args.stufe in ("-", "vorschlag") else einstufung.finde_stufe(schema, args.stufe)
            n = einstufung.setze(speicher, angemeldeter_benutzer(),
                                 "ordner" if args.als_ordner else "datei", [args.pfad], stufe,
                                 vorschlag_uebernehmen=uebernehmen, anmerkung=args.anmerkung)
        except einstufung.EinstufungsFehler as fehler:
            print(fehler, file=sys.stderr)
            return 2
        print("Vermerkt." if n else "Nichts geändert, diese Einstufung gilt schon.")
        return 0

    analysiert = analyse.analysiere(speicher)
    if analysiert:
        print(f"{analysiert} Dateien analysiert.", file=sys.stderr)

    if args.befehl == "bericht-auswerten":
        from . import auswertung_bericht

        if not Path(args.erwartung).is_file():
            print(f"Erwartungsdatei {args.erwartung} nicht gefunden.", file=sys.stderr)
            return 2
        text = auswertung_bericht.bericht_text(
            speicher, auswertung_bericht.lies_erwartung(Path(args.erwartung)),
            kennzeichnung=args.kennzeichnung)
        print(text)
        if args.bericht:
            Path(args.bericht).parent.mkdir(parents=True, exist_ok=True)
            Path(args.bericht).write_text(text, encoding="utf-8")
        return 0

    kennungen = [o.kennung for o in quellen.lies(speicher)]
    if args.ordner and args.ordner not in kennungen:
        print(f"Unbekannter Ordner: {args.ordner}. Im Index stehen: "
              f"{', '.join(kennungen) or 'keine Quellordner mit Kennung'}.", file=sys.stderr)
        return 2
    format = args.format or (Path(args.ausgabe).suffix.lstrip(".").lower() if args.ausgabe else "md")
    if format not in bericht.FORMATE:
        print(f"Unbekanntes Format „{format}“. Möglich sind: {', '.join(bericht.FORMATE)}.", file=sys.stderr)
        return 2
    if format == "xlsx" and not args.ausgabe:
        print("Für XLSX bitte --ausgabe DATEI angeben.", file=sys.stderr)
        return 2
    if args.ausgabe:  # Regel: Im Quellordner wird nichts abgelegt.
        try:
            for ordner in quellen.lies(speicher):
                pruefe_trennung(Path(ordner.pfad), Path(args.ausgabe))
        except ValueError as fehler:
            print(fehler, file=sys.stderr)
            return 2
    inhalt, _, _ = bericht.exportiere(
        bericht.erstelle(speicher, args.ordner, kennzeichnung_daten=args.kennzeichnung), format)
    if args.ausgabe:
        Path(args.ausgabe).parent.mkdir(parents=True, exist_ok=True)
        Path(args.ausgabe).write_bytes(inhalt)
        print(f"Bericht liegt unter {args.ausgabe}")
    else:
        print(inhalt.decode("utf-8"))
    return 0


def _einbetter_zum_index(speicher):
    name = speicher.einbetter_name
    if name == "keiner":
        return None
    modellpfad = speicher.meta("modellpfad")
    return erzeuge_einbetter(name, Path(modellpfad) if modellpfad else None)


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)

    if args.befehl == "modell-laden":
        from .einbettung import lade_modell

        ziel = lade_modell(Path(args.ziel))
        print(f"Modell liegt unter {ziel}")
        return 0

    # Ab hier gilt: kein Netzwerkzugriff zur Laufzeit.
    netzsperre.sperren()
    from .speicher import Speicher

    if args.befehl == "dienst":
        return _dienst(args)

    if args.befehl == "mcp":
        return _mcp(args)
    if args.befehl in ("fragen", "assistent-auswerten"):
        return _fragen(args)
    if args.befehl == "rechte-abgleich":
        return _rechte_abgleich(args)

    if args.befehl == "indexieren":
        from .pipeline import indexiere, pruefe_trennung

        pruefe_trennung(Path(args.ordner), Path(args.db))
        if args.ocr_quelle == "claude" and not args.ohne_ocr:
            if not claude_installiert():
                print('Für --ocr-quelle claude fehlt die Bibliothek anthropic. '
                      'Installieren mit: uv pip install -e ".[cloud]"', file=sys.stderr)
                return 2
            print("ACHTUNG, Cloud-OCR aktiv: Seiten ohne Textschicht werden zur Texterkennung an die "
                  f"Anthropic-API gesendet (Modell {args.claude_modell}). Alles andere bleibt lokal.",
                  flush=True)
        einbetter = erzeuge_einbetter(args.einbetter, Path(args.modell))
        speicher = Speicher(
            args.db,
            einbetter_name=args.einbetter,
            dimension=einbetter.dimension if einbetter else 0,
            modellpfad=str(Path(args.modell).resolve()) if args.einbetter == "bge-m3" else None,
        )

        def fortschritt(nummer, info, stand):
            if not args.leise:
                print(f"[{nummer}] {info.rel_pfad}: {stand}", flush=True)

        b = indexiere(Path(args.ordner), speicher, einbetter,
                      mit_ocr=not args.ohne_ocr, ocr_jobs=args.ocr_jobs, ocr_quelle=args.ocr_quelle,
                      ocr_modell=args.claude_modell, fortschritt=fortschritt)
        print(
            f"\n{b.dateien_gesamt} Dateien: {b.dateien_neu} verarbeitet, "
            f"{b.dateien_unveraendert} unverändert, {b.dateien_entfernt} entfernt, "
            f"{b.dateien_fehler} mit Fehler.\n"
            f"{b.seiten} Seiten (davon {b.ocr_seiten} per OCR, Quelle {b.ocr_quelle}), {b.abschnitte} Abschnitte "
            f"in {b.gesamt_sekunden:.1f} s.\n"
            f"Seiten pro Minute: gesamt {b.seiten_pro_minute or '–'}, "
            f"OCR {b.ocr_seiten_pro_minute or '–'}, Einbettung {b.einbett_seiten_pro_minute or '–'}."
        )
        if b.nicht_unterstuetzt:
            print("Nicht unterstützte Dateien übersprungen: "
                  + ", ".join(f"{n}x {e}" for e, n in sorted(b.nicht_unterstuetzt.items())))
        return 0

    if not Path(args.db).exists():
        print(f"Index {args.db} nicht gefunden. Zuerst `docnode indexieren` ausführen.", file=sys.stderr)
        return 2
    speicher = Speicher(args.db)
    if args.befehl in ("bericht", "einstufen", "klassifizierung", "bericht-auswerten", "lenken",
                       "lenkung-import"):
        return _phase2(args, speicher)
    einbetter = _einbetter_zum_index(speicher)

    if args.befehl == "suchen":
        from .suche import ausschnitt, suche_dokumente

        treffer = suche_dokumente(speicher, einbetter, args.frage, k=args.k, modus=args.modus)
        if not treffer:
            print("Keine Treffer.")
            return 1
        for nummer, t in enumerate(treffer, start=1):
            woher = ", ".join(f"{n} Rang {r}" for n, r in sorted(t.quellen.items()))
            print(f"{nummer:2}. {t.rel_pfad}  (Seite {t.seite}; {woher})")
            print(f"    {ausschnitt(t.text, args.frage)}")
        return 0

    if args.befehl == "auswerten":
        from .auswertung import bericht_text, lies_fragen, werte_aus

        fragen = lies_fragen(Path(args.fragen))
        if not fragen:
            print(f"Keine Fragen in {args.fragen}.", file=sys.stderr)
            return 2
        ergebnisse = werte_aus(speicher, einbetter, fragen)
        text = bericht_text(speicher, fragen, ergebnisse, ziel_top5=args.ziel,
                            kennzeichnung=args.kennzeichnung)
        print(text)
        if args.bericht:
            Path(args.bericht).parent.mkdir(parents=True, exist_ok=True)
            Path(args.bericht).write_text(text, encoding="utf-8")
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(main())
