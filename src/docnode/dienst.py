"""Der Dienst hinter der Oberfläche, ohne HTTP.

Er hält den Index, die Liste der Quellordner und einen Arbeiter-Thread, der die
Ordner im Hintergrund abgleicht: beim Start, nach dem Hinzufügen, wenn die
Dateiüberwachung etwas meldet, regelmäßig und auf Wunsch. Suchanfragen laufen
währenddessen weiter. Quellordner werden nur gelesen.
"""

from __future__ import annotations

import os
import threading
import time
from collections.abc import Callable
from pathlib import Path

import numpy as np

from . import __version__, abgleich, analyse, assistent, bericht, einstufung, klassifizierung, lenkung, ocr, personendaten, quellen, vorschau
from .einbettung import STANDARD_MODELLPFAD, BgeM3Einbetter, Einbetter, HashEinbetter, erzeuge_einbetter
from .pipeline import indexiere
from .quellen import QuellenFehler
from .rechte import angemeldeter_benutzer
from .speicher import Bereich, Speicher
from .protokoll import Protokoll, standardpfad
from .sprachmodell import Sprachmodell
from .suche import MODI, suche_dokumente
from .typen import Benutzer, Fundstelle, Quellordner
from .waechter import Waechter

STAPEL = 8


class AssistentAus(RuntimeError):
    """Der Assistent ist nicht eingeschaltet."""


class AssistentBeschaeftigt(RuntimeError):
    """Das Sprachmodell arbeitet noch an anderen Fragen."""


class OrdnerInArbeit(RuntimeError):
    """Der Ordner wird gerade indexiert und kann jetzt nicht entfernt werden."""


class _Abbruch(Exception):
    """Beendet einen laufenden Indexlauf, wenn der Dienst stoppt."""


class EinbetterTor:
    """Teilt ein Einbettungsmodell zwischen Indexierung und Suche.

    Das Modell verträgt keine gleichzeitigen Aufrufe aus zwei Threads. Die
    Indexierung bettet deshalb in kleinen Stapeln ein und lässt zwischen zwei
    Stapeln wartende Suchanfragen vor.
    """

    def __init__(self, einbetter: Einbetter, stapel: int = STAPEL):
        self._einbetter = einbetter
        self._stapel = stapel
        self._sperre = threading.Lock()
        self._zaehler = threading.Lock()
        self._wartende_suchen = 0
        self.name = einbetter.name
        self.dimension = einbetter.dimension

    def einbetten(self, texte: list[str]) -> np.ndarray:
        """Für die Indexierung: stapelweise, Suchanfragen haben Vorrang."""
        if not texte:
            return np.zeros((0, self.dimension), dtype=np.float32)
        teile = []
        for start in range(0, len(texte), self._stapel):
            while self._wartende_suchen:
                time.sleep(0.005)
            with self._sperre:
                teile.append(self._einbetter.einbetten(texte[start : start + self._stapel]))
        return np.concatenate(teile)

    def einbetten_vorrangig(self, texte: list[str]) -> np.ndarray:
        """Für die Suche: kommt nach dem gerade laufenden Stapel an die Reihe."""
        with self._zaehler:
            self._wartende_suchen += 1
        try:
            with self._sperre:
                return self._einbetter.einbetten(texte)
        finally:
            with self._zaehler:
                self._wartende_suchen -= 1


class _FesterVektor:
    """Reicht einen schon berechneten Fragevektor an die Suche durch, damit das
    Einbetten nicht unter der Datenbanksperre läuft."""

    def __init__(self, vektor: np.ndarray):
        self._vektor = vektor

    def einbetten(self, texte: list[str]) -> np.ndarray:
        return self._vektor


_DIMENSIONEN = {"bge-m3": BgeM3Einbetter.dimension, "hash": HashEinbetter().dimension, "keiner": 0}


