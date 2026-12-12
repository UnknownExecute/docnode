import hashlib
import socket
from pathlib import Path

import numpy as np
import pytest

from docnode import netzsperre
from docnode.auswertung import Frage, bericht_text, lies_fragen, werte_aus
from docnode.cli import main
from docnode.einbettung import BgeM3Einbetter, HashEinbetter, erzeuge_einbetter
from docnode.pipeline import indexiere, pruefe_trennung
from docnode.speicher import Speicher
from docnode.suche import fts_anfrage, suche, suche_dokumente


def zustand(ordner: Path) -> dict:
    return {p.relative_to(ordner).as_posix(): (hashlib.sha256(p.read_bytes()).hexdigest(), p.stat().st_mtime_ns)
            for p in sorted(ordner.rglob("*")) if p.is_file()}


@pytest.fixture
def index(korpus: Path, tmp_path: Path):
    einbetter = HashEinbetter()
    speicher = Speicher(tmp_path / "index" / "test.db", einbetter_name="hash", dimension=einbetter.dimension)
    bericht = indexiere(korpus, speicher, einbetter, mit_ocr=False)
    return speicher, einbetter, bericht


def test_hash_einbetter_liefert_einheitsvektoren():
    v = HashEinbetter().einbetten(["Rechnung Holz", "Rechnung Holz", "ganz anderer Text"])
    assert v.shape == (3, 256) and v.dtype == np.float32
    assert np.allclose(np.linalg.norm(v, axis=1), 1.0)
    assert np.allclose(v[0], v[1]) and v[0] @ v[2] < 0.9


def test_bge_m3_ohne_modell_meldet_klar(tmp_path: Path):
    with pytest.raises(FileNotFoundError, match="modell-laden"):
        BgeM3Einbetter(tmp_path / "fehlt")
    assert erzeuge_einbetter("keiner") is None


def test_indexieren_fuellt_alle_tabellen(index):
    speicher, _, bericht = index
    assert bericht.dateien_neu == 5 and bericht.dateien_fehler == 0
    s = speicher.statistik()
    assert s["dateien"] == 5 and s["seiten"] == 6 and s["abschnitte"] >= 6
    assert speicher.db.execute("SELECT COUNT(*) FROM vektoren").fetchone()[0] == s["abschnitte"]
    assert speicher.db.execute("SELECT COUNT(*) FROM volltext").fetchone()[0] == s["abschnitte"]
    assert bericht.nicht_unterstuetzt == {".exe": 1}


def test_quellordner_bleibt_unveraendert(korpus: Path, tmp_path: Path):
    vorher = zustand(korpus)
    speicher = Speicher(tmp_path / "i.db", einbetter_name="keiner", dimension=0)
    indexiere(korpus, speicher, None, mit_ocr=False)
    assert zustand(korpus) == vorher


def test_index_im_quellordner_wird_abgelehnt(korpus: Path):
    with pytest.raises(ValueError, match="nur gelesen"):
        pruefe_trennung(korpus, korpus / "index.db")


def test_zweiter_lauf_ueberspringt_und_loescht(index, korpus: Path):
    speicher, einbetter, _ = index
    (korpus / "notiz.txt").unlink()
    (korpus / "preise.xlsx").write_bytes((korpus / "preise.xlsx").read_bytes() + b"")
    bericht = indexiere(korpus, speicher, einbetter, mit_ocr=False)
    assert bericht.dateien_unveraendert == 4 and bericht.dateien_neu == 0
    assert bericht.dateien_entfernt == 1
    assert "notiz.txt" not in speicher.alle_dateien()
    assert not suche(speicher, einbetter, "Heizkessel Grünwald", modus="volltext")
    anzahl = speicher.db.execute("SELECT COUNT(*) FROM vektoren").fetchone()[0]
    assert anzahl == speicher.statistik()["abschnitte"]


def test_fts_anfrage():
    assert fts_anfrage("Wann ist die Rechnung vom Sägewerk fällig?") == \
        '"rechnung"* OR "sägewerk"* OR "fällig"*'
    assert fts_anfrage("Nr 2024") == '"nr" OR "2024"'
    assert fts_anfrage('"; DROP') == '"drop"*'
    assert fts_anfrage("Rechnung Nr 2024", alle=True) == '"rechnung"* AND "nr" AND "2024"'


def test_volltext_findet_wortanfang_und_dateiname(index):
    speicher, einbetter, _ = index
    t = suche_dokumente(speicher, einbetter, "Kündigung Lagerhalle", modus="volltext")
    assert t[0].rel_pfad == "vertraege/Dokument1.docx"
    t = suche_dokumente(speicher, einbetter, "holz", modus="volltext")  # nur im Dateinamen
    assert t[0].rel_pfad == "rechnung_holz.pdf"


