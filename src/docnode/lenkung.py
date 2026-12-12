"""Lenkung der Dokumente: Freigabe und Prüfdatum je Datei oder Ordner.

Zusammen mit der bestätigten Stufe (Vertraulichkeit) sind das die drei Angaben,
die je Dokument geführt werden. Sie können in docnode eingetragen oder aus einer
anderen Quelle eingelesen werden, etwa aus dem Programm, in dem ein Betrieb seine
Dokumente schon lenkt. Dafür gibt es hier einen Import aus einer CSV-Datei. Eine
feste Anbindung an ein bestimmtes Programm gibt es nicht. Jede Angabe trägt ihre
Herkunft, und wie bei der Einstufung wird nur angefügt.
"""

from __future__ import annotations

import csv
import time
from datetime import date, datetime
from pathlib import Path

from . import einstufung, klassifizierung
from .speicher import Speicher
from .typen import Benutzer, Lenkung

HOECHSTENS = 5000
FREIGABE = ("erteilen", "zuruecknehmen")


class LenkungsFehler(ValueError):
    """Die Angabe geht so nicht. Der Text ist für Menschen."""


def lies_datum(angabe: str) -> str:
    """Datum als JJJJ-MM-TT. Nimmt auch TT.MM.JJJJ. Wirft LenkungsFehler."""
    text = angabe.strip()
    for muster in ("%Y-%m-%d", "%d.%m.%Y"):
        try:
            return datetime.strptime(text, muster).date().isoformat()
        except ValueError:
            continue
    raise LenkungsFehler(f"„{angabe}“ ist kein Datum. Erwartet wird JJJJ-MM-TT oder TT.MM.JJJJ.")


def bekannte_ziele(speicher: Speicher) -> tuple[dict[str, str], set[str]]:
    """(Dateien mit ihrer Prüfsumme, Ordner) im Index."""
    dateien = {e.rel_pfad: e.sha256 for e in speicher.inventar()}
    ordner: set[str] = set()
    for pfad in dateien:
        teile = pfad.split("/")[:-1]
        ordner.update("/".join(teile[:n]) for n in range(1, len(teile) + 1))
    return dateien, ordner


def setze(
    speicher: Speicher,
    benutzer: Benutzer,
    ziel: str,
    pfade: list[str],
    *,
    freigabe: str | None = None,
    pruefdatum: str | None = None,
    anmerkung: str = "",
    herkunft: str = "docnode",
    freigegeben_von: str | None = None,
    freigegeben_am: float | None = None,
    jetzt: float | None = None,
) -> int:
    """Trägt Freigabe und Prüfdatum ein.

    `freigabe`: "erteilen" (durch `benutzer`, jetzt; beim Einlesen aus einer
    anderen Quelle mit `freigegeben_von` und `freigegeben_am`), "zuruecknehmen"
    oder None für unverändert. `pruefdatum`: ein Datum, "" zum Löschen oder None
    für unverändert. Entweder alle Ziele sind gültig, oder es wird nichts
    geschrieben. Liefert die Zahl der geschriebenen Zeilen."""
    if ziel not in ("datei", "ordner"):
        raise LenkungsFehler("Das Ziel muss „datei“ oder „ordner“ sein.")
    if freigabe is not None and freigabe not in FREIGABE:
        raise LenkungsFehler("Die Freigabe wird mit „erteilen“ oder „zuruecknehmen“ geändert.")
    if freigabe is None and pruefdatum is None:
        raise LenkungsFehler("Bitte eine Freigabe oder ein Prüfdatum angeben.")
    pfade = list(dict.fromkeys(p.strip().strip("/") if ziel == "ordner" else p.strip() for p in pfade))
    if not pfade or not all(pfade):
        raise LenkungsFehler("Bitte mindestens eine Datei oder einen Ordner nennen.")
    if len(pfade) > HOECHSTENS:
        raise LenkungsFehler(f"Höchstens {HOECHSTENS} Ziele auf einmal.")
    datum = lies_datum(pruefdatum) if pruefdatum else pruefdatum
    dateien, ordner = bekannte_ziele(speicher)
    bekannt = dateien if ziel == "datei" else ordner
    fremd = [p for p in pfade if p not in bekannt]
    if fremd:
        wort = "Diese Datei steht" if ziel == "datei" else "Diesen Ordner gibt es"
        raise LenkungsFehler(f"{wort} nicht im Index: {fremd[0]}")
    gueltig = {(l.ziel, l.pfad): l for l in speicher.lenkungen()}

    def vom_ordner(pfad: str) -> Lenkung | None:
        """Die Angabe des nächsten Ordners darüber, die ohne eigene Angabe gilt."""
        teile = pfad.split("/")[:-1]
        return next((gueltig[("ordner", "/".join(teile[:n]))] for n in range(len(teile), 0, -1)
                     if ("ordner", "/".join(teile[:n])) in gueltig), None)

    zeit = jetzt or time.time()
    anmerkung = " ".join(anmerkung.split())[:500]
    geschrieben = 0
    for pfad in pfade:
        alt = gueltig.get((ziel, pfad))
        # Ohne eigene Angabe ist der Ausgangspunkt, was vom Ordner darüber gilt. So bleibt
        # dessen Freigabe erhalten, wenn hier nur ein Prüfdatum dazukommt.
        geerbt = None if alt else vom_ordner(pfad)
        basis = alt or geerbt
        wer, wann = (basis.freigegeben_von, basis.freigegeben_am) if basis else (None, None)
        pruefsumme = alt.sha256 if alt else None
        if freigabe == "erteilen":
            wer, wann = freigegeben_von or benutzer.name, freigegeben_am or zeit
            if freigegeben_von and freigegeben_am is None and alt and alt.freigegeben_von == freigegeben_von:
                wann = alt.freigegeben_am  # eingelesen ohne Datum: das bekannte bleibt
            pruefsumme = dateien.get(pfad) if ziel == "datei" else None
        elif freigabe == "zuruecknehmen":
            wer = wann = pruefsumme = None
        neues_datum = (basis.pruefdatum if basis else None) if datum is None else (datum or None)
        if basis is None and wer is None and neues_datum is None:
            continue
        if geerbt and (geerbt.freigegeben_von, geerbt.pruefdatum) == (wer, neues_datum) and freigabe != "erteilen":
            continue  # es gilt schon vom Ordner
        if alt and (alt.freigegeben_von, alt.freigegeben_am, alt.pruefdatum, alt.herkunft) == \
                (wer, wann, neues_datum, herkunft):
            continue  # nichts zu ändern (wichtig beim wiederholten Einlesen)
        speicher.schreibe_lenkung(Lenkung(
            ziel=ziel, pfad=pfad, freigegeben_von=wer, freigegeben_am=wann, pruefdatum=neues_datum,
            von=benutzer.name, am=zeit, sha256=pruefsumme, herkunft=herkunft, anmerkung=anmerkung))
        geschrieben += 1
    return geschrieben


