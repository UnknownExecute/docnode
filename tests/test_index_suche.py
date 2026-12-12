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
    finally:
        netzsperre.freigeben()
