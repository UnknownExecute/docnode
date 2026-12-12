"""Der Dienst von Anfang bis Ende, ohne HTTP und ohne Modell."""

from __future__ import annotations

import hashlib
import threading
import time
from pathlib import Path

import numpy as np
import pytest

from docnode.dienst import Dienst, EinbetterTor, OrdnerInArbeit, QuellenFehler
from docnode.einbettung import HashEinbetter


def zustand(ordner: Path) -> dict:
    return {p.relative_to(ordner).as_posix(): (hashlib.sha256(p.read_bytes()).hexdigest(), p.stat().st_mtime_ns)
            for p in sorted(ordner.rglob("*")) if p.is_file()}


@pytest.fixture
def dienst(tmp_path: Path):
    d = Dienst(tmp_path / "index" / "dienst.db", einbetter_name="hash", mit_ocr=False,
               ueberwachung=False, abgleich_sekunden=3600)
    d.starten()
    yield d
    d.stoppen()


def namen(antwort: dict) -> list[str]:
    return [t["pfad"] for t in antwort["treffer"]]


def test_ordner_hinzufuegen_indexieren_suchen(dienst: Dienst, korpus: Path):
    eintrag = dienst.ordner_hinzufuegen(str(korpus))
    assert eintrag["kennung"] == "korpus" and eintrag["vorhanden"]
    assert dienst.warte_bis_ruhig(60)
    stand = dienst.stand()
    assert stand["index"]["dateien"] == 5 and stand["index"]["fehler"] == 0
    assert stand["arbeit"] == {"zustand": "ruht", "ordner": None, "datei": None, "erledigt": 0,
                               "gesamt": 0, "meldung": None}
    assert stand["modell"] == {"zustand": "bereit", "meldung": None}
    assert stand["einbetter"] == "hash" and stand["version"]
    ordner = stand["ordner"][0]
    assert ordner["dateien"] == 5 and ordner["letzter_abgleich"] and not ordner["wartet"]

    antwort = dienst.suche("Kündigungsfrist Lagerhalle")
    t = antwort["treffer"][0]
    assert t["pfad"] == "korpus/vertraege/Dokument1.docx" and t["ordner"] == "korpus"
    assert t["rel_pfad"] == "vertraege/Dokument1.docx" and t["name"] == "Dokument1.docx"
    assert t["art"] == "docx" and t["seitenwort"] is None and t["textquelle"] == "text"
    assert t["groesse"] == (korpus / "vertraege" / "Dokument1.docx").stat().st_size
    assert {t["ausschnitt"][a:b] for a, b in t["marken"]} == {"Kündigungsfrist", "Lagerhalle"}
    assert t["quellen"]["volltext"] == 1 and antwort["hinweis"] is None
    assert antwort["modus"] == "hybrid" and antwort["dauer_ms"] >= 0

    pdf = dienst.suche("Fichtenbretter Sägewerk", modus="volltext")["treffer"][0]
    assert pdf["name"] == "rechnung_holz.pdf" and pdf["seite"] == 1 and pdf["seiten"] == 2
    assert pdf["seitenwort"] == "Seite"


def test_aenderungen_kommen_nach_dem_abgleich_in_die_suche(dienst: Dienst, korpus: Path):
    dienst.ordner_hinzufuegen(str(korpus))
    assert dienst.warte_bis_ruhig(60)
    (korpus / "neu.txt").write_text("Die Wärmepumpe für Familie Obermoser ist bestellt.", encoding="utf-8")
    (korpus / "notiz.txt").write_text("Der Termin wurde auf Dezember verschoben.", encoding="utf-8")
    (korpus / "preise.xlsx").unlink()
    assert "korpus/neu.txt" not in namen(dienst.suche("Wärmepumpe Obermoser", modus="volltext"))
    dienst.abgleich_anstossen("korpus")
    assert dienst.warte_bis_ruhig(60)
    assert namen(dienst.suche("Wärmepumpe Obermoser", modus="volltext"))[0] == "korpus/neu.txt"
    assert namen(dienst.suche("Dezember verschoben", modus="volltext"))[0] == "korpus/notiz.txt"
    assert namen(dienst.suche("Heizkessel Grünwald", modus="volltext")) == []
    assert namen(dienst.suche("Kupferrohr", modus="volltext")) == []
    assert dienst.stand()["index"]["dateien"] == 5


