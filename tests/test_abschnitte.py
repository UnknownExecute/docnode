import pytest

from docnode.abschnitte import bereinige, bilde_abschnitte
from docnode.typen import Seite


def test_bereinige_loest_silbentrennung():
    assert bereinige("Kündi-\ngungsfrist   drei\tMonate") == "Kündigungsfrist drei Monate"


def test_kurzer_text_ergibt_einen_abschnitt_je_seite():
    abschnitte = bilde_abschnitte([Seite(1, "Erste Seite."), Seite(2, ""), Seite(3, "Dritte Seite.")])
    assert [(a.seite, a.position, a.text) for a in abschnitte] == [
        (1, 0, "Erste Seite."), (3, 1, "Dritte Seite.")]


def test_langer_text_wird_geteilt_und_ueberlappt():
    saetze = [f"Satz Nummer {i} steht hier als Beispiel." for i in range(60)]
    abschnitte = bilde_abschnitte([Seite(1, " ".join(saetze))], max_zeichen=300, ueberlappung=80)
    assert len(abschnitte) > 5
    assert all(len(a.text) <= 300 for a in abschnitte)
    gesamt = " ".join(a.text for a in abschnitte)
    assert all(s in gesamt for s in saetze)  # nichts geht verloren
    # der letzte Satz eines Abschnitts taucht im nächsten wieder auf
    letzter = abschnitte[0].text.split("\n")[-1]
    assert letzter in abschnitte[1].text


def test_wort_ohne_leerzeichen_wird_hart_geteilt():
    abschnitte = bilde_abschnitte([Seite(1, "x" * 1000)], max_zeichen=300, ueberlappung=50)
    assert "".join(a.text for a in abschnitte).count("x") >= 1000
    assert all(len(a.text) <= 300 for a in abschnitte)


def test_ueberlappung_muss_kleiner_sein():
    with pytest.raises(ValueError):
        bilde_abschnitte([Seite(1, "a")], max_zeichen=100, ueberlappung=100)
