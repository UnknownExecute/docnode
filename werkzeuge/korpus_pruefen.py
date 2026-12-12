#!/usr/bin/env python
"""Prüft die erzeugten Testbestände, die Fragendatei und die Erwartungsdatei.

Aufruf:
    python werkzeuge/korpus_pruefen.py [--ziel testdaten/korpus] [--fragen testdaten/fragen.csv]
                                       [--ziel-bericht testdaten/korpus_bericht]
                                       [--einstufung testdaten/einstufung.csv]
                                       [--ocr 8|alle|0] [--zweimal]

Prüfungen:
  1. Fragendatei: Kopfzeile, Anzahl, Arten, keine doppelten Fragen, jede
     erwartete Datei existiert, Verteilung auf Dateitypen, Dateiname nicht verraten.
  2. Gescannte PDFs haben keine Textschicht, Text-PDFs haben eine (pdftotext).
  3. OCR-Stichprobe mit tesseract (deu+eng): Anteil der Wörter des Quelltexts,
     die im OCR-Ergebnis wiedergefunden werden.
  4. Umschriebene Fragen: kein Inhaltswort (und nicht dessen erste fünf
     Buchstaben) kommt im Quelltext des Zieldokuments vor.
  5. Zweiter Bestand (korpus_bericht): Dateibestand, Größe, Textschicht der PDFs,
     OCR-Stichprobe der Scans und Fotos.
  6. Erwartungsdatei: Kopfzeile, jede vorhandene Datei beider Bestände genau
     einmal, nur erlaubte Werte, Duplikatgruppen mit mindestens zwei Dateien
     und einheitlicher Art; Dateien der Art ``gleich`` haben dieselbe SHA-256,
     alle anderen Dateien unterscheiden sich.
  7. Mit --zweimal: zweiter Lauf des Erzeugers in ein temporäres Verzeichnis,
     Vergleich aller Dateien beider Bestände, der Fragen und der Erwartungsdatei
     über SHA-256.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import os
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import korpus_erzeugen as erz  # noqa: E402
import korpus_inhalte as inhalte  # noqa: E402

WURZEL = Path(__file__).resolve().parent.parent

# Funktionswörter, die nicht als Inhaltswörter zählen (deutsch und englisch).
STOPP = set("""
aber alle allem allen aller alles also auch beim bereits dann damit dass dein deine dem denn dessen diese diesem diesen
dieser dieses doch dort durch eine einem einen einer eines etwas euch eure haben habe hast hatte hatten hier hoch
ihre ihrem ihren ihrer ihres immer jede jedem jeden jeder jedes jemand jemandem kann kannst können könnte lange laut
mehr mein meine meinem meinen meiner mich nach nicht nichts noch oder ohne sehr sein seine seinem seinen seiner seit
sich sind soll sollen sollte über unser unsere unserem unseren unserer unter viel viele vielen vom wann warum weil
welche welchem welchen welcher welches wenn werden wird wieder wieso wohin woher wollen wurde wurden zwischen muss
müssen musste mussten darf dürfen durfte gibt wird hätte wäre man mit von vor bei bis das der die den des ein und
what which when where does have will with from that this they their there much many under every been were would
should could about into than then them your more most some after before
""".split())
# Kleine Ausnahmeliste für unvermeidbare Allerweltswörter in umschriebenen Fragen (derzeit leer).
AUSNAHMEN: set[str] = set()

WORT_RE = re.compile(r"[a-zäöüßčćžšđ]+")


def inhaltswoerter(frage: str) -> list[str]:
    return [w for w in WORT_RE.findall(frage.lower()) if len(w) >= 4 and w not in STOPP and w not in AUSNAHMEN]


def sha(pfad: Path) -> str:
    return hashlib.sha256(pfad.read_bytes()).hexdigest()


def pdftotext(pfad: Path) -> str:
    return subprocess.run(["pdftotext", "-layout", str(pfad), "-"], capture_output=True, text=True, check=True).stdout


def ocr_bilder(dok: dict, pfad: Path, tmp: Path) -> list[Path]:
    """Liefert die Bilddateien eines Scans oder Fotos für tesseract."""
    if dok["art"] == "foto":
        return [pfad]
    from pypdf import PdfReader

    bilder = []
    for nr, seite in enumerate(PdfReader(str(pfad)).pages):
        ziel = tmp / f"{hashlib.md5(dok['pfad'].encode()).hexdigest()}_{nr}.jpg"
        ziel.write_bytes(seite.images[0].data)
        bilder.append(ziel)
    return bilder


def ocr_treffer(dok: dict, pfad: Path, tmp: Path) -> tuple[float, int]:
    text = ""
    for bild in ocr_bilder(dok, pfad, tmp):
        # OMP_THREAD_LIMIT=1: mehrere tesseract-Prozesse nebeneinander bremsen sich sonst
        # über OpenMP gegenseitig fast bis zum Stillstand aus.
        text += subprocess.run(["tesseract", str(bild), "stdout", "-l", "deu+eng"], capture_output=True, text=True,
                               env={**os.environ, "OMP_THREAD_LIMIT": "1"}, timeout=300).stdout + "\n"
    erkannt = set(WORT_RE.findall(text.lower()))
    soll = {w for w in WORT_RE.findall(erz.quelltext(dok).lower()) if len(w) >= 4}
    return (len(soll & erkannt) / max(1, len(soll)), len(text.strip()))


def dateien_in(ordner: Path) -> list[str]:
    return sorted(str(p.relative_to(ordner)).replace("\\", "/") for p in ordner.rglob("*") if p.is_file())


def pruefe_bericht_bestand(ziel: Path, ocr: str, fehler: list[str]) -> None:
    """Zweiter Bestand: Dateien, Größe, Textschicht, OCR der Scans und Fotos."""
    doks = {d["pfad"]: d for d in inhalte.DOKUMENTE_BERICHT}
    vorhanden = dateien_in(ziel)
    if set(vorhanden) != set(doks):
        fehler.append(f"Dateibestand korpus_bericht weicht ab: {sorted(set(vorhanden) ^ set(doks))[:5]}")
        return
    je_art: dict[str, int] = {}
    for d in doks.values():
        je_art[erz.wirkliche_art(d)] = je_art.get(erz.wirkliche_art(d), 0) + 1
    kopien = sum(1 for d in doks.values() if d["art"] == "kopie")
    groesse = sum((ziel / p).stat().st_size for p in vorhanden)
    print(f"Zweiter Bestand: {len(vorhanden)} Dateien  " + ", ".join(f"{k}={v}" for k, v in sorted(je_art.items()))
          + f"  (davon {kopien} bytegleiche Kopien), {groesse / 1e6:.2f} MB")
    if groesse > 6e6:
        fehler.append("korpus_bericht größer als 6 MB")
    if je_art.get("scan", 0) > 10:
        fehler.append("korpus_bericht enthält mehr als 10 Scans")
    for pfad, d in doks.items():
        art = erz.wirkliche_art(d)
        if art not in ("pdf", "scan"):
            continue
        zeichen = len(re.sub(r"\s", "", pdftotext(ziel / pfad)))
        if art == "scan" and zeichen > 5:
            fehler.append(f"Scan mit Textschicht ({zeichen} Zeichen): korpus_bericht/{pfad}")
        if art == "pdf" and zeichen < 300:
            fehler.append(f"Text-PDF ohne brauchbare Textschicht ({zeichen} Zeichen): korpus_bericht/{pfad}")
    bildhaft = [d for d in doks.values() if d["art"] in ("scan", "foto")]
    if ocr != "0" and bildhaft:
        with tempfile.TemporaryDirectory() as tmp, ThreadPoolExecutor(4) as pool:
            ergebnisse = list(pool.map(lambda d: ocr_treffer(d, ziel / d["pfad"], Path(tmp)), bildhaft))
        print(f"OCR im zweiten Bestand ({len(bildhaft)} Dateien), Anteil wiedererkannter Quellwörter:")
        for d, (quote, laenge) in sorted(zip(bildhaft, ergebnisse), key=lambda x: x[1][0]):
            print(f"   {quote:5.1%}  {d['art']:8s} {laenge:6d} Zeichen  {d['pfad']}")
            if laenge < 100 or quote < (0.60 if d["art"] == "foto" else 0.85):
                fehler.append(f"OCR zu schlecht ({quote:.0%}): korpus_bericht/{d['pfad']}")


def pruefe_einstufung(pfad: Path, ordner: dict[str, Path], fehler: list[str]) -> None:
    """Erwartungsdatei gegen die Dateien beider Bestände prüfen."""
    if not pfad.is_file():
        fehler.append(f"Erwartungsdatei fehlt: {pfad}")
        return
    with open(pfad, encoding="utf-8", newline="") as f:
        zeilen = list(csv.reader(f))
    if not zeilen or zeilen[0] != erz.EINSTUFUNG_KOPF:
        fehler.append(f"Erwartungsdatei: falsche Kopfzeile {zeilen[:1]}")
        return
    erwartet = {f"{name}/{p}": o / p for name, o in ordner.items() for p in dateien_in(o)}
    gesehen: dict[str, list[str]] = {}
    for nr, z in enumerate(zeilen[1:], 2):
        if len(z) != len(erz.EINSTUFUNG_KOPF):
            fehler.append(f"Erwartungsdatei Zeile {nr}: {len(z)} Spalten")
            continue
        datei, stufe, arten, gruppe, dart, _ = z
        if datei in gesehen:
            fehler.append(f"Erwartungsdatei: {datei} mehrfach")
        gesehen[datei] = z
        if datei not in erwartet:
            fehler.append(f"Erwartungsdatei: Datei gibt es nicht: {datei}")
        if stufe not in erz.STUFEN:
            fehler.append(f"Erwartungsdatei: unbekannte Stufe {stufe!r} bei {datei}")
        teile = [t for t in arten.split(";")] if arten else []
        if any(t not in erz.PERSONENDATEN for t in teile) or len(teile) != len(set(teile)):
            fehler.append(f"Erwartungsdatei: unerlaubte Personendaten {arten!r} bei {datei}")
        if bool(gruppe) != bool(dart) or (dart and dart not in erz.DUPLIKAT_ARTEN):
            fehler.append(f"Erwartungsdatei: Duplikatangabe unstimmig bei {datei}: {gruppe!r}/{dart!r}")
    for datei in sorted(set(erwartet) - set(gesehen)):
        fehler.append(f"Erwartungsdatei: Zeile fehlt für {datei}")

    gruppen: dict[str, list[str]] = {}
    for datei, z in gesehen.items():
        if z[3]:
            gruppen.setdefault(z[3], []).append(datei)
    summen = {datei: sha(p) for datei, p in erwartet.items()}
    gleich_gruppe: dict[str, str] = {}
    je_dart: dict[str, int] = {}
    for gruppe, dateien in sorted(gruppen.items()):
        arten = {gesehen[d][4] for d in dateien}
        if len(dateien) < 2:
            fehler.append(f"Duplikatgruppe {gruppe} hat nur eine Datei")
        if len(arten) != 1:
            fehler.append(f"Duplikatgruppe {gruppe} mit verschiedenen Arten: {sorted(arten)}")
            continue
        dart = arten.pop()
        je_dart[dart] = je_dart.get(dart, 0) + 1
        hashes = [summen.get(d) for d in dateien if d in summen]
        if dart == "gleich":
            if len(set(hashes)) != 1:
                fehler.append(f"Duplikatgruppe {gruppe} (gleich): SHA-256 weicht ab")
            for d in dateien:
                gleich_gruppe[d] = gruppe
        elif len(set(hashes)) != len(hashes):
            fehler.append(f"Duplikatgruppe {gruppe} ({dart}): enthält bytegleiche Dateien")
    # Bytegleiche Dateien außerhalb einer gemeinsamen Gruppe der Art "gleich" darf es nicht geben.
    nach_summe: dict[str, list[str]] = {}
    for datei, h in summen.items():
        nach_summe.setdefault(h, []).append(datei)
    for dateien in nach_summe.values():
        if len(dateien) > 1 and len({gleich_gruppe.get(d, "ohne:" + d) for d in dateien}) != 1:
            fehler.append(f"bytegleiche Dateien ohne gemeinsame Gruppe der Art gleich: {sorted(dateien)}")

    daten = [z for z in gesehen.values()]
    stufen = {s: sum(1 for z in daten if z[1] == s) for s in erz.STUFEN}
    arten = {a: sum(1 for z in daten if a in z[2].split(";")) for a in erz.PERSONENDATEN}
    print(f"Erwartungsdatei: {len(daten)} Zeilen für {len(erwartet)} Dateien")
    print("   Stufen: " + ", ".join(f"{k}={v}" for k, v in stufen.items()))
    print("   Personendaten: " + ", ".join(f"{k}={v}" for k, v in arten.items())
          + f", ohne={sum(1 for z in daten if not z[2])}")
    print(f"   Duplikatgruppen: {len(gruppen)} (" + ", ".join(f"{k}={je_dart.get(k, 0)}" for k in erz.DUPLIKAT_ARTEN)
          + f"), Dateien in Gruppen: {sum(len(v) for v in gruppen.values())}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--ziel", default=str(WURZEL / "testdaten" / "korpus"))
    ap.add_argument("--fragen", default=str(WURZEL / "testdaten" / "fragen.csv"))
    ap.add_argument("--ziel-bericht", default=str(WURZEL / "testdaten" / "korpus_bericht"))
    ap.add_argument("--einstufung", default=str(WURZEL / "testdaten" / "einstufung.csv"))
    ap.add_argument("--ocr", default="8", help="Anzahl der OCR-Stichproben, 'alle' oder 0")
    ap.add_argument("--zweimal", action="store_true", help="zweiten Erzeugerlauf vergleichen")
    a = ap.parse_args()
    ziel = Path(a.ziel)
    fehler: list[str] = []
    doks = {d["pfad"]: d for d in inhalte.DOKUMENTE}

    # --- Bestand ------------------------------------------------------------
    vorhanden = sorted(str(p.relative_to(ziel)).replace("\\", "/") for p in ziel.rglob("*") if p.is_file())
    if set(vorhanden) != set(doks):
        fehler.append(f"Dateibestand weicht ab: {sorted(set(vorhanden) ^ set(doks))[:5]}")
    je_art: dict[str, int] = {}
    for d in doks.values():
        je_art[d["art"]] = je_art.get(d["art"], 0) + 1
    groesse = sum((ziel / p).stat().st_size for p in vorhanden)
    print(f"Dateien: {len(vorhanden)}  " + ", ".join(f"{k}={v}" for k, v in sorted(je_art.items())))
    print(f"Gesamtgröße: {groesse / 1e6:.2f} MB")
    if groesse > 25e6:
        fehler.append("Korpus größer als 25 MB")

    # --- PDFs: Textschicht und Seiten ---------------------------------------
    from pypdf import PdfReader

    seiten_text = seiten_scan = 0
    for pfad, d in doks.items():
        if d["art"] not in ("pdf", "scan"):
            continue
        n = len(PdfReader(str(ziel / pfad)).pages)
        zeichen = len(re.sub(r"\s", "", pdftotext(ziel / pfad)))
        if d["art"] == "scan":
            seiten_scan += n
            if zeichen > 5:
                fehler.append(f"Scan mit Textschicht ({zeichen} Zeichen): {pfad}")
        else:
            seiten_text += n
            if zeichen < 300:
                fehler.append(f"Text-PDF ohne brauchbare Textschicht ({zeichen} Zeichen): {pfad}")
    fotos = je_art.get("foto", 0)
    print(f"PDF-Seiten: {seiten_text + seiten_scan} (Text-PDF {seiten_text}, Scan {seiten_scan}); dazu {fotos} Fotos; "
          f"Bildseiten für OCR insgesamt {seiten_scan + fotos}")
    mehrseitig = sum(1 for p, d in doks.items() if d["art"] in ("pdf", "scan") and len(PdfReader(str(ziel / p)).pages) > 1)
    print(f"mehrseitige PDFs: {mehrseitig}")

    # --- Fragen -------------------------------------------------------------
    with open(a.fragen, encoding="utf-8", newline="") as f:
        zeilen = list(csv.reader(f))
    if zeilen[0] != ["frage", "erwartete_datei", "art"]:
        fehler.append(f"falsche Kopfzeile: {zeilen[0]}")
    fragen = zeilen[1:]
    arten = [z[2] for z in fragen]
    print(f"Fragen: {len(fragen)}  wortgleich={arten.count('wortgleich')}  umschrieben={arten.count('umschrieben')}")
    if len(fragen) != 80 or arten.count("wortgleich") != 40 or arten.count("umschrieben") != 40:
        fehler.append("Anzahl oder Aufteilung der Fragen stimmt nicht")
    if len({z[0].strip().lower() for z in fragen}) != len(fragen):
        fehler.append("doppelte Fragen")
    ziel_typ = {"scan": 0, "foto": 0, "office": 0, "pdf": 0, "txt": 0}
    nn = 0
    for frage, datei, art in fragen:
        if datei not in doks or not (ziel / datei).is_file():
            fehler.append(f"erwartete Datei fehlt: {datei}")
            continue
        d = doks[datei]
        ziel_typ["office" if d["art"] in ("docx", "xlsx", "pptx") else d["art"]] += 1
        nn += bool(d.get("nn"))
        stamm = Path(datei).stem.lower()
        if stamm in frage.lower() or Path(datei).name.lower() in frage.lower():
            fehler.append(f"Frage verrät den Dateinamen: {frage!r}")
        text = erz.quelltext(d).lower()
        woerter = inhaltswoerter(frage)
        if art == "umschrieben":
            treffer = [w for w in woerter if w in text or w[:5] in text]
            if treffer:
                fehler.append(f"umschrieben, aber Wörter im Dokument {treffer}: {frage!r} -> {datei}")
        else:
            drin = [w for w in woerter if w in text]
            if len(drin) < max(1, round(0.6 * len(woerter))):
                fehler.append(f"wortgleich, aber nur {len(drin)}/{len(woerter)} Wörter im Dokument: {frage!r}")
    print(f"Fragenziele: Scan/Foto={ziel_typ['scan'] + ziel_typ['foto']} (Scan {ziel_typ['scan']}, Foto {ziel_typ['foto']}), "
          f"Office={ziel_typ['office']}, Text-PDF={ziel_typ['pdf']}, TXT={ziel_typ['txt']}; "
          f"auf nichtssagende Dateinamen: {nn}")
    if ziel_typ["scan"] + ziel_typ["foto"] < 25:
        fehler.append("weniger als 25 Fragen auf Scans/Fotos")
    if ziel_typ["office"] < 20:
        fehler.append("weniger als 20 Fragen auf Office-Dateien")
    if nn < 40:
        fehler.append("weniger als 40 Fragen auf nichtssagende Dateinamen")
    je_datei: dict[str, int] = {}
    for _, datei, _ in fragen:
        je_datei[datei] = je_datei.get(datei, 0) + 1
    print(f"Zieldokumente: {len(je_datei)} verschiedene, höchstens {max(je_datei.values())} Fragen je Dokument")

    # --- OCR-Stichprobe -----------------------------------------------------
    bildhaft = [d for d in doks.values() if d["art"] in ("scan", "foto")]
    if a.ocr != "0":
        if a.ocr == "alle":
            probe = bildhaft
        else:
            schlecht = [d for d in bildhaft if d.get("guete", "normal") != "normal"]
            rest = [d for d in bildhaft if d.get("guete", "normal") == "normal"]
            n = max(0, int(a.ocr) - len(schlecht))
            schritt = max(1, len(rest) // max(1, n))
            probe = schlecht + rest[::schritt][:n]
        with tempfile.TemporaryDirectory() as tmp, ThreadPoolExecutor(4) as pool:
            ergebnisse = list(pool.map(lambda d: ocr_treffer(d, ziel / d["pfad"], Path(tmp)), probe))
        print(f"OCR-Stichprobe ({len(probe)} Dateien), Anteil wiedererkannter Quellwörter (ab 4 Buchstaben):")
        for d, (quote, laenge) in sorted(zip(probe, ergebnisse), key=lambda x: x[1][0]):
            guete = d.get("guete", "normal") if d["art"] == "scan" else "foto"
            print(f"   {quote:5.1%}  {guete:8s} {laenge:6d} Zeichen  {d['pfad']}")
            if laenge < 100:
                fehler.append(f"OCR praktisch leer: {d['pfad']}")
            elif guete == "normal" and quote < 0.85:
                fehler.append(f"OCR bei normalem Scan zu schlecht ({quote:.0%}): {d['pfad']}")
            elif guete == "foto" and quote < 0.60:
                fehler.append(f"OCR bei Foto zu schlecht ({quote:.0%}): {d['pfad']}")

    # --- Zweiter Bestand und Erwartungsdatei ---------------------------------
    ziel_bericht = Path(a.ziel_bericht)
    pruefe_bericht_bestand(ziel_bericht, a.ocr, fehler)
    pruefe_einstufung(Path(a.einstufung), {erz.BESTAND_ALT: ziel, erz.BESTAND_BERICHT: ziel_bericht}, fehler)

    # --- Zweiter Lauf -------------------------------------------------------
    if a.zweimal:
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            subprocess.run([sys.executable, str(Path(__file__).with_name("korpus_erzeugen.py")), "--ziel", tmp + "/korpus",
                            "--fragen", tmp + "/fragen.csv", "--ziel-bericht", tmp + "/korpus_bericht",
                            "--einstufung", tmp + "/einstufung.csv"], check=True, capture_output=True)
            abweichend = []
            anzahl_alt = anzahl_neu = 0
            for name, ordner in (("korpus", ziel), ("korpus_bericht", ziel_bericht)):
                hier = dateien_in(ordner)
                anzahl_alt += len(hier)
                anzahl_neu += len(dateien_in(t / name))
                abweichend += [f"{name}/{p}" for p in hier
                               if not (t / name / p).is_file() or sha(t / name / p) != sha(ordner / p)]
            if sha(t / "fragen.csv") != sha(Path(a.fragen)):
                abweichend.append("fragen.csv")
            if not Path(a.einstufung).is_file() or sha(t / "einstufung.csv") != sha(Path(a.einstufung)):
                abweichend.append("einstufung.csv")
        print(f"Zweiter Lauf: {anzahl_neu} Dateien in beiden Beständen, {len(abweichend)} weichen ab (SHA-256)")
        if abweichend or anzahl_neu != anzahl_alt:
            fehler.append(f"zweiter Lauf weicht ab: {abweichend[:8]}")

    print()
    if fehler:
        print(f"{len(fehler)} FEHLER:")
        for f_ in fehler:
            print("  -", f_)
        return 1
    print("Alle Prüfungen bestanden.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