def test_unveraendert_loest_keinen_lauf_aus(dienst: Dienst, korpus: Path, monkeypatch):
    dienst.ordner_hinzufuegen(str(korpus))
    assert dienst.warte_bis_ruhig(60)
    laeufe = []
    import docnode.dienst as modul

    echtes = modul.indexiere
    monkeypatch.setattr(modul, "indexiere", lambda *a, **k: laeufe.append(1) or echtes(*a, **k))
    erster = dienst.stand()["ordner"][0]["letzter_abgleich"]
    time.sleep(0.02)
    dienst.abgleich_anstossen()
    assert dienst.warte_bis_ruhig(60)
    assert laeufe == [] and dienst.stand()["ordner"][0]["letzter_abgleich"] > erster
    # Nur das Datum geändert: ein Lauf, danach wieder Ruhe.
    import os

    os.utime(korpus / "notiz.txt", (1_600_000_000, 1_600_000_000))
    for _ in range(2):
        dienst.abgleich_anstossen()
        assert dienst.warte_bis_ruhig(60)
    assert laeufe == [1]


def test_quellordner_bleibt_unveraendert(dienst: Dienst, korpus: Path):
    vorher = zustand(korpus)
    dienst.ordner_hinzufuegen(str(korpus))
    assert dienst.warte_bis_ruhig(60)
    dienst.suche("Rechnung")
    dienst.vorschau("korpus/rechnung_holz.pdf", 1)
    assert dienst.datei_pfad("korpus/rechnung_holz.pdf").read_bytes().startswith(b"%PDF")
    dienst.abgleich_anstossen()
    assert dienst.warte_bis_ruhig(60)
    assert zustand(korpus) == vorher
    assert not list(korpus.rglob("*.db*"))


def test_vorschau_mit_fundstelle(dienst: Dienst, korpus: Path):
    dienst.ordner_hinzufuegen(str(korpus))
    assert dienst.warte_bis_ruhig(60)
    t = dienst.suche("Zahlbar binnen 14 Tagen", modus="volltext")["treffer"][0]
    v = dienst.vorschau(t["pfad"], t["seite"], t["abschnitt_id"], "Zahlbar Tagen")
    assert v["seite"] == 2 and v["seiten"] == 2 and v["original"] == "pdf" and v["art"] == "pdf"
    assert v["text"][slice(*v["fundstelle"])] == "Zahlbar binnen 14 Tagen ohne Abzug."
    assert [v["text"][a:b] for a, b in v["marken"]] == ["Zahlbar", "Tagen"]
    # Ohne Seite: die Seite des Abschnitts, sonst die erste
    assert dienst.vorschau(t["pfad"], None, t["abschnitt_id"])["seite"] == 2
    erste = dienst.vorschau(t["pfad"])
    assert erste["seite"] == 1 and erste["fundstelle"] is None and "Tannhuber" in erste["text"]
    assert dienst.vorschau("korpus/gibt_es_nicht.pdf") is None


def test_datei_pfad_nur_fuer_dateien_im_index(dienst: Dienst, korpus: Path, tmp_path: Path):
    (tmp_path / "geheim.txt").write_text("nicht im Quellordner")
    dienst.ordner_hinzufuegen(str(korpus))
    assert dienst.warte_bis_ruhig(60)
    assert dienst.datei_pfad("korpus/notiz.txt") == (korpus / "notiz.txt").resolve()
    for pfad in ("korpus/../geheim.txt", "korpus/.versteckt/geheim.txt", "korpus/programm.exe",
                 str(tmp_path / "geheim.txt"), "notiz.txt", "", "korpus/", "anderer/notiz.txt"):
        assert dienst.datei_pfad(pfad) is None, pfad
    (korpus / "notiz.txt").unlink()  # im Index, aber nicht mehr da
    assert dienst.datei_pfad("korpus/notiz.txt") is None


