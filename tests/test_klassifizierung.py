"""Stufen, Regeln, Vorschlag und Vergleich mit bestätigten Dokumenten."""

import numpy as np
import pytest

from docnode import klassifizierung as kl
from docnode import personendaten
from docnode.speicher import Speicher
from docnode.typen import Benutzer, Einstufung, Seite

S = kl.STANDARD
OHNE = ["Keine Regel trifft zu (Standardstufe)"]


def vorschlag(pfad: str, text: str = ""):
    seiten = [Seite(1, text)]
    return kl.schlage_vor(S, pfad, seiten, personendaten.finde(seiten), kl.finde_kennzeichnung(S, seiten))


def test_standardstufe_wenn_nichts_greift():
    assert vorschlag("Organisation/Checkliste.docx", "Filter tauschen") == ("intern", OHNE)


@pytest.mark.parametrize("pfad, stufe", [
    ("Personal/Urlaub.xlsx", "streng_vertraulich"),
    ("Ablage/Lohnzettel_2024.pdf", "streng_vertraulich"),
    ("Verträge/Mietvertrag_Halle.pdf", "vertraulich"),
    ("korpus/Buchhaltung/2024/x.pdf", "vertraulich"),
    ("Marketing/Flyer.pdf", "oeffentlich"),
    ("Organisation/Kundendienst/plan.txt", "intern"),  # „kunden“ nur als ganzes Wort
    ("Technik/Steuerung_Heizkreis.pdf", "intern"),  # „steuer“ nur als ganzes Wort
])
def test_pfadregeln(pfad, stufe):
    assert vorschlag(pfad)[0] == stufe


def test_hoechste_stimme_gewinnt_und_nennt_ihre_gruende():
    stufe, gruende = vorschlag("Marketing/alt.txt", "Arbeitsvertrag\nBruttolohn 3.120,00 EUR")
    assert stufe == "streng_vertraulich"
    assert gruende == ["Text enthält „Arbeitsvertrag“", "Enthält: Lohn oder Gehalt"]


def test_personendaten_heben_an():
    assert vorschlag("x/a.txt", "geboren am 14.07.1996")[0] == "vertraulich"
    assert vorschlag("x/a.txt", "Krankmeldung bis 10.03.")[0] == "streng_vertraulich"
    assert vorschlag("x/a.txt", "Tel. 07243 555 01-0")[0] == "intern"  # Kontaktdaten allein nicht


def test_kennzeichnung_nur_in_kurzen_zeilen():
    assert kl.finde_kennzeichnung(S, [Seite(1, "x"), Seite(2, "STRENG VERTRAULICH – nur GF")]) == \
        ("streng_vertraulich", 2)
    lang = "Der Arbeitnehmer hat über alle Geschäfts- und Betriebsgeheimnisse Stillschweigen zu bewahren, vertraulich."
    assert kl.finde_kennzeichnung(S, [Seite(1, lang)]) is None
    assert kl.finde_kennzeichnung(S, [Seite(1, "Das ist nicht-öffentlich")]) is None
    stufe, gruende = vorschlag("x/a.txt", "Personalakt · vertraulich")
    assert stufe == "vertraulich" and "Kennzeichnung im Dokument" in gruende[0]


def test_schema_hin_und_zurueck_und_neue_stufen():
    assert kl.aus_dict(kl.als_dict(S)) == S
    daten = kl.als_dict(S)
    daten["stufen"][0]["name"] = "Frei verfügbar"
    daten["stufen"].append({"name": "Geheim (Vorstand)"})
    schema = kl.aus_dict(daten)
    assert schema.stufen[0].kennung == "oeffentlich" and schema.name("oeffentlich") == "Frei verfügbar"
    assert schema.stufen[-1].kennung == "geheim_vorstand"
    assert schema.rang("geheim_vorstand") == 4 and schema.rang(None) == -1
    assert kl.regelstand(schema) != kl.regelstand(S)