def test_hybrid_fuehrt_beide_listen_zusammen(index):
    speicher, einbetter, _ = index
    treffer = suche(speicher, einbetter, "Fichtenbretter Sägewerk", k=3)
    assert treffer[0].rel_pfad == "rechnung_holz.pdf" and treffer[0].seite == 1
    assert set(treffer[0].quellen) == {"volltext", "vektor"}
    assert treffer[0].punkte == pytest.approx(2 / 61)
    nur_vektor = suche(speicher, einbetter, "Fichtenbretter Sägewerk", k=3, modus="vektor")
    assert set(nur_vektor[0].quellen) == {"vektor"}


class _FalscherSpeicher:
    """Feste Ranglisten, damit die Fusion ohne Index geprüft werden kann."""

    dimension = 4

    def __init__(self, volltext: list[int], vektor: list[int], pfade: dict[int, str],
                 mit_allen: list[int] | None = None):
        self._volltext, self._vektor, self._pfade = volltext, vektor, pfade
        self._mit_allen = mit_allen or []  # Abschnitte, die alle Suchwörter enthalten

    def volltext_suche(self, anfrage, k):
        liste = self._mit_allen if " AND " in anfrage else self._volltext
        return [(i, 0.0) for i in liste[:k]]

    def vektor_suche(self, vektor, k):
        return [(i, 0.0) for i in self._vektor[:k]]

    def abschnitte(self, ids):
        return {i: (self._pfade[i], 1, f"Text {i}") for i in ids}


def test_dokumentfusion_gewichtet_vektor_und_zaehlt_je_dokument():
    einbetter = HashEinbetter(dimension=4)
    # Abschnitte 1 und 2 gehören zu a.pdf, die Volltextsuche findet nur b.pdf.
    speicher = _FalscherSpeicher([3], [1, 2, 4], {1: "a.pdf", 2: "a.pdf", 3: "b.pdf", 4: "c.pdf"})
    # b.pdf enthält nur eines der beiden Suchwörter.
    t = suche_dokumente(speicher, einbetter, "frage wort", k=3)
    assert [x.rel_pfad for x in t] == ["a.pdf", "c.pdf", "b.pdf"]
    assert t[0].abschnitt_id == 1 and t[0].punkte == pytest.approx(2 / 61)
    assert t[1].quellen == {"vektor": 2}  # Rang zählt Dokumente, nicht Abschnitte
    assert t[2].punkte == 0 and t[2].quellen == {"volltext": 1}  # einzelne Wörter füllen nur auf
    gleich = suche_dokumente(speicher, einbetter, "frage wort", k=3, gewichte={})
    assert {x.rel_pfad for x in gleich[:2]} == {"a.pdf", "b.pdf"} and gleich[0].punkte == gleich[1].punkte


def test_dokumentfusion_alle_suchwoerter_schlagen_die_vektorsuche():
    einbetter = HashEinbetter(dimension=4)
    pfade = {1: "a.pdf", 2: "b.pdf", 3: "c.pdf", 4: "d.pdf"}
    # Abschnitt 3 enthält alle Suchwörter (etwa eine Rechnungsnummer), die Vektorsuche kennt ihn nicht.
    speicher = _FalscherSpeicher([2, 3], [1, 2, 4], pfade, mit_allen=[3])
    t = suche_dokumente(speicher, einbetter, "Rechnung 240817", k=4)
    assert [x.rel_pfad for x in t] == ["c.pdf", "a.pdf", "b.pdf", "d.pdf"]
    assert t[0].punkte == pytest.approx(3 / 61) and t[0].quellen == {"volltext": 1}
    assert t[2].punkte == pytest.approx(2 / 62)  # b.pdf: Volltext nur mit einem Wort, zählt nicht
    # Allein gesucht bleibt die Volltextliste in ihrer Reihenfolge, obwohl einzelne Wörter keine Punkte bringen.
    nur = suche_dokumente(_FalscherSpeicher([4, 2, 1], [], pfade, mit_allen=[3]), einbetter, "Rechnung 240817",
                          modus="volltext")
    assert [x.rel_pfad for x in nur] == ["c.pdf", "d.pdf", "b.pdf", "a.pdf"]
    # Die Vektorliste bekommt nie das höhere Gewicht, auch wenn derselbe Abschnitt alle Wörter enthält.
    beide = suche_dokumente(_FalscherSpeicher([3], [3, 1], pfade, mit_allen=[3]), einbetter, "Rechnung 240817")
    assert beide[0].punkte == pytest.approx(3 / 61 + 2 / 61)