def test_zwei_ordner_und_entfernen(dienst: Dienst, korpus: Path, tmp_path: Path):
    zweiter = tmp_path / "archiv" / "korpus"
    zweiter.mkdir(parents=True)
    (zweiter / "alt.txt").write_text("Altvertrag mit der Brauerei Hopfinger.", encoding="utf-8")
    dienst.ordner_hinzufuegen(str(korpus))
    assert dienst.ordner_hinzufuegen(str(zweiter))["kennung"] == "korpus-2"
    assert dienst.warte_bis_ruhig(60)
    assert namen(dienst.suche("Brauerei Hopfinger", modus="volltext")) == ["korpus-2/alt.txt"]
    with pytest.raises(QuellenFehler):
        dienst.ordner_hinzufuegen(str(korpus / "vertraege"))
    dienst.ordner_entfernen("korpus")
    assert [o["kennung"] for o in dienst.ordner_liste()] == ["korpus-2"]
    assert dienst.stand()["index"]["dateien"] == 1
    assert namen(dienst.suche("Kündigungsfrist", modus="volltext")) == []
    with pytest.raises(KeyError):
        dienst.ordner_entfernen("korpus")
    with pytest.raises(KeyError):
        dienst.abgleich_anstossen("korpus")


def test_ordner_in_arbeit_laesst_sich_nicht_entfernen(dienst: Dienst, korpus: Path, monkeypatch):
    import docnode.dienst as modul

    begonnen, weiter = threading.Event(), threading.Event()
    echtes = modul.indexiere

    def langsam(*a, **k):
        begonnen.set()
        weiter.wait(30)
        return echtes(*a, **k)

    monkeypatch.setattr(modul, "indexiere", langsam)
    dienst.ordner_hinzufuegen(str(korpus))
    assert begonnen.wait(30)
    stand = dienst.stand()["arbeit"]
    assert stand["zustand"] == "indexiert" and stand["ordner"] == "korpus" and stand["gesamt"] == 5
    with pytest.raises(OrdnerInArbeit):
        dienst.ordner_entfernen("korpus")
    weiter.set()
    assert dienst.warte_bis_ruhig(60)
    dienst.ordner_entfernen("korpus")


def test_verschwundener_ordner_leert_den_index_nicht(dienst: Dienst, korpus: Path, tmp_path: Path):
    dienst.ordner_hinzufuegen(str(korpus))
    assert dienst.warte_bis_ruhig(60)
    korpus.rename(tmp_path / "ausgehaengt")
    dienst.abgleich_anstossen()
    assert dienst.warte_bis_ruhig(60)
    stand = dienst.stand()
    assert stand["index"]["dateien"] == 5 and stand["ordner"][0]["vorhanden"] is False
    assert "nicht erreichbar" in stand["arbeit"]["meldung"]
    korpus.mkdir()  # leerer Einhängepunkt: sieht aus wie ein ausgehängtes Laufwerk
    dienst.abgleich_anstossen()
    assert dienst.warte_bis_ruhig(60)
    assert dienst.stand()["index"]["dateien"] == 5
    assert dienst.stand()["ordner"][0]["vorhanden"] is False


def test_ueberwachung_stoesst_den_abgleich_an(korpus: Path, tmp_path: Path):
    pytest.importorskip("watchdog")
    d = Dienst(tmp_path / "index" / "d.db", einbetter_name="keiner", mit_ocr=False,
               abgleich_sekunden=3600, entprellen=0.3)
    d.starten()
    try:
        d.ordner_hinzufuegen(str(korpus))
        assert d.warte_bis_ruhig(60)
        assert d.stand()["ordner"][0]["ueberwacht"] is True
        assert d.stand()["modell"]["zustand"] == "aus"
        time.sleep(0.3)
        (korpus / "eilig.txt").write_text("Dringende Nachricht vom Kaminkehrer.", encoding="utf-8")
        ende = time.monotonic() + 30
        while time.monotonic() < ende and not d.suche("Kaminkehrer", modus="volltext")["treffer"]:
            time.sleep(0.1)
        assert namen(d.suche("Kaminkehrer", modus="volltext")) == ["korpus/eilig.txt"]
    finally:
        d.stoppen()


def test_regelmaessiger_abgleich_ohne_ueberwachung(korpus: Path, tmp_path: Path):
    d = Dienst(tmp_path / "index" / "d.db", einbetter_name="keiner", mit_ocr=False,
               ueberwachung=False, abgleich_sekunden=0.5)
    d.starten()
    try:
        d.ordner_hinzufuegen(str(korpus))
        assert d.warte_bis_ruhig(60)
        (korpus / "spaeter.txt").write_text("Nachtrag zur Baustelle Kirchenwirt.", encoding="utf-8")
        ende = time.monotonic() + 30
        while time.monotonic() < ende and not d.suche("Kirchenwirt", modus="volltext")["treffer"]:
            time.sleep(0.1)
        assert namen(d.suche("Kirchenwirt", modus="volltext")) == ["korpus/spaeter.txt"]
    finally:
        d.stoppen()


