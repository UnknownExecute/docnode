"""Lesender Zugang zum Index für Abfragen von außen (Claude-Anbindung).

Die Auskunft öffnet einen bestehenden Index nur lesend. Sie fasst weder den Index
noch die Quellordner an und liefert ausschließlich Text, der schon im Index steht.
Jede Abfrage nennt einen `Benutzer`, läuft durch die `Rechtepruefung` und wird im
`Protokoll` vermerkt. Das Übertragungsprotokoll (MCP) steht getrennt in
`mcp_server.py`, damit dieselbe Auskunft später auch hinter einem Server mit
Anmeldung an der Domäne arbeiten kann.
"""

from __future__ import annotations

import threading
from datetime import datetime, timezone
from itertools import groupby
from pathlib import Path

from . import assistent, einstufung, quellen, vorschau
from .einbettung import Einbetter, erzeuge_einbetter
from .protokoll import Protokoll
from .rechte import OrdnerFreigabe, Rechtepruefung
from .speicher import Speicher
from .suche import MODI, suche, suche_dokumente
from .sprachmodell import Sprachmodell
from .typen import Antwort, Benutzer, Fundstelle

HOECHSTENS_TREFFER = 25
LESE_ZEICHEN = 12000  # so viel Text liefert `lies` höchstens auf einmal


class KeinZugriff(LookupError):
    """Die Datei steht nicht im Index oder ist für den Benutzer nicht freigegeben.
    Beides sieht von außen gleich aus, damit niemand erfährt, was es sonst noch gibt."""


