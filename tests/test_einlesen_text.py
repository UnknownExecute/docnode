from pathlib import Path

from docnode.einlesen import durchlaufe, pruefsumme, zaehle_nicht_unterstuetzt
from docnode.text import braucht_ocr, lies_text
from docnode.typen import Seite


def test_durchlaufe_findet_nur_unterstuetzte_dateien(korpus: Path):
    infos = list(durchlaufe(korpus))
    pfade = [i.rel_pfad for i in infos]
    assert pfade == sorted(pfade) or set(pfade) == {
        "notiz.txt", "preise.xlsx", "rechnung_holz.pdf", "schulung.pptx", "vertraege/Dokument1.docx"}
    assert "programm.exe" not in pfade
    assert not any("geheim" in p for p in pfade)
    assert len(pfade) == 5


def test_metadaten_sind_vollstaendig(korpus: Path):
    info = next(i for i in durchlaufe(korpus) if i.rel_pfad == "notiz.txt")
    assert info.groesse == (korpus / "notiz.txt").stat().st_size
    assert info.sha256 == pruefsumme(korpus / "notiz.txt") and len(info.sha256) == 64
    assert info.rechte.startswith("-r") and ":" in info.besitzer
    assert info.geaendert > 0


def test_nicht_unterstuetzte_werden_gezaehlt(korpus: Path):
    assert zaehle_nicht_unterstuetzt(korpus) == {".exe": 1}


def test_pdf_text_je_seite(korpus: Path):
    seiten = lies_text(korpus / "rechnung_holz.pdf")
    assert len(seiten) == 2
    assert "Sägewerk Tannhuber" in seiten[0].text
    assert "14 Tagen" in seiten[1].text
    assert not braucht_ocr(korpus / "rechnung_holz.pdf", seiten)


def test_docx_mit_tabelle(korpus: Path):
    text = lies_text(korpus / "vertraege" / "Dokument1.docx")[0].text
    assert "Kündigungsfrist" in text and "Monatsmiete | 2.400 Euro" in text


def test_xlsx_und_pptx(korpus: Path):
    assert "Kupferrohr 15 mm | 8.9" in lies_text(korpus / "preise.xlsx")[0].text
    assert "Helmpflicht" in lies_text(korpus / "schulung.pptx")[0].text


def test_textdatei_cp1252(tmp_path: Path):
    pfad = tmp_path / "alt.txt"
    pfad.write_bytes("Größe".encode("cp1252"))
    assert lies_text(pfad)[0].text == "Größe"


def test_braucht_ocr_regeln(tmp_path: Path):
    assert braucht_ocr(Path("foto.JPG"), [])
    assert braucht_ocr(Path("scan.pdf"), [Seite(1, "  \n ")])
    assert braucht_ocr(Path("gemischt.pdf"), [Seite(1, "x" * 500), Seite(2, "")])
    assert not braucht_ocr(Path("brief.docx"), [Seite(1, "")])