# --- Einlesen aus einer anderen Quelle -------------------------------------------
SPALTEN = ("pfad", "ziel", "vertraulichkeit", "freigegeben_von", "freigegeben_am", "pruefdatum")


def importiere(speicher: Speicher, benutzer: Benutzer, datei: Path, quelle: str, *,
               nur_pruefen: bool = False, jetzt: float | None = None) -> dict:
    """Liest Vertraulichkeit, Freigabe und Prüfdatum aus einer CSV-Datei.

    Spalten (Kopfzeile, Komma oder Strichpunkt): `pfad` (Indexpfad, Pflicht), `ziel`
    (`datei` oder `ordner`, sonst wird es am Pfad erkannt), `vertraulichkeit` (Name
    oder Kennung einer Stufe), `freigegeben_von`, `freigegeben_am`, `pruefdatum`.
    Leere Felder ändern nichts. Zeilen mit einem Fehler werden übersprungen und
    gemeldet, die übrigen übernommen. Wiederholtes Einlesen derselben Datei
    schreibt nichts Neues. `quelle` steht danach als Herkunft an jeder Angabe."""
    quelle = " ".join(quelle.split())
    if not quelle or quelle.casefold() == "docnode":
        raise LenkungsFehler("Bitte den Namen der Quelle angeben (nicht „docnode“).")
    try:
        text = Path(datei).read_text(encoding="utf-8-sig")
    except (OSError, UnicodeDecodeError) as fehler:
        raise LenkungsFehler(f"Die Datei {datei} lässt sich nicht lesen ({type(fehler).__name__}).") from fehler
    kopf = text.split("\n", 1)[0]
    leser = csv.DictReader(text.splitlines(), delimiter=";" if kopf.count(";") > kopf.count(",") else ",")
    namen = {(n or "").strip().casefold(): n for n in (leser.fieldnames or [])}
    if "pfad" not in namen:
        raise LenkungsFehler("Die Datei braucht eine Kopfzeile mit der Spalte „pfad“.")
    unbekannte = sorted(n for n in namen if n and n not in SPALTEN)
    schema = klassifizierung.lies(speicher)
    dateien, ordner = bekannte_ziele(speicher)
    zeit = jetzt or time.time()
    ergebnis = {"zeilen": 0, "einstufungen": 0, "lenkungen": 0, "fehler": [],
                "nicht_verwendete_spalten": unbekannte}
    for nummer, roh in enumerate(leser, start=2):
        zeile = {k: (roh.get(n) or "").strip() for k, n in namen.items() if k in SPALTEN}
        if not any(zeile.values()):
            continue
        ergebnis["zeilen"] += 1
        try:
            pfad = zeile["pfad"].replace("\\", "/").strip("/")
            ziel = zeile.get("ziel", "").casefold() or ("datei" if pfad in dateien else "ordner")
            if ziel not in ("datei", "ordner") or pfad not in (dateien if ziel == "datei" else ordner):
                raise LenkungsFehler(f"„{zeile['pfad']}“ steht nicht im Index.")
            stufe = einstufung.finde_stufe(schema, zeile["vertraulichkeit"]) if zeile.get("vertraulichkeit") else None
            am = zeile.get("freigegeben_am", "")
            wann = datetime.combine(date.fromisoformat(lies_datum(am)), datetime.min.time()).timestamp() if am else None
            wer = zeile.get("freigegeben_von") or (quelle if am else None)
            pruefdatum = lies_datum(zeile["pruefdatum"]) if zeile.get("pruefdatum") else None
            if nur_pruefen:
                ergebnis["einstufungen"] += stufe is not None
                ergebnis["lenkungen"] += bool(wer or pruefdatum)
                continue
            if stufe is not None:
                ergebnis["einstufungen"] += einstufung.setze(
                    speicher, benutzer, ziel, [pfad], stufe, herkunft=quelle, jetzt=zeit)
            if wer or pruefdatum:
                ergebnis["lenkungen"] += setze(
                    speicher, benutzer, ziel, [pfad], freigabe="erteilen" if wer else None,
                    pruefdatum=pruefdatum, herkunft=quelle, freigegeben_von=wer,
                    freigegeben_am=wann, jetzt=zeit)
        except ValueError as fehler:  # LenkungsFehler und EinstufungsFehler
            ergebnis["fehler"].append({"zeile": nummer, "fehler": str(fehler)})
    return ergebnis