def test_neustart_behaelt_ordner_und_index(korpus: Path, tmp_path: Path):
    db = tmp_path / "index" / "d.db"
    d = Dienst(db, einbetter_name="hash", mit_ocr=False, ueberwachung=False)
    d.starten()
    d.ordner_hinzufuegen(str(korpus))
    assert d.warte_bis_ruhig(60)
    d.stoppen()
    (korpus / "notiz.txt").unlink()
    d = Dienst(db, einbetter_name="hash", mit_ocr=False, ueberwachung=False)
    d.starten()
    try:
        assert d.warte_bis_ruhig(60)  # der Abgleich beim Start räumt die gelöschte Datei weg
        assert d.stand()["index"]["dateien"] == 4
        assert namen(d.suche("Helmpflicht Baustellen"))[0] == "korpus/schulung.pptx"
    finally:
        d.stoppen()
    with pytest.raises(ValueError, match="neue Indexdatei"):
        Dienst(db, einbetter_name="keiner")


def test_fehlendes_modell_sucht_im_volltext_und_sagt_es(korpus: Path, tmp_path: Path):
    d = Dienst(tmp_path / "index" / "d.db", einbetter_name="bge-m3",
               modellpfad=tmp_path / "kein_modell", mit_ocr=False, ueberwachung=False)
    d.starten()
    try:
        d.ordner_hinzufuegen(str(korpus))
        assert d.warte_bis_ruhig(60)
        stand = d.stand()
        assert stand["modell"]["zustand"] == "fehlt" and "modell-laden" in stand["modell"]["meldung"]
        assert stand["index"]["dateien"] == 0 and "Modell fehlt" in stand["arbeit"]["meldung"]
        antwort = d.suche("Rechnung")
        assert antwort["treffer"] == [] and "Volltext" in antwort["hinweis"]
        assert "geht nicht" in d.suche("Rechnung", modus="vektor")["hinweis"]
        assert d.suche("Rechnung", modus="volltext")["hinweis"] is None
    finally:
        d.stoppen()


def test_fehlerliste_und_ungueltige_suche(dienst: Dienst, korpus: Path):
    (korpus / "kaputt.pdf").write_bytes(b"%PDF-1.4 das ist kein PDF")
    dienst.ordner_hinzufuegen(str(korpus))
    assert dienst.warte_bis_ruhig(60)
    fehler = dienst.fehlerliste()
    assert [f["pfad"] for f in fehler] == ["korpus/kaputt.pdf"] and fehler[0]["fehler"]
    assert dienst.stand()["ordner"][0]["fehler"] == 1
    with pytest.raises(ValueError):
        dienst.suche("   ")
    with pytest.raises(ValueError):
        dienst.suche("x", modus="raten")
    with pytest.raises(ValueError):
        Dienst(":memory:", einbetter_name="unbekannt")


def test_einbetter_tor_laesst_suchen_vor():
    class Langsam:
        name, dimension = "probe", 4

        def __init__(self):
            self.gleichzeitig = self.hoechstens = 0
            self.aufrufe: list[int] = []

        def einbetten(self, texte):
            self.gleichzeitig += 1
            self.hoechstens = max(self.hoechstens, self.gleichzeitig)
            self.aufrufe.append(len(texte))
            time.sleep(0.02)
            self.gleichzeitig -= 1
            return np.ones((len(texte), 4), dtype=np.float32)

    innen = Langsam()
    tor = EinbetterTor(innen, stapel=8)
    fertig = []
    faden = threading.Thread(target=lambda: fertig.append(tor.einbetten(["x"] * 80).shape))
    faden.start()
    time.sleep(0.03)
    assert tor.einbetten_vorrangig(["frage"]).shape == (1, 4)
    stelle = innen.aufrufe.index(1)
    faden.join()
    assert fertig == [(80, 4)] and innen.hoechstens == 1
    assert stelle < 6  # die Suche kam nach wenigen Stapeln dran, nicht erst am Ende
    assert tor.einbetten([]).shape == (0, 4)
    echter = EinbetterTor(HashEinbetter())
    assert np.allclose(echter.einbetten(["a b", "c"]), HashEinbetter().einbetten(["a b", "c"]))