class Dienst:
    def __init__(
        self,
        db_pfad: Path | str,
        *,
        einbetter_name: str = "bge-m3",
        modellpfad: Path | str = STANDARD_MODELLPFAD,
        mit_ocr: bool = True,
        abgleich_sekunden: float = 300.0,
        ueberwachung: bool = True,
        entprellen: float = 2.0,
        sprachmodell: Sprachmodell | None = None,
        cloud_stufen: tuple[str, ...] | list[str] = (),
    ):
        """`sprachmodell` schaltet den Assistenten ein (Standard: aus). `cloud_stufen` nennt
        die Stufen (Name oder Kennung), deren Dokumente an ein Cloud-Modell gehen dürfen."""
        if einbetter_name not in _DIMENSIONEN:
            raise ValueError(f"Unbekannter Einbetter: {einbetter_name}")
        self.db_pfad = str(db_pfad)
        self.einbetter_name = einbetter_name
        self.modellpfad = Path(modellpfad)
        self.mit_ocr = mit_ocr
        self.abgleich_sekunden = abgleich_sekunden
        self._ueberwachung = ueberwachung

        # Verbindung für Anfragen: aus vielen Threads benutzt, immer unter dieser Sperre.
        self._db_sperre = threading.RLock()
        self._speicher = Speicher(
            self.db_pfad,
            einbetter_name=einbetter_name,
            dimension=_DIMENSIONEN[einbetter_name],
            modellpfad=str(self.modellpfad.resolve()) if einbetter_name == "bge-m3" else None,
            mehrere_threads=True,
        )

        # Assistent: standardmäßig aus. Ein lokales Modell rechnet eine Frage nach der anderen.
        self._sprachmodell = sprachmodell
        self._cloud_stufen = einstufung.cloud_stufen(self._speicher, list(cloud_stufen))
        self._assistent_plaetze = threading.BoundedSemaphore(
            1 if sprachmodell is None or sprachmodell.ort == "lokal" else 4)
        self.assistent_wartezeit = 120.0
        # Was an ein Cloud-Modell geht, steht immer in diesem Protokoll neben dem Index.
        self._cloud_protokoll = Protokoll(standardpfad(self.db_pfad))

        self._lage = threading.Condition()  # schützt alles Folgende
        self._modell_zustand = "aus" if einbetter_name == "keiner" else "laedt"
        self._modell_meldung: str | None = None
        self._tor: EinbetterTor | None = None
        self._wartend: list[str] = []
        self._arbeit = self._ruhe()
        self._letzte_meldung: str | None = None
        self._letzter_abgleich: dict[str, float] = {}
        self._letzter_stand: dict[str, dict] = {}
        self._nicht_erreichbar: set[str] = set()
        self._stopp = False
        self._gestartet = False
        self._arbeiter: threading.Thread | None = None
        self._lader: threading.Thread | None = None
        self._waechter = Waechter(self._melde_aenderung, entprellen=entprellen)

    # --- Lebenslauf --------------------------------------------------------
    @staticmethod
    def _ruhe() -> dict:
        return {"zustand": "ruht", "ordner": None, "datei": None, "erledigt": 0, "gesamt": 0}

    def starten(self) -> None:
        """Lädt das Modell im Hintergrund und stößt für jeden Ordner einen Abgleich an."""
        with self._lage:
            if self._gestartet:
                return
            self._gestartet = True
        if self.einbetter_name != "keiner":
            self._lader = threading.Thread(target=self._lade_modell, name="docnode-modell", daemon=True)
            self._lader.start()
        self._arbeiter = threading.Thread(target=self._arbeite, name="docnode-arbeiter", daemon=True)
        self._arbeiter.start()
        for ordner in self.quellordner():
            self._beobachte(ordner)
            self.abgleich_anstossen(ordner.kennung)

    def stoppen(self) -> None:
        with self._lage:
            self._stopp = True
            self._lage.notify_all()
        self._waechter.stoppe()
        if self._arbeiter is not None:
            self._arbeiter.join(timeout=60)
        with self._db_sperre:
            self._speicher.schliessen()

    def _lade_modell(self) -> None:
        try:
            einbetter = erzeuge_einbetter(self.einbetter_name, self.modellpfad)
            zustand, meldung, tor = "bereit", None, EinbetterTor(einbetter)
        except FileNotFoundError as fehler:
            zustand, meldung, tor = "fehlt", str(fehler), None
        except Exception as fehler:  # z. B. Modellpakete nicht installiert
            zustand, tor = "fehlt", None
            meldung = (f"Das Modell lässt sich nicht laden ({type(fehler).__name__}: {fehler}). "
                       'Sind die Pakete mit `pip install "docnode[modell]"` installiert?')
        with self._lage:
            self._modell_zustand, self._modell_meldung, self._tor = zustand, meldung, tor
            self._lage.notify_all()

    # --- Quellordner -------------------------------------------------------
    def quellordner(self) -> list[Quellordner]:
        with self._db_sperre:
            return quellen.lies(self._speicher)

    def _beobachte(self, ordner: Quellordner) -> None:
        if self._ueberwachung and Path(ordner.pfad).is_dir():
            self._waechter.beobachte(ordner.kennung, Path(ordner.pfad))

    def ordner_hinzufuegen(self, pfad: str) -> dict:
        """Nimmt einen Ordner auf und stößt den ersten Abgleich an. Wirft QuellenFehler."""
        with self._db_sperre:
            neu = quellen.fuege_hinzu(self._speicher, pfad, self.modellpfad)
        self._beobachte(neu)
        self.abgleich_anstossen(neu.kennung)
        return self._ordner_eintrag(neu)

    def ordner_entfernen(self, kennung: str) -> None:
        """Entfernt den Ordner samt seinen Dateien aus dem Index. Wirft KeyError,
        wenn es ihn nicht gibt, und OrdnerInArbeit, solange er indexiert wird."""
        with self._lage:
            if self._arbeit["ordner"] == kennung:
                raise OrdnerInArbeit(
                    "Der Ordner wird gerade indexiert. Bitte warten, bis der Lauf fertig ist.")
            with self._db_sperre:
                quellen.entferne(self._speicher, kennung)
            self._wartend = [k for k in self._wartend if k != kennung]
            self._letzter_abgleich.pop(kennung, None)
            self._letzter_stand.pop(kennung, None)
            self._nicht_erreichbar.discard(kennung)
        self._waechter.beende(kennung)

    def _melde_aenderung(self, kennung: str) -> None:
        """Rückruf der Dateiüberwachung."""
        try:
            self.abgleich_anstossen(kennung)
        except Exception:  # Ordner inzwischen entfernt oder Dienst beendet
            pass

    def abgleich_anstossen(self, kennung: str | None = None) -> None:
        """Reiht einen Abgleich ein, für einen Ordner oder für alle. Wirft KeyError
        bei unbekannter Kennung."""
        bekannt = [o.kennung for o in self.quellordner()]
        if kennung is not None and kennung not in bekannt:
            raise KeyError(kennung)
        with self._lage:
            for k in bekannt if kennung is None else [kennung]:
                if k not in self._wartend:
                    self._wartend.append(k)
            self._lage.notify_all()

    def _ordner_eintrag(self, ordner: Quellordner) -> dict:
        with self._db_sperre:
            dateien, fehler = self._speicher.zaehle_bereich(ordner.kennung + "/")
        with self._lage:
            return {
                "kennung": ordner.kennung,
                "pfad": ordner.pfad,
                "vorhanden": Path(ordner.pfad).is_dir() and ordner.kennung not in self._nicht_erreichbar,
                "dateien": dateien,
                "fehler": fehler,
                "letzter_abgleich": self._letzter_abgleich.get(ordner.kennung),
                "ueberwacht": self._waechter.ueberwacht(ordner.kennung),
                "wartet": ordner.kennung in self._wartend,
            }

    def ordner_liste(self) -> list[dict]:
        return [self._ordner_eintrag(o) for o in self.quellordner()]

    # --- Arbeiter ----------------------------------------------------------
    def _arbeite(self) -> None:
        speicher = Speicher(self.db_pfad)  # eigene Verbindung dieses Threads
        naechster_lauf = time.monotonic() + self.abgleich_sekunden
        try:
            while True:
                with self._lage:
                    while not self._stopp and (not self._wartend or self._modell_zustand == "laedt"):
                        rest = naechster_lauf - time.monotonic()
                        if rest <= 0:
                            break
                        self._lage.wait(timeout=min(rest, 5.0))
                    if self._stopp:
                        return
                    if time.monotonic() >= naechster_lauf:
                        naechster_lauf = time.monotonic() + self.abgleich_sekunden
                        faellig = True
                    else:
                        faellig = False
                    if self._modell_zustand == "laedt":
                        continue
                if faellig:
                    self.abgleich_anstossen()
                with self._lage:
                    if not self._wartend:
                        continue
                    kennung = self._wartend.pop(0)
                    self._arbeit = dict(self._ruhe(), zustand="prueft", ordner=kennung)
                try:
                    self._gleiche_ab(speicher, kennung)
                except _Abbruch:
                    return
                except Exception as fehler:  # ein Ordner darf den Dienst nicht anhalten
                    with self._lage:
                        self._letzte_meldung = f"{kennung}: {type(fehler).__name__}: {fehler}"
                finally:
                    with self._lage:
                        self._arbeit = self._ruhe()
                        self._lage.notify_all()
        finally:
            speicher.schliessen()

    def _gleiche_ab(self, speicher: Speicher, kennung: str) -> None:
        ordner = next((o for o in quellen.lies(speicher) if o.kennung == kennung), None)
        if ordner is None:
            return
        pfad = Path(ordner.pfad)
        praefix = kennung + "/"
        eintraege = speicher.eintraege_im_bereich(praefix)
        # Ein nicht erreichbares Laufwerk darf den Index nicht leeren. Ein völlig
        # leerer Ordner bei gefülltem Index sieht genauso aus wie ein ausgehängtes Laufwerk.
        if not pfad.is_dir() or (eintraege and not _hat_inhalt(pfad)):
            with self._lage:
                self._nicht_erreichbar.add(kennung)
                self._letzte_meldung = (
                    f"{kennung}: Der Ordner {pfad} ist nicht erreichbar oder leer. "
                    "Der Index bleibt, bis der Ordner wieder da ist.")
            return
        self._beobachte(ordner)
        stand = abgleich.stand_im_ordner(pfad)
        befund = abgleich.vergleiche(stand, eintraege, praefix)
        with self._lage:
            self._nicht_erreichbar.discard(kennung)
            unveraendert_seit_lauf = self._letzter_stand.get(kennung) == stand
            modell, tor = self._modell_zustand, self._tor
        if befund.noetig and not unveraendert_seit_lauf:
            if modell == "fehlt":
                with self._lage:
                    self._letzte_meldung = (
                        f"{kennung}: Es wird nicht indexiert, solange das Modell fehlt. "
                        f"{self._modell_meldung or ''}".strip())
                return
            with self._lage:
                self._arbeit = dict(self._ruhe(), zustand="indexiert", ordner=kennung,
                                    gesamt=befund.dateien)

            def fortschritt(nummer, info, stand_text):
                with self._lage:
                    if self._stopp:
                        raise _Abbruch()
                    self._arbeit["erledigt"] = nummer
                    self._arbeit["datei"] = info.rel_pfad

            indexiere(pfad, Bereich(speicher, kennung), tor, mit_ocr=self.mit_ocr,
                      fortschritt=fortschritt)
            speicher.setze_dateistand(praefix, stand)
            with self._lage:
                self._letzter_stand[kennung] = stand
                self._letzte_meldung = None
        # Phase 2: Befunde für den Bericht nachziehen (liest nur den Index)
        analyse.analysiere(speicher, praefix)
        with self._lage:
            self._letzter_abgleich[kennung] = time.time()

    def warte_bis_ruhig(self, zeitlimit: float = 60.0) -> bool:
        """Wartet, bis nichts mehr ansteht (für Tests und Skripte)."""
        ende = time.monotonic() + zeitlimit
        with self._lage:
            while (self._wartend or self._arbeit["zustand"] != "ruht"
                   or self._modell_zustand == "laedt"):
                rest = ende - time.monotonic()
                if rest <= 0:
                    return False
                self._lage.wait(timeout=min(rest, 0.2))
        return True

    # --- Auskunft ----------------------------------------------------------
    def stand(self) -> dict:
        with self._db_sperre:
            statistik = self._speicher.statistik()
        with self._lage:
            arbeit = dict(self._arbeit, meldung=self._letzte_meldung)
            modell = {"zustand": self._modell_zustand, "meldung": self._modell_meldung}
        return {
            "version": __version__,
            "einbetter": self.einbetter_name,
            "modell": modell,
            "ocr_verfuegbar": bool(self.mit_ocr and ocr.verfuegbar()),
            "index": {k: int(statistik[k]) for k in ("dateien", "seiten", "abschnitte", "fehler")},
            "arbeit": arbeit,
            "ordner": self.ordner_liste(),
            "assistent": self.assistent_stand(),
        }

    def assistent_stand(self) -> dict:
        """`ort` ist 'aus', 'lokal' oder 'claude'. Bei 'claude' verlassen Frage und
        Fundstellen der freigegebenen Stufen das Haus."""
        if self._sprachmodell is None:
            return {"ort": "aus", "modell": None, "cloud_stufen": []}
        with self._db_sperre:
            schema = klassifizierung.lies(self._speicher)
        return {"ort": self._sprachmodell.ort, "modell": self._sprachmodell.name,
                "cloud_stufen": [schema.name(k) for k in self._cloud_stufen]
                if self._sprachmodell.ort != "lokal" else []}

    def fehlerliste(self) -> list[dict]:
        with self._db_sperre:
            return [{"pfad": pfad, "fehler": fehler} for pfad, fehler in self._speicher.fehlerliste()]

    # --- Suche und Vorschau ------------------------------------------------
    def _frage_einbetter(self, frage: str, modus: str):
        """Der Vektor der Frage als Einbetter für die Suche, mit Hinweis, falls das Modell fehlt."""
        with self._lage:
            modell, tor = self._modell_zustand, self._tor
        hinweis = None
        einbetter = None
        if modus != "volltext":
            if tor is not None:
                einbetter = _FesterVektor(tor.einbetten_vorrangig([frage]))
            elif modell == "laedt":
                hinweis = "Das Modell lädt noch, gesucht wurde nur im Volltext."
            elif modell == "fehlt":
                hinweis = "Das Modell fehlt, gesucht wurde nur im Volltext."
            elif modus == "vektor":
                hinweis = "Dieser Index wurde ohne Bedeutungssuche gebaut."
            if einbetter is None and modus == "vektor" and modell in ("laedt", "fehlt"):
                hinweis = ("Das Modell lädt noch, die Bedeutungssuche ist gleich bereit."
                           if modell == "laedt" else "Das Modell fehlt, die Bedeutungssuche geht nicht.")
        return einbetter, hinweis

    def suche(self, frage: str, modus: str = "hybrid", k: int = 20, *,
              erlaubt: Callable[[str], bool] | None = None) -> dict:
        """`erlaubt(pfad)` filtert im Firmenbetrieb nach den Rechten des Benutzers,
        und zwar vor der Rangfolge."""
        frage = frage.strip()
        if not frage:
            raise ValueError("Bitte einen Suchbegriff eingeben.")
        if modus not in MODI:
            raise ValueError(f"Unbekannte Suchart: {modus}")
        beginn = time.perf_counter()
        einbetter, hinweis = self._frage_einbetter(frage, modus)
        with self._db_sperre:
            treffer = suche_dokumente(self._speicher, einbetter, frage, k=k, modus=modus, erlaubt=erlaubt)
            eintraege = self._speicher.datei_eintraege([t.rel_pfad for t in treffer])
        ergebnis = []
        for t in treffer:
            eintrag = eintraege.get(t.rel_pfad)
            kennung, _, rel = t.rel_pfad.partition("/")
            art = vorschau.dateiart(t.rel_pfad)
            ausschnitt, marken = vorschau.ausschnitt_mit_marken(t.text, frage)
            ergebnis.append({
                "abschnitt_id": t.abschnitt_id,
                "pfad": t.rel_pfad,
                "ordner": kennung,
                "rel_pfad": rel,
                "name": rel.rsplit("/", 1)[-1],
                "art": art,
                "seite": t.seite,
                "seiten": eintrag.seiten if eintrag else 0,
                "seitenwort": vorschau.seitenwort(art),
                "ausschnitt": ausschnitt,
                "marken": marken,
                "quellen": t.quellen,
                "groesse": eintrag.groesse if eintrag else 0,
                "geaendert": eintrag.geaendert if eintrag else 0.0,
                "textquelle": eintrag.quelle if eintrag else "text",
            })
        return {
            "frage": frage,
            "modus": modus,
            "dauer_ms": round((time.perf_counter() - beginn) * 1000),
            "hinweis": hinweis,
            "treffer": ergebnis,
        }

    # --- Assistent ---------------------------------------------------------
    def frage(self, frage: str, *, erlaubt: Callable[[str], bool] | None = None,
              benutzer: Benutzer | None = None, protokoll: Protokoll | None = None,
              anzahl: int = assistent.ANZAHL_FUNDSTELLEN) -> dict:
        """Beantwortet eine Frage mit dem Sprachmodell aus den besten Fundstellen.

        `erlaubt(pfad)` filtert im Firmenbetrieb nach den Rechten des Benutzers, bevor
        irgendetwas an das Sprachmodell geht. `protokoll` ist das Protokoll des
        Firmenbetriebs. Läuft das Modell in der Cloud, steht die Frage zusätzlich im
        Protokoll neben dem Index."""
        modell = self._sprachmodell
        if modell is None:
            raise AssistentAus("Der Assistent ist nicht eingeschaltet.")
        frage = frage.strip()
        if not frage:
            raise ValueError("Bitte eine Frage eingeben.")
        benutzer = benutzer or angemeldeter_benutzer()
        einbetter, hinweis = self._frage_einbetter(frage, "hybrid")
        with self._db_sperre:
            treffer = suche_dokumente(self._speicher, einbetter, frage, k=anzahl, erlaubt=erlaubt)
        fundstellen = [
            Fundstelle(n, t.rel_pfad, t.seite, t.text, t.abschnitt_id,
                       vorschau.seitenwort(vorschau.dateiart(t.rel_pfad)))
            for n, t in enumerate(treffer, start=1)]

        def cloud_pfade(pfade: list[str]) -> set[str]:
            with self._db_sperre:
                return einstufung.fuer_cloud_frei(self._speicher, pfade, self._cloud_stufen)

        antwort = assistent.waehle_aus(frage, fundstellen, modell, cloud_pfade=cloud_pfade)
        protokolle = [p for p in (protokoll, self._cloud_protokoll if modell.ort != "lokal" else None)
                      if p is not None]
        if not self._assistent_plaetze.acquire(timeout=self.assistent_wartezeit):
            raise AssistentBeschaeftigt(
                "Das Sprachmodell arbeitet noch an anderen Fragen. Bitte gleich noch einmal versuchen.")
        try:
            assistent.frage_modell(antwort, modell)
        except Exception as fehler:
            for p in protokolle:
                assistent.protokolliere(p, benutzer, antwort, fehler)
            raise
        finally:
            self._assistent_plaetze.release()
        for p in protokolle:
            assistent.protokolliere(p, benutzer, antwort)
        if hinweis:
            antwort.hinweise.append(hinweis)
        return assistent.als_dict(antwort)

    def vorschau(self, pfad: str, seite: int | None = None, abschnitt_id: int | None = None,
                 frage: str | None = None) -> dict | None:
        """Seitentext mit Fundstelle. None, wenn die Datei nicht im Index steht."""
        with self._db_sperre:
            eintrag = self._speicher.datei_eintraege([pfad]).get(pfad)
            if eintrag is None:
                return None
            if seite is None and abschnitt_id is not None:
                ort = self._speicher.seite_des_abschnitts(abschnitt_id)
                if ort and ort[0] == pfad:
                    seite = ort[1]
            seite = 1 if seite is None else seite
            abschnitte = self._speicher.abschnitte_der_datei(pfad, seite)
        art = vorschau.dateiart(pfad)
        return {
            "pfad": pfad,
            "name": pfad.rsplit("/", 1)[-1],
            "art": art,
            "seite": seite,
            "seiten": eintrag.seiten,
            "seitenwort": vorschau.seitenwort(art),
            **vorschau.baue_seite(abschnitte, abschnitt_id, frage),
            "original": vorschau.original_art(art),
            "textquelle": eintrag.quelle,
            "groesse": eintrag.groesse,
            "geaendert": eintrag.geaendert,
        }

    # --- Klassifizierung und Bericht (Phase 2) ------------------------------
    def klassifizierung(self) -> dict:
        with self._db_sperre:
            schema = klassifizierung.lies(self._speicher)
        return dict(klassifizierung.als_dict(schema), regelstand=klassifizierung.regelstand(schema),
                    arten=[{"art": art, "name": name, "schwere": schwere}
                           for art, (name, schwere) in personendaten.ARTEN.items()])

    def setze_klassifizierung(self, daten: dict) -> dict:
        """Speichert Stufen und Regeln. Wirft klassifizierung.SchemaFehler."""
        schema = klassifizierung.aus_dict(daten)
        with self._db_sperre:
            klassifizierung.schreibe(self._speicher, schema)
        return self.klassifizierung()

    def _bericht(self, ordner: str | None = None):
        """Der aktuelle Bericht. Fehlende Befunde werden vorher nachgezogen."""
        with self._db_sperre:
            if ordner is not None and ordner not in [o.kennung for o in quellen.lies(self._speicher)]:
                raise KeyError(ordner)
            analyse.analysiere(self._speicher, f"{ordner}/" if ordner else "")
            return bericht.erstelle(self._speicher, ordner)

    @staticmethod
    def _dokument(d) -> dict:
        return {
            "pfad": d.pfad, "name": d.pfad.rsplit("/", 1)[-1], "groesse": d.groesse,
            "geaendert": d.geaendert, "seiten": d.seiten, "fehler": d.fehler,
            "vorschlag": d.vorschlag, "gruende": list(d.gruende), "stufe": d.stufe, "status": d.status,
            "bestaetigt_von": d.bestaetigt_von, "bestaetigt_am": d.bestaetigt_am,
            "geerbt_von": d.geerbt_von, "abweichung": d.abweichung, "kennzeichnung": d.kennzeichnung,
            "personendaten": [{"art": f.art, "name": personendaten.bezeichnung(f.art),
                               "schwere": personendaten.schwere(f.art), "anzahl": f.anzahl,
                               "seiten": list(f.seiten), "beispiel": f.beispiel}
                              for f in d.personendaten],
            "duplikat": d.duplikat,
            "freigegeben_von": d.freigegeben_von, "freigegeben_am": d.freigegeben_am,
            "pruefdatum": d.pruefdatum, "lenkung_von": d.lenkung_von, "herkunft": d.herkunft,
        }

    def bericht(self, ordner: str | None = None) -> dict:
        """Überblick: Kennzahlen, Stufen und Ordner. Wirft KeyError bei unbekanntem Ordner."""
        b = self._bericht(ordner)
        return {
            "erstellt": b.erstellt,
            "bereich": b.bereich,
            "regelstand": b.regelstand,
            "stufen": [{"kennung": s.kennung, "name": s.name} for s in b.schema.stufen],
            "standard": b.schema.standard,
            "kennzahlen": bericht.kennzahlen(b),
            "ordner": [{
                "pfad": o.pfad, "dokumente": o.dokumente, "je_stufe": o.je_stufe,
                "vorschlag": o.vorschlag, "stufe": o.stufe, "status": o.status,
                "bestaetigt_von": o.bestaetigt_von, "bestaetigt_am": o.bestaetigt_am,
                "mit_personendaten": o.mit_personendaten, "offen": o.offen,
                "abweichungen": o.abweichungen,
                "freigegeben_von": o.freigegeben_von, "freigegeben_am": o.freigegeben_am,
                "pruefdatum": o.pruefdatum, "lenkung_von": o.lenkung_von,
            } for o in b.ordner],
        }

    def bericht_dokumente(self, ordner: str | None = None, *, pfad: str | None = None,
                          vorschlag: str | None = None, stufe: str | None = None,
                          status: str | None = None, art: str | None = None, nur: str | None = None,
                          versatz: int = 0, anzahl: int = 100) -> dict:
        """Die Dokumente des Berichts, gefiltert und seitenweise."""
        dokumente = self._bericht(ordner).dokumente
        if pfad:
            praefix = pfad.strip("/") + "/"
            dokumente = [d for d in dokumente if d.pfad.startswith(praefix)]
        if vorschlag:
            dokumente = [d for d in dokumente if d.vorschlag == vorschlag]
        if stufe:
            dokumente = [d for d in dokumente if d.stufe == stufe]
        if status:
            dokumente = [d for d in dokumente if d.status == status]
        if art:
            dokumente = [d for d in dokumente if any(f.art == art for f in d.personendaten)]
        if nur == "abweichungen":
            dokumente = [d for d in dokumente if d.abweichung]
        elif nur == "personendaten":
            dokumente = [d for d in dokumente if d.personendaten]
        elif nur == "duplikate":
            dokumente = [d for d in dokumente if d.duplikat]
        elif nur == "ohne_freigabe":
            dokumente = [d for d in dokumente if d.stufe is not None and d.freigegeben_von is None]
        elif nur == "pruefung_faellig":
            heute = time.strftime("%Y-%m-%d")
            dokumente = [d for d in dokumente if d.pruefdatum is not None and d.pruefdatum < heute]
        elif nur == "fehler":
            dokumente = [d for d in dokumente if d.fehler]
        return {"gesamt": len(dokumente), "versatz": versatz,
                "dokumente": [self._dokument(d) for d in dokumente[versatz:versatz + anzahl]]}

    def bericht_duplikate(self, ordner: str | None = None) -> list[dict]:
        b = self._bericht(ordner)
        zu = {d.pfad: d for d in b.dokumente}
        return [{
            "nummer": nummer, "art": g.art, "aehnlichkeit": g.aehnlichkeit,
            "ueberzaehlig": g.ueberzaehlig,
            "dateien": [{"pfad": p, "groesse": zu[p].groesse, "geaendert": zu[p].geaendert,
                         "stufe": zu[p].stufe, "vorschlag": zu[p].vorschlag} for p in g.pfade if p in zu],
        } for nummer, g in enumerate(b.duplikate, start=1)]

    def bericht_export(self, format: str, ordner: str | None = None) -> tuple[bytes, str, str]:
        """(Inhalt, Inhaltstyp, Dateiname). Wirft ValueError bei unbekanntem Format."""
        if format not in bericht.FORMATE:
            raise ValueError(f"Unbekanntes Format: {format}")
        return bericht.exportiere(self._bericht(ordner), format)

    def einstufen(self, ziel: str, pfade: list[str], stufe: str | None = None, *,
                  vorschlag_uebernehmen: bool = False, anmerkung: str = "") -> dict:
        """Hält die Entscheidung des angemeldeten Benutzers fest. Wirft
        einstufung.EinstufungsFehler."""
        with self._db_sperre:
            geschrieben = einstufung.setze(
                self._speicher, angemeldeter_benutzer(), ziel, pfade, stufe,
                vorschlag_uebernehmen=vorschlag_uebernehmen, anmerkung=anmerkung)
        return {"geschrieben": geschrieben}

    def lenken(self, ziel: str, pfade: list[str], *, freigabe: str | None = None,
               pruefdatum: str | None = None, anmerkung: str = "") -> dict:
        """Trägt Freigabe und Prüfdatum für den angemeldeten Benutzer ein. Wirft
        lenkung.LenkungsFehler."""
        with self._db_sperre:
            geschrieben = lenkung.setze(self._speicher, angemeldeter_benutzer(), ziel, pfade,
                                        freigabe=freigabe, pruefdatum=pruefdatum, anmerkung=anmerkung)
        return {"geschrieben": geschrieben}

    def lenkungsverlauf(self, pfad: str | None = None) -> list[dict]:
        with self._db_sperre:
            verlauf = self._speicher.lenkungsverlauf(pfad, hoechstens=500)
        return [{"ziel": l.ziel, "pfad": l.pfad, "freigegeben_von": l.freigegeben_von,
                 "freigegeben_am": l.freigegeben_am, "pruefdatum": l.pruefdatum, "von": l.von,
                 "am": l.am, "herkunft": l.herkunft, "anmerkung": l.anmerkung} for l in verlauf]

    def einstufungsverlauf(self, pfad: str | None = None) -> list[dict]:
        with self._db_sperre:
            verlauf = self._speicher.einstufungsverlauf(pfad, hoechstens=500)
        return [{"ziel": e.ziel, "pfad": e.pfad, "stufe": e.stufe, "von": e.von, "am": e.am,
                 "vorschlag": e.vorschlag, "anmerkung": e.anmerkung, "herkunft": e.herkunft}
                for e in verlauf]

    def merke_verzeichniskonto(self, benutzer: Benutzer) -> None:
        """Ein bei der Anmeldung frisch gelesenes Konto in den Index schreiben."""
        with self._db_sperre:
            self._speicher.setze_verzeichniskonto(benutzer, True, time.time())

    def rechteuebersicht(self) -> dict:
        with self._db_sperre:
            return self._speicher.rechteuebersicht()

    def rechtestand_je_ordner(self) -> dict:
        with self._db_sperre:
            return self._speicher.rechtestand_je_ordner()

    def datei_pfad(self, pfad: str) -> Path | None:
        """Der Ort der Originaldatei, aber nur für Dateien, die im Index stehen
        und wirklich im Quellordner liegen. Sonst None."""
        with self._db_sperre:
            if pfad not in self._speicher.datei_eintraege([pfad]):
                return None
            ordner = {o.kennung: o for o in quellen.lies(self._speicher)}
        kennung, _, rel = pfad.partition("/")
        if kennung not in ordner or not rel:
            return None
        try:
            wurzel = Path(ordner[kennung].pfad).resolve()
            ziel = (wurzel / rel).resolve()
        except OSError:
            return None
        if wurzel not in ziel.parents or not ziel.is_file():
            return None
        return ziel


def _hat_inhalt(ordner: Path) -> bool:
    try:
        with os.scandir(ordner) as inhalt:
            return next(inhalt, None) is not None
    except OSError:
        return False


__all__ = ["Dienst", "EinbetterTor", "OrdnerInArbeit", "QuellenFehler"]