class Auskunft:
    def __init__(
        self,
        db_pfad: Path | str,
        *,
        rechte: Rechtepruefung | None = None,
        protokoll: Protokoll | None = None,
        einbetter: Einbetter | None = None,
    ):
        """`einbetter` wird nur in Tests übergeben. Sonst lädt `starten()` das
        Modell, mit dem der Index gebaut wurde, im Hintergrund."""
        self._speicher = Speicher(db_pfad, nur_lesen=True, mehrere_threads=True)
        self._sperre = threading.RLock()  # ordnet Zugriffe auf Verbindung und Modell
        self._rechte: Rechtepruefung = rechte or OrdnerFreigabe()
        self._protokoll = protokoll or Protokoll(None)
        self._einbetter = einbetter
        self._lader: threading.Thread | None = None
        if self._speicher.einbetter_name == "keiner" or not self._speicher.dimension:
            self._modell_zustand = "aus"
        else:
            self._modell_zustand = "bereit" if einbetter is not None else "laedt"
        self._modell_meldung: str | None = None

    # --- Lebenslauf --------------------------------------------------------
    def starten(self) -> None:
        """Lädt das Modell im Hintergrund. Bis es bereit ist, läuft nur der Volltext."""
        if self._modell_zustand != "laedt" or self._lader is not None:
            return
        self._lader = threading.Thread(target=self._lade_modell, name="docnode-modell", daemon=True)
        self._lader.start()

    def _lade_modell(self) -> None:
        with self._sperre:
            name = self._speicher.einbetter_name
            modellpfad = self._speicher.meta("modellpfad")
        try:
            einbetter = erzeuge_einbetter(name, Path(modellpfad) if modellpfad else None)
            zustand, meldung = "bereit", None
        except Exception as fehler:  # Modell oder Modellpakete fehlen
            einbetter, zustand = None, "fehlt"
            meldung = f"Das Modell lässt sich nicht laden ({type(fehler).__name__}: {fehler})."
        with self._sperre:
            self._einbetter, self._modell_zustand, self._modell_meldung = einbetter, zustand, meldung

    def warte_auf_modell(self, zeitlimit: float = 120.0) -> bool:
        """Für Tests und Skripte: wartet, bis das Modell geladen ist oder fehlt."""
        if self._lader is not None:
            self._lader.join(timeout=zeitlimit)
        return self._modell_zustand != "laedt"

    def schliessen(self) -> None:
        with self._sperre:
            self._speicher.schliessen()

    # --- Rechte ------------------------------------------------------------
    def _darf(self, benutzer: Benutzer, rel_pfad: str) -> bool:
        return self._rechte.darf_lesen(benutzer, rel_pfad)

    def _eintrag_oder_fehler(self, benutzer: Benutzer, pfad: str, werkzeug: str):
        eintrag = self._speicher.datei_eintraege([pfad]).get(pfad) if pfad else None
        if eintrag is None or not self._darf(benutzer, pfad):
            self._protokoll.schreibe(benutzer, werkzeug, dateien=[pfad],
                                     abgelehnt="nicht im Index oder nicht freigegeben")
            raise KeinZugriff(
                f"„{pfad}“ steht nicht im Index oder ist nicht freigegeben. "
                "Pfade bitte unverändert aus den Suchtreffern übernehmen.")
        return eintrag

    # --- Suche -------------------------------------------------------------
    def suche(self, benutzer: Benutzer, frage: str, *, anzahl: int = 8, suchart: str = "hybrid",
              je_dokument: bool = True) -> dict:
        """Die besten Fundstellen, je Treffer mit dem ganzen Abschnittstext.

        `je_dokument=True` liefert je Dokument seine beste Stelle (die gemessene
        Dokumentsuche), sonst die besten Abschnitte, auch mehrere aus einer Datei."""
        frage = (frage or "").strip()
        if not frage:
            raise ValueError("Bitte eine Frage oder Suchbegriffe angeben.")
        if suchart not in MODI:
            raise ValueError(f"Unbekannte Suchart: {suchart}. Möglich sind {', '.join(MODI)}.")
        anzahl = max(1, min(int(anzahl), HOECHSTENS_TREFFER))
        with self._sperre:
            einbetter, modell = self._einbetter, self._modell_zustand
            hinweis = None
            if suchart != "volltext" and einbetter is None:
                hinweis = {
                    "laedt": "Das Modell lädt noch, gesucht wurde nur im Volltext. "
                             "In einer halben Minute noch einmal suchen.",
                    "fehlt": "Das Modell fehlt, gesucht wurde nur im Volltext.",
                    "aus": "Dieser Index hat keine Bedeutungssuche, gesucht wurde nur im Volltext.",
                }[modell]
            funktion = suche_dokumente if je_dokument else suche
            treffer = funktion(self._speicher, einbetter, frage, k=anzahl, modus=suchart,
                               erlaubt=lambda pfad: self._darf(benutzer, pfad))
            eintraege = self._speicher.datei_eintraege([t.rel_pfad for t in treffer])
        ergebnis = []
        for t in treffer:
            eintrag = eintraege.get(t.rel_pfad)
            art = vorschau.dateiart(t.rel_pfad)
            ergebnis.append({
                "pfad": t.rel_pfad,
                "name": t.rel_pfad.rsplit("/", 1)[-1],
                "seite": t.seite,
                "seitenwort": vorschau.seitenwort(art),
                "seiten": eintrag.seiten if eintrag else 0,
                "geaendert": _datum(eintrag.geaendert) if eintrag else None,
                "textquelle": eintrag.quelle if eintrag else "text",
                "text": t.text,
                "gefunden_ueber": t.quellen,
            })
        self._protokoll.schreibe(benutzer, "dokumente_suchen", frage=frage,
                                 dateien=[t["pfad"] for t in ergebnis],
                                 zeichen=sum(len(t["text"]) for t in ergebnis))
        return {"frage": frage, "suchart": suchart, "hinweis": hinweis, "treffer": ergebnis}

    # --- Assistent ---------------------------------------------------------
    def frage(self, benutzer: Benutzer, frage: str, modell: Sprachmodell, *,
              anzahl: int = assistent.ANZAHL_FUNDSTELLEN,
              cloud_stufen: tuple[str, ...] = ()) -> Antwort:
        """Beantwortet eine Frage mit dem Sprachmodell aus den besten Fundstellen, die
        der Benutzer lesen darf. Die Quellen der Antwort stammen aus dem Index.

        `cloud_stufen` sind die Kennungen der Stufen, deren Dokumente an ein Cloud-Modell
        gehen dürfen. Für ein lokales Modell spielen sie keine Rolle."""
        frage = (frage or "").strip()
        if not frage:
            raise ValueError("Bitte eine Frage eingeben.")
        anzahl = max(1, min(int(anzahl), HOECHSTENS_TREFFER))
        with self._sperre:
            einbetter = self._einbetter
            treffer = suche_dokumente(self._speicher, einbetter, frage, k=anzahl,
                                      erlaubt=lambda pfad: self._darf(benutzer, pfad))
        fundstellen = [
            Fundstelle(n, t.rel_pfad, t.seite, t.text, t.abschnitt_id,
                       vorschau.seitenwort(vorschau.dateiart(t.rel_pfad)))
            for n, t in enumerate(treffer, start=1)]

        def cloud_pfade(pfade: list[str]) -> set[str]:
            with self._sperre:
                return einstufung.fuer_cloud_frei(self._speicher, pfade, cloud_stufen)

        antwort = assistent.waehle_aus(frage, fundstellen, modell, cloud_pfade=cloud_pfade)
        try:
            assistent.frage_modell(antwort, modell)
        except Exception as fehler:
            assistent.protokolliere(self._protokoll, benutzer, antwort, fehler)
            raise
        assistent.protokolliere(self._protokoll, benutzer, antwort)
        return antwort

    # --- Lesen -------------------------------------------------------------
    def lies(self, benutzer: Benutzer, pfad: str, *, seite: int | None = None,
             ab_abschnitt: int = 0, max_zeichen: int = LESE_ZEICHEN) -> dict:
        """Text eines Dokuments aus dem Index, seitenweise und in Portionen.

        Ohne `seite` von vorn. Ist der Text länger als `max_zeichen`, nennt
        `weiter_ab_abschnitt`, wo der nächste Aufruf weiterliest."""
        with self._sperre:
            eintrag = self._eintrag_oder_fehler(benutzer, pfad, "dokument_lesen")
            abschnitte = self._speicher.abschnitte_der_datei(pfad, seite)
        abschnitte = [a for a in abschnitte if a.position >= ab_abschnitt]
        auswahl, summe, weiter = [], 0, None
        for abschnitt in abschnitte:
            if auswahl and summe + len(abschnitt.text) > max_zeichen:
                weiter = abschnitt.position
                break
            auswahl.append(abschnitt)
            summe += len(abschnitt.text)
        seiten = []
        for nummer, gruppe in groupby(auswahl, key=lambda a: a.seite):
            text, _ = vorschau.setze_zusammen(list(gruppe))
            seiten.append({"seite": nummer, "text": text})
        art = vorschau.dateiart(pfad)
        self._protokoll.schreibe(benutzer, "dokument_lesen", dateien=[pfad],
                                 zeichen=sum(len(s["text"]) for s in seiten))
        return {
            "pfad": pfad,
            "name": pfad.rsplit("/", 1)[-1],
            "seitenwort": vorschau.seitenwort(art),
            "seiten_gesamt": eintrag.seiten,
            "geaendert": _datum(eintrag.geaendert),
            "textquelle": eintrag.quelle,
            "seiten": seiten,
            "weiter_ab_abschnitt": weiter,
        }

    # --- Stand -------------------------------------------------------------
    def stand(self, benutzer: Benutzer) -> dict:
        """Was der Benutzer durchsuchen kann: Ordner mit Dateizahl, Stand des Modells."""
        with self._sperre:
            ordner = []
            for o in quellen.lies(self._speicher):
                # Gezählt wird nur, was der Benutzer lesen darf. Ein Ordner ohne eine
                # einzige lesbare Datei erscheint nur, wenn er als Ganzes freigegeben ist.
                sichtbar = [e for e in self._speicher.eintraege_im_bereich(o.kennung + "/")
                            if self._darf(benutzer, e.rel_pfad)]
                if not sichtbar and not self._darf(benutzer, o.kennung + "/x"):
                    continue
                ordner.append({"ordner": o.kennung, "dateien": len(sichtbar),
                               "nicht_lesbar": sum(e.fehler is not None for e in sichtbar)})
            if not ordner:  # Index von `docnode indexieren`: ein Ordner ohne Kennung
                pfade = [p for p in self._speicher.alle_dateien() if self._darf(benutzer, p)]
                if pfade:
                    ordner.append({"ordner": "", "dateien": len(pfade), "nicht_lesbar": 0})
            modell = {"zustand": self._modell_zustand, "meldung": self._modell_meldung}
            einbetter = self._speicher.einbetter_name
        self._protokoll.schreibe(benutzer, "index_stand")
        return {"benutzer": benutzer.name, "einbetter": einbetter, "modell": modell,
                "ordner": ordner}

    def ordner_kennungen(self) -> list[str]:
        with self._sperre:
            return [o.kennung for o in quellen.lies(self._speicher)]


def _datum(zeitstempel: float) -> str | None:
    if not zeitstempel:
        return None
    return datetime.fromtimestamp(zeitstempel, timezone.utc).strftime("%Y-%m-%d")
