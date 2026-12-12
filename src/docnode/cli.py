"""Kommandozeile: docnode modell-laden | indexieren | suchen | auswerten | dienst | mcp."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import netzsperre
from .einbettung import STANDARD_MODELLPFAD, erzeuge_einbetter
from .ocr import CLAUDE_MODELL, claude_installiert
from .ocr import QUELLEN as OCR_QUELLEN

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


def _dienst(args) -> int:
    """Startet den Dienst und blockiert, bis er mit Strg+C beendet wird."""
    import threading
    import webbrowser

    import uvicorn

    from .dienst import Dienst, QuellenFehler
    from .web import erzeuge_app

    try:
        dienst = Dienst(args.db, einbetter_name=args.einbetter, modellpfad=Path(args.modell),
                        mit_ocr=not args.ohne_ocr, abgleich_sekunden=args.abgleich_sekunden)
    except ValueError as fehler:
        print(fehler, file=sys.stderr)
        return 2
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
