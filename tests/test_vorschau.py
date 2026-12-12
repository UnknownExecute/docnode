"""Vorschau: Seitentext zusammensetzen, Fundstelle und Suchwörter markieren."""

from __future__ import annotations

from docnode import vorschau
from docnode.abschnitte import bilde_abschnitte
from docnode.typen import IndexAbschnitt, Seite


def als_index(abschnitte, start_id=10):
    return [IndexAbschnitt(start_id + i, a.seite, a.position, a.text) for i, a in enumerate(abschnitte)]


def test_dateiart_seitenwort_original():
    assert vorschau.dateiart("k/Verträge/Miete.PDF") == "pdf"
    assert vorschau.dateiart("k/ordner.v2/ohne_endung") == ""
    assert [vorschau.seitenwort(a) for a in ("pdf", "xlsx", "pptx", "docx", "txt", "jpg")] == [
        "Seite", "Blatt", "Folie", None, None, "Seite"]
    assert [vorschau.original_art(a) for a in ("pdf", "png", "jpeg", "tiff", "docx")] == [
        "pdf", "bild", "bild", None, None]


def test_suchwoerter_wie_im_volltext():
    assert vorschau.suchwoerter("Wann ist die Kündigungsfrist der Halle 12?") == [
        ("kundigungsfrist", True), ("halle", True), ("12", False)]
    assert vorschau.suchwoerter("der die das") != []  # nur Stoppwörter: lieber die als nichts


def test_marken_wortanfang_gross_klein_umlaute():
    text = "Die Kündigungsfristen stehen in § 7. kundigung per Brief, Halle 12, nicht 123."
    marken = vorschau.finde_marken(text, "kündigung halle 12")
    assert [text[a:b] for a, b in marken] == ["Kündigungsfristen", "kundigung", "Halle", "12"]
    assert vorschau.finde_marken(text, "") == []
    assert vorschau.finde_marken("Der Mietvertrag", "vertrag") == []  # Wortende zählt nicht


def test_zusammensetzen_entfernt_die_ueberlappung():
    saetze = [f"Satz Nummer {i} handelt von Thema {i} und ist ziemlich lang geraten." for i in range(60)]
    text = "\n".join(saetze)
    abschnitte = als_index(bilde_abschnitte([Seite(1, text)]))
    assert len(abschnitte) > 2
    ganz, bereiche = vorschau.setze_zusammen(abschnitte)
    assert ganz == text
    for a in abschnitte:
        von, bis = bereiche[a.id]
        assert ganz[von:bis] == a.text


def test_zusammensetzen_ohne_ueberlappung_und_leer():
    a = [IndexAbschnitt(1, 1, 0, "Erster Teil."), IndexAbschnitt(2, 1, 1, "Zweiter Teil.")]
    ganz, bereiche = vorschau.setze_zusammen(a)
    assert ganz == "Erster Teil.\nZweiter Teil."
    assert ganz[slice(*bereiche[2])] == "Zweiter Teil."
    assert vorschau.setze_zusammen([]) == ("", {})


def test_zufaellig_gleiche_buchstaben_sind_keine_ueberlappung():
    a = [IndexAbschnitt(1, 1, 0, "Rechnung an Meier"), IndexAbschnitt(2, 1, 1, "er zahlt\nspäter")]
    assert vorschau.setze_zusammen(a)[0] == "Rechnung an Meier\ner zahlt\nspäter"


def test_ausschnitt_liegt_um_das_erste_suchwort():
    text = "Einleitung. " * 40 + "Die Kündigungsfrist beträgt sechs Monate. " + "Schluss. " * 40
    stueck, marken = vorschau.ausschnitt_mit_marken(text, "Kündigungsfrist")
    assert stueck.startswith("… ") and stueck.endswith(" …") and len(stueck) <= 290
    assert [stueck[a:b] for a, b in marken] == ["Kündigungsfrist"]


def test_ausschnitt_ohne_suchwort_beginnt_vorn():
    stueck, marken = vorschau.ausschnitt_mit_marken("Kurzer Text\n\nmit Umbruch.", "Heizung")
    assert stueck == "Kurzer Text mit Umbruch." and marken == []


def test_baue_seite():
    abschnitte = [IndexAbschnitt(7, 2, 3, "Vertragsdauer"), IndexAbschnitt(8, 2, 4, "Die Kündigungsfrist ist lang.")]
    seite = vorschau.baue_seite(abschnitte, 8, "kündigungsfrist")
    assert seite["text"] == "Vertragsdauer\nDie Kündigungsfrist ist lang."
    assert seite["text"][slice(*seite["fundstelle"])] == "Die Kündigungsfrist ist lang."
    assert [seite["text"][a:b] for a, b in seite["marken"]] == ["Kündigungsfrist"]
    ohne = vorschau.baue_seite(abschnitte, 99, None)
    assert ohne["fundstelle"] is None and ohne["marken"] == []