@pytest.mark.parametrize("aenderung, teil", [
    (lambda d: d.update(stufen=d["stufen"][:1]), "mindestens zwei"),
    (lambda d: d["stufen"].append({"name": "INTERN"}), "zweimal"),
    (lambda d: d.update(standard="gibtsnicht"), "Standardstufe"),
    (lambda d: d["stufen"].pop(), "unbekannte Stufe"),
    (lambda d: d["regeln"].append({"art": "wetter", "woerter": ["x"], "stufe": "intern"}), "Regelart"),
    (lambda d: d["regeln"].append({"art": "personendaten", "woerter": ["schuhgroesse"], "stufe": "intern"}),
     "Unbekannte Art"),
    (lambda d: d["stufen"].append({"name": ""}), "Namen"),
])
def test_schema_fehler(aenderung, teil):
    daten = kl.als_dict(S)
    aenderung(daten)
    with pytest.raises(kl.SchemaFehler, match=teil):
        kl.aus_dict(daten)


def test_vergebene_stufe_bleibt(tmp_path):
    speicher = Speicher(tmp_path / "i.db")
    assert kl.lies(speicher) == S
    speicher.schreibe_einstufung(Einstufung("ordner", "korpus/Personal", "streng_vertraulich", "eva", 1.0))
    daten = kl.als_dict(S)
    daten["stufen"].pop()
    daten["regeln"] = [r for r in daten["regeln"] if r["stufe"] != "streng_vertraulich"]
    with pytest.raises(kl.SchemaFehler, match="„streng vertraulich“ \\(1 Einstufungen\\)"):
        kl.schreibe(speicher, kl.aus_dict(daten))
    speicher.schreibe_einstufung(Einstufung("ordner", "korpus/Personal", None, "eva", 2.0))
    kl.schreibe(speicher, kl.aus_dict(daten))
    assert len(kl.lies(speicher).stufen) == 3


def _einheit(*werte):
    v = np.array(werte, dtype=np.float32)
    return v / np.linalg.norm(v)


def test_stimme_der_nachbarn():
    bestaetigt = np.vstack([_einheit(1, 0, 0), _einheit(0.95, 0.3, 0), _einheit(0, 1, 0)])
    stufen = ["vertraulich", "vertraulich", "oeffentlich"]
    pfade = ["a/eins.pdf", "a/zwei.pdf", "b/drei.pdf"]
    stufe, grund = kl.stimme_der_nachbarn(S, _einheit(1, 0.1, 0), bestaetigt, stufen, pfade)
    assert stufe == "vertraulich" and "eins.pdf" in grund and "%" in grund
    assert kl.stimme_der_nachbarn(S, _einheit(0, 0, 1), bestaetigt, stufen, pfade) is None  # nichts nah genug
    assert kl.stimme_der_nachbarn(S, _einheit(1, 0, 0), np.zeros((0, 3)), [], []) is None
    # Gleichstand: die höhere Stufe
    gleich = np.vstack([_einheit(1, 0, 0), _einheit(1, 0.01, 0)])
    assert kl.stimme_der_nachbarn(S, _einheit(1, 0, 0), gleich, ["intern", "vertraulich"], ["x", "y"])[0] == \
        "vertraulich"


def test_modell_hebt_an_und_senkt_nie_ab():
    regel = ("vertraulich", ["Pfad enthält „buchhaltung“"])
    assert kl.verbinde(S, *regel, None) == regel
    assert kl.verbinde(S, *regel, ("streng_vertraulich", "Ähnlich …")) == ("streng_vertraulich", ["Ähnlich …"])
    assert kl.verbinde(S, *regel, ("intern", "Ähnlich …")) == regel
    assert kl.verbinde(S, *regel, ("oeffentlich", "Ähnlich …")) == regel
    # Ohne Regel ersetzt das Modell die Standardstufe, aber nie nach unten.
    assert kl.verbinde(S, "intern", OHNE, ("vertraulich", "Ähnlich …")) == ("vertraulich", ["Ähnlich …"])
    assert kl.verbinde(S, "intern", OHNE, ("oeffentlich", "Ähnlich …")) == ("intern", OHNE)
    assert kl.verbinde(S, *regel, ("vertraulich", "Ähnlich …"))[1] == regel[1] + ["Ähnlich …"]
    assert Benutzer("x").name == "x"
