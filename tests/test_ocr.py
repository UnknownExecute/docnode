from pathlib import Path

from conftest import braucht_ocr, schreibe_scan_pdf, schreibe_text_pdf, zeichne_bild

from docnode import ocr
from docnode.text import braucht_ocr as text_braucht_ocr
from docnode.text import lies_text

pytestmark = braucht_ocr

TEXT = "Wartungsvertrag Heizungsanlage\nJährliche Überprüfung im Oktober\nKündigung schriftlich"


def test_scan_pdf_hat_keine_textschicht_und_wird_erkannt(tmp_path: Path):
    pfad = tmp_path / "scan.pdf"
    schreibe_scan_pdf(pfad, [TEXT, "Zweite Seite mit dem Wort Gewährleistung"])
    vorher = lies_text(pfad)
    assert text_braucht_ocr(pfad, vorher)
    seiten, ocr_seiten = ocr.ocr(pfad, vorher)
    assert ocr_seiten == 2 and len(seiten) == 2
    assert "Wartungsvertrag" in seiten[0].text and "Überprüfung" in seiten[0].text
    assert "Gewährleistung" in seiten[1].text


def test_bild_wird_erkannt(tmp_path: Path):
    pfad = tmp_path / "foto.png"
    zeichne_bild(TEXT).save(pfad, dpi=(200, 200))
    seiten, ocr_seiten = ocr.ocr(pfad)
    assert ocr_seiten == 1 and "Heizungsanlage" in seiten[0].text


def test_ocr_veraendert_die_quelle_nicht(tmp_path: Path):
    pfad = tmp_path / "scan.pdf"
    schreibe_scan_pdf(pfad, [TEXT])
    vorher = (pfad.read_bytes(), pfad.stat().st_mtime_ns, sorted(p.name for p in tmp_path.iterdir()))
    ocr.ocr(pfad, lies_text(pfad))
    assert vorher == (pfad.read_bytes(), pfad.stat().st_mtime_ns, sorted(p.name for p in tmp_path.iterdir()))


def test_gemischtes_pdf_behaelt_vorhandenen_text(tmp_path: Path):
    from pypdf import PdfReader, PdfWriter

    schreibe_text_pdf(tmp_path / "a.pdf", ["Seite mit echter Textschicht und genug Zeichen darin."])
    schreibe_scan_pdf(tmp_path / "b.pdf", [TEXT])
    schreiber = PdfWriter()
    for name in ("a.pdf", "b.pdf"):
        schreiber.add_page(PdfReader(tmp_path / name).pages[0])
    pfad = tmp_path / "gemischt.pdf"
    with open(pfad, "wb") as f:
        schreiber.write(f)
    seiten, ocr_seiten = ocr.ocr(pfad, lies_text(pfad))
    assert ocr_seiten == 1
    assert "echter Textschicht" in seiten[0].text
    assert "Wartungsvertrag" in seiten[1].text


def test_mehrere_dateien_parallel_in_der_reihenfolge_der_auftraege(tmp_path: Path):
    worte = ["Gewährleistung", "Heizkessel", "Lieferschein", "Mahnung", "Kostenvoranschlag"]
    auftraege = []
    for i, wort in enumerate(worte):
        pfad = tmp_path / f"scan_{i}.pdf"
        schreibe_scan_pdf(pfad, [f"Dokument {wort}"])
        auftraege.append((pfad, lies_text(pfad)))
    foto = tmp_path / "foto.png"
    zeichne_bild("Foto vom Typenschild").save(foto, dpi=(200, 200))
    auftraege.append((foto, []))
    kaputt = tmp_path / "kaputt.pdf"
    kaputt.write_bytes(b"%PDF-1.4 das ist kein PDF")
    auftraege.insert(2, (kaputt, []))

    ergebnisse = ocr.ocr_parallel(auftraege, kerne=4)
    assert len(ergebnisse) == 7
    assert ergebnisse[2].fehler and ergebnisse[2].seiten == []  # Fehler stoppt die anderen nicht
    gute = ergebnisse[:2] + ergebnisse[3:6]
    for wort, ergebnis in zip(worte, gute):
        assert ergebnis.fehler is None and ergebnis.ocr_seiten == 1 and ergebnis.sekunden > 0
        assert wort in ergebnis.seiten[0].text
    assert "Typenschild" in ergebnisse[6].seiten[0].text


def test_kernbudget_gibt_nie_mehr_als_vorhanden():
    import threading
    import time

    budget = ocr._Kernbudget(3)
    assert budget.nimm(8) == 3  # ein langes PDF bekommt höchstens alle Kerne
    budget.gib(3)
    belegt = hoechstens = 0
    sperre = threading.Lock()

    def arbeite(bedarf):
        nonlocal belegt, hoechstens
        n = budget.nimm(bedarf)
        with sperre:
            belegt += n
            hoechstens = max(hoechstens, belegt)
        time.sleep(0.01)
        with sperre:
            belegt -= n
        budget.gib(n)

    faeden = [threading.Thread(target=arbeite, args=(b,)) for b in [1, 2, 3, 1, 1, 2, 3, 1]]
    for f in faeden:
        f.start()
    for f in faeden:
        f.join(timeout=10)
    assert hoechstens <= 3 and belegt == 0