def test_dokumentfusion_schneidet_lange_listen_ab():
    einbetter = HashEinbetter(dimension=4)
    pfade = {i: f"d{i:02}.pdf" for i in range(1, 31)}
    # d20 steht in beiden Listen, aber jeweils erst auf Rang 12 und damit hinter der Fusionstiefe.
    volltext = list(range(2, 13)) + [20]
    vektor = [1] + list(range(21, 31)) + [20]
    gleich = {"volltext": 1.0, "vektor": 2.0}
    speicher = _FalscherSpeicher(volltext, vektor, pfade)
    t = suche_dokumente(speicher, einbetter, "frage wort", k=5, gewichte=gleich)
    assert t[0].rel_pfad == "d01.pdf"
    assert "d20.pdf" not in [x.rel_pfad for x in suche_dokumente(speicher, einbetter, "frage wort", k=10, gewichte=gleich)]
    tief = suche_dokumente(speicher, einbetter, "frage wort", k=5, tiefe=30, gewichte=gleich)
    assert tief[0].rel_pfad == "d20.pdf"  # ohne Grenze gewinnt das doppelt mittelmäßige Dokument


def test_index_merkt_sich_den_einbetter(index, tmp_path: Path):
    speicher, _, _ = index
    with pytest.raises(ValueError, match="neue Indexdatei"):
        Speicher(speicher.pfad, einbetter_name="bge-m3", dimension=1024)
    assert Speicher(speicher.pfad).einbetter_name == "hash"


def test_fragen_lesen_mit_semikolon_und_ohne_kopf(tmp_path: Path):
    a = tmp_path / "a.csv"
    a.write_text("Frage;Erwartete Datei;Art\nWo ist der Vertrag?;vertraege\\Dokument1.docx;umschrieben\n",
                 encoding="utf-8-sig")
    assert lies_fragen(a) == [Frage("Wo ist der Vertrag?", "vertraege/Dokument1.docx", "umschrieben")]
    b = tmp_path / "b.csv"
    b.write_text('"Rechnung, Holz",rechnung_holz.pdf\n', encoding="utf-8")
    assert lies_fragen(b) == [Frage("Rechnung, Holz", "rechnung_holz.pdf", "")]


def test_auswertung_rechnet_trefferquote(index):
    speicher, einbetter, _ = index
    fragen = [
        Frage("Rechnung Sägewerk Tannhuber", "rechnung_holz.pdf", "wortgleich"),
        Frage("Kündigungsfrist Lagerhalle", "Dokument1.docx", "wortgleich"),  # nur Dateiname
        Frage("Kupferrohr Preis", "gibt_es_nicht.pdf", "umschrieben"),
    ]
    ergebnisse = werte_aus(speicher, einbetter, fragen)
    assert [e.modus for e in ergebnisse] == ["volltext", "vektor", "hybrid"]
    volltext = ergebnisse[0]
    assert volltext.raenge[:2] == [1, 1] and volltext.raenge[2] is None
    assert volltext.quote(1) == pytest.approx(2 / 3)
    text = bericht_text(speicher, fragen, ergebnisse)
    assert "gibt_es_nicht.pdf" in text and "| wortgleich | 2 |" in text
    assert "nicht erreicht" in text


def test_netzsperre_blockiert_verbindungen():
    netzsperre.sperren()
    try:
        with pytest.raises(netzsperre.NetzwerkGesperrt):
            socket.create_connection(("192.0.2.1", 443), timeout=0.2)
    finally:
        netzsperre.freigeben()


def test_kommandozeile_von_anfang_bis_ende(korpus: Path, tmp_path: Path, capsys):
    db = str(tmp_path / "index" / "cli.db")
    fragen = tmp_path / "fragen.csv"
    fragen.write_text("frage,erwartete_datei\nHelmpflicht Baustelle,schulung.pptx\n", encoding="utf-8")
    try:
        assert main(["indexieren", str(korpus), "--db", db, "--einbetter", "hash", "--ohne-ocr", "--leise"]) == 0
        assert main(["suchen", "Monatsmiete Lagerhalle", "--db", db, "-k", "3"]) == 0
        aus = capsys.readouterr().out
        assert " 1. vertraege/Dokument1.docx" in aus
        bericht = tmp_path / "bericht.md"
        assert main(["auswerten", "--fragen", str(fragen), "--db", db, "--bericht", str(bericht)]) == 0
        assert "| hybrid | 100% | 100% | 100% |" in bericht.read_text(encoding="utf-8")
        assert main(["auswerten", "--fragen", str(fragen), "--db", db, "--bericht", str(bericht),
                     "--kennzeichnung", "synthetischer Korpus"]) == 0
        assert "**Datengrundlage: synthetischer Korpus.**" in bericht.read_text(encoding="utf-8")
    finally:
        netzsperre.freigeben()
