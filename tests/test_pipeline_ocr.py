"""Ende-zu-Ende mit echter OCR: ein Scan wird gefunden, Zeiten werden gemessen."""

from pathlib import Path

from conftest import braucht_ocr, schreibe_scan_pdf, zeichne_bild

from docnode.einbettung import HashEinbetter
from docnode.pipeline import indexiere
from docnode.speicher import Speicher
from docnode.suche import suche_dokumente

pytestmark = braucht_ocr


def test_scan_und_foto_werden_auffindbar(korpus: Path, tmp_path: Path):
    schreibe_scan_pdf(korpus / "scan_0007.pdf",
                      ["Versicherungspolizze Nr. 77-4410\nBetriebshaftpflicht\nSelbstbehalt 500 Euro"])
    zeichne_bild("Mahnung\nOffener Betrag 312,80 Euro\nLieferant Dachdeckerei Moosbrugger").save(
        korpus / "IMG_4471.png", dpi=(200, 200))
    einbetter = HashEinbetter()
    speicher = Speicher(tmp_path / "i.db", einbetter_name="hash", dimension=einbetter.dimension)
    bericht = indexiere(korpus, speicher, einbetter)

    assert bericht.dateien_fehler == 0
    assert bericht.ocr_seiten == 2 and bericht.ocr_sekunden > 0 and bericht.ocr_wand_sekunden > 0
    assert bericht.ocr_seiten_pro_minute and bericht.seiten_pro_minute
    assert suche_dokumente(speicher, einbetter, "Betriebshaftpflicht Selbstbehalt")[0].rel_pfad == "scan_0007.pdf"
    assert suche_dokumente(speicher, einbetter, "Mahnung Moosbrugger")[0].rel_pfad == "IMG_4471.png"
    quellen = dict(speicher.db.execute("SELECT rel_pfad, quelle FROM dateien"))
    assert quellen["scan_0007.pdf"] == "ocr" and quellen["rechnung_holz.pdf"] == "text"
    herkunft = dict(speicher.db.execute("SELECT rel_pfad, ocr_quelle FROM dateien"))
    assert herkunft["scan_0007.pdf"] == "lokal" and herkunft["rechnung_holz.pdf"] is None


def test_stapelgrenzen_aendern_das_ergebnis_nicht(korpus: Path, tmp_path: Path, monkeypatch):
    from docnode import pipeline

    schreibe_scan_pdf(korpus / "scan_0007.pdf", ["Versicherungspolizze Betriebshaftpflicht"])
    zeichne_bild("Mahnung Dachdeckerei Moosbrugger").save(korpus / "IMG_4471.png", dpi=(200, 200))
    monkeypatch.setattr(pipeline, "STAPEL", 2)
    meldungen = []
    speicher = Speicher(tmp_path / "i.db", einbetter_name="keiner", dimension=0)
    bericht = indexiere(korpus, speicher, None, fortschritt=lambda n, info, stand: meldungen.append((n, stand)))
    assert bericht.dateien_neu == 7 and bericht.dateien_fehler == 0 and bericht.ocr_seiten == 2
    assert [n for n, _ in meldungen] == list(range(1, 8))
    assert suche_dokumente(speicher, None, "Moosbrugger", modus="volltext")[0].rel_pfad == "IMG_4471.png"
    zweiter = indexiere(korpus, speicher, None)
    assert zweiter.dateien_unveraendert == 7 and zweiter.dateien_neu == 0


def test_alter_index_ohne_spalte_ocr_quelle_wird_ergaenzt(tmp_path: Path):
    import sqlite3

    db = sqlite3.connect(tmp_path / "alt.db")
    db.execute("CREATE TABLE dateien (id INTEGER PRIMARY KEY, rel_pfad TEXT UNIQUE NOT NULL, groesse INTEGER,"
               " geaendert REAL, sha256 TEXT, rechte TEXT, besitzer TEXT, seiten INTEGER DEFAULT 0,"
               " zeichen INTEGER DEFAULT 0, quelle TEXT, ocr_seiten INTEGER DEFAULT 0,"
               " text_sekunden REAL DEFAULT 0, ocr_sekunden REAL DEFAULT 0,"
               " einbett_sekunden REAL DEFAULT 0, fehler TEXT)")
    db.commit()
    db.close()
    speicher = Speicher(tmp_path / "alt.db", einbetter_name="keiner", dimension=0)
    assert speicher.statistik()["cloud_dateien"] == 0


def test_kaputte_datei_stoppt_den_lauf_nicht(korpus: Path, tmp_path: Path):
    (korpus / "kaputt.pdf").write_bytes(b"%PDF-1.4 das ist kein PDF")
    speicher = Speicher(tmp_path / "i.db", einbetter_name="keiner", dimension=0)
    bericht = indexiere(korpus, speicher, None)
    assert bericht.dateien_fehler == 1 and bericht.dateien_neu == 6
    assert speicher.fehlerliste()[0][0] == "kaputt.pdf"
