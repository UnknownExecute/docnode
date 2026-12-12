"""Duplikate: gleiche Datei, gleicher Text, ähnlicher Text."""

from docnode import duplikate

SATZ = ("Die Wartung der Lüftungsanlage Nummer {n} erfolgt jährlich durch den Fachbetrieb "
        "und wird im Wartungsbuch vermerkt. ")
LANG = "".join(SATZ.format(n=n) for n in range(40))


def eintrag(pfad: str, sha: str, text: str, groesse: int = 1000):
    w = duplikate.woerter(text)
    return (pfad, sha, groesse, duplikate.text_hash(w), duplikate.signatur(w))


def test_vereinheitlichung_und_kurze_texte():
    assert duplikate.woerter("Größe: 15 mm,\nKupfer-Rohr") == ["grösse", "15", "mm", "kupfer", "rohr"]
    assert duplikate.text_hash(["zu", "kurz"]) is None and duplikate.signatur(["zu", "kurz"]) is None
    a, b = duplikate.woerter(LANG), duplikate.woerter(LANG.upper().replace(" ", "\n"))
    assert duplikate.text_hash(a) == duplikate.text_hash(b)
    assert len(duplikate.signatur(a)) == duplikate.HASHES * 4


def test_aehnlichkeit_schaetzt_den_gemeinsamen_anteil():
    a = duplikate.signatur(duplikate.woerter(LANG))
    fast = duplikate.signatur(duplikate.woerter(LANG.replace("Nummer 7 ", "Nummer 700 ")))
    anders = duplikate.signatur(duplikate.woerter("Ganz anderer Text über Rechnungen und Mahnungen. " * 40))
    assert duplikate.aehnlichkeit(a, a) == 1.0
    assert 0.85 < duplikate.aehnlichkeit(a, fast) < 1.0
    assert duplikate.aehnlichkeit(a, anders) < 0.1


def test_gruppen_nach_art():
    halb = LANG[: len(LANG) * 3 // 4] + "Neu ist nur dieser Schluss über die Abrechnung der Anfahrt. " * 6
    eintraege = [
        eintrag("a/original.pdf", "s1", LANG, 5000),
        eintrag("b/kopie.pdf", "s1", LANG, 5000),
        eintrag("b/kopie (2).pdf", "s1", LANG, 5000),
        eintrag("c/vertrag.docx", "s2", "Mietvertrag über die Halle. " * 30),
        eintrag("c/vertrag.pdf", "s3", "MIETVERTRAG über die Halle.\n" * 30),
        eintrag("d/fassung1.txt", "s4", halb),
        eintrag("e/allein.txt", "s5", "Etwas völlig anderes zur Arbeitssicherheit auf der Baustelle. " * 20),
        ("f/bild.jpg", "s6", 100, None, None),
    ]
    gruppen = duplikate.finde_gruppen(eintraege)
    nach_art = {g.art: g for g in gruppen}
    assert [g.art for g in gruppen] == ["inhaltsgleich", "aehnlich"]
    # Die Fassung hängt an der Gruppe der gleichen Dateien: schwächster Zusammenhang zählt
    aehnlich = nach_art["aehnlich"]
    assert set(aehnlich.pfade) == {"a/original.pdf", "b/kopie.pdf", "b/kopie (2).pdf", "d/fassung1.txt"}
    assert 0.5 <= aehnlich.aehnlichkeit < 1 and aehnlich.ueberzaehlig == 10000  # zwei Kopien zu viel
    assert nach_art["inhaltsgleich"].pfade == ("c/vertrag.docx", "c/vertrag.pdf")


def test_gleiche_dateien_zaehlen_den_belegten_platz():
    gruppen = duplikate.finde_gruppen([
        eintrag("a.pdf", "s1", LANG, 5000), eintrag("b.pdf", "s1", LANG, 5000),
        eintrag("c.pdf", "s1", LANG, 5000),
        ("x.jpg", "s9", 300, None, None), ("y.jpg", "s9", 300, None, None),  # ohne Text, gleiche Bytes
        eintrag("z.txt", "s7", "Einzelstück " * 50),
    ])
    assert [(g.art, g.pfade, g.ueberzaehlig) for g in gruppen] == [
        ("gleich", ("a.pdf", "b.pdf", "c.pdf"), 10000), ("gleich", ("x.jpg", "y.jpg"), 300)]


def test_aehnliche_vorlagen_sind_keine_duplikate():
    a = "".join(f"Position {n}: Kupferrohr {n * 3} mm, Menge {n + 2}, Preis {n * 7},90 EUR. " for n in range(60))
    b = "".join(f"Position {n}: Pressfitting {n * 5} mm, Menge {n + 9}, Preis {n * 3},10 EUR. " for n in range(60))
    assert duplikate.finde_gruppen([eintrag("r1.pdf", "s1", a), eintrag("r2.pdf", "s2", b)]) == []
