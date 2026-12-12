"""Rechteabgleich: Einstellungen, Übernahme in den Index, Verhalten bei Abbruch.
Der Hilfsprozess ist hier durch kleine Programme ersetzt, die seine Zeilen ausgeben."""

from __future__ import annotations

import base64
import json
import sys
from pathlib import Path

import pytest

from docnode import acl, rechte_leser, rechteabgleich
from docnode.cli import main
from docnode.rechte import AclPruefung, verzeichnis_benutzer
from docnode.speicher import Speicher
from docnode.typen import Abgleichsauftrag, Benutzer, Freigabequelle, Verzeichnisquelle

JEDER, BUCH, ADMINS = "S-1-1-0", "S-1-5-21-1-2-3-1109", "S-1-5-32-544"
S_ANNA, S_DORA = "S-1-5-21-1-2-3-1103", "S-1-5-21-1-2-3-1106"


def nur(*sids: str) -> bytes:
    return acl.baue(ADMINS, [(acl.ERLAUBEN, 0, 0x1200A9, sid) for sid in sids])


def b64(daten: bytes) -> str:
    return base64.b64encode(daten).decode()


def ersatz(tmp_path: Path, zeilen: list[dict], *, code: int = 0, name: str = "leser.py") -> list[str]:
    """Ein Programm, das wie der Hilfsprozess Zeilen ausgibt und den Auftrag mitschreibt."""
    programm = tmp_path / name
    programm.write_text(
        "import json, os, sys\n"
        f"open({str(tmp_path / 'auftrag.json')!r}, 'w').write(sys.stdin.read())\n"
        f"open({str(tmp_path / 'kennwort.txt')!r}, 'w').write(os.environ.get('DOCNODE_DIENSTKONTO_KENNWORT', ''))\n"
        f"for zeile in {zeilen!r}:\n    print(json.dumps(zeile))\n"
        f"sys.stderr.write('letzte Meldung\\n')\nsys.exit({code})\n", encoding="utf-8")
    return [sys.executable, str(programm)]


AUFTRAG = Abgleichsauftrag(
    konto="leser", domaene="firma.test",
    freigaben=(Freigabequelle("daten", "fs1", "Daten", "jeder"),),
    verzeichnis=Verzeichnisquelle("dc1", "DC=firma,DC=test"))

VOLL = [
    {"art": "pfad", "kennung": "daten", "pfad": "", "daten": b64(nur(JEDER))},
    {"art": "pfad", "kennung": "daten", "pfad": "Buchhaltung/", "daten": b64(nur(BUCH))},
    {"art": "pfad", "kennung": "daten", "pfad": "Buchhaltung/Bilanz.txt", "daten": b64(nur(BUCH))},
    {"art": "pfad", "kennung": "daten", "pfad": "Hausordnung.txt", "daten": b64(nur(JEDER))},
    {"art": "pfad", "kennung": "fremd", "pfad": "x.txt", "daten": b64(nur(JEDER))},  # nicht im Auftrag
    {"art": "freigabe_ende", "kennung": "daten", "pfade": 4, "fehler": 1, "sekunden": 0.5},
    {"art": "konto", "name": "Anna", "sid": S_ANNA, "gruppen": [BUCH, JEDER], "aktiv": True},
    {"art": "konto", "name": "dora", "sid": S_DORA, "gruppen": [JEDER], "aktiv": True},
    {"art": "konten_ende", "vollstaendig": True},
]


@pytest.fixture
def speicher(tmp_path: Path):
    s = Speicher(tmp_path / "index.db", einbetter_name="keiner", mehrere_threads=True)
    yield s
    s.schliessen()


def test_abgleich_schreibt_rechte_und_konten(speicher: Speicher, tmp_path: Path):
    ergebnis = rechteabgleich.gleiche_ab(speicher, AUFTRAG, "geheim", befehl=ersatz(tmp_path, VOLL),
                                         uhr=lambda: 5000.0)
    assert ergebnis.in_ordnung, ergebnis.fehler
    assert ergebnis.freigaben["daten"] == {
        "pfade": 4, "geaendert": 4, "entfernt": 0, "verschiedene": 2, "sekunden": 0.5,
        "nicht_lesbar": 1, "freigaberechte": "von Hand: jeder"}
    assert (ergebnis.konten, ergebnis.konten_gesperrt, ergebnis.konten_entfernt) == (2, 0, 0)
    regel = AclPruefung(speicher)
    anna, dora = (verzeichnis_benutzer(speicher, n) for n in ("anna", "dora"))
    assert regel.darf_lesen(anna, "daten/Buchhaltung/Bilanz.txt")
    assert not regel.darf_lesen(dora, "daten/Buchhaltung/Bilanz.txt")
    assert regel.darf_lesen(dora, "daten/Hausordnung.txt")
    assert speicher.pfadrechte(["fremd/x.txt"]) == {}
    assert speicher.pfadrechte(["daten/Hausordnung.txt"])["daten/Hausordnung.txt"].gelesen == 5000.0
    # Der Auftrag geht ohne Kennwort an den Hilfsprozess, das Kennwort nur über die Umgebung.
    auftrag = json.loads((tmp_path / "auftrag.json").read_text())
    assert auftrag["konto"] == "leser" and "geheim" not in json.dumps(auftrag)
    assert rechte_leser.auftrag_aus_json(auftrag) == AUFTRAG
    assert (tmp_path / "kennwort.txt").read_text() == "geheim"
    assert "geheim" not in Path(speicher.pfad).read_bytes().decode("latin-1")


def test_zweiter_lauf_ersetzt_entfernt_und_sperrt(speicher: Speicher, tmp_path: Path):
    rechteabgleich.gleiche_ab(speicher, AUFTRAG, "x", befehl=ersatz(tmp_path, VOLL), uhr=lambda: 5000.0)
    neu = [
        {"art": "pfad", "kennung": "daten", "pfad": "", "daten": b64(nur(JEDER))},
        {"art": "pfad", "kennung": "daten", "pfad": "Hausordnung.txt", "daten": b64(nur(BUCH))},
        {"art": "freigabe_ende", "kennung": "daten", "pfade": 2, "fehler": 0, "sekunden": 0.1},
        {"art": "konto", "name": "dora", "sid": S_DORA, "gruppen": [JEDER], "aktiv": True},
        {"art": "konten_ende", "vollstaendig": True},
    ]
    ergebnis = rechteabgleich.gleiche_ab(speicher, AUFTRAG, "x", befehl=ersatz(tmp_path, neu),
                                         uhr=lambda: 6000.0)
    z = ergebnis.freigaben["daten"]
    assert (z["pfade"], z["geaendert"], z["entfernt"]) == (2, 1, 2)
    assert ergebnis.konten_entfernt == 1                       # anna steht nicht mehr im Verzeichnis
    assert not verzeichnis_benutzer(speicher, "anna").sid
    regel = AclPruefung(speicher)
    assert not regel.darf_lesen(verzeichnis_benutzer(speicher, "dora"), "daten/Hausordnung.txt")
    assert speicher.pfadrechte(["daten/Buchhaltung/Bilanz.txt"]) == {}


def test_genannte_konten_sperren_keine_anderen(speicher: Speicher, tmp_path: Path):
    speicher.setze_verzeichniskonto(Benutzer("anna", (JEDER,), "domaene", S_ANNA), True, 1000.0)
    zeilen = [{"art": "konto", "name": "dora", "sid": S_DORA, "gruppen": [JEDER], "aktiv": False},
              {"art": "konten_ende", "vollstaendig": False}]
    ergebnis = rechteabgleich.gleiche_ab(speicher, AUFTRAG, "x", befehl=ersatz(tmp_path, zeilen))
    assert ergebnis.konten_gesperrt == 1 and ergebnis.konten_entfernt == 0
    assert verzeichnis_benutzer(speicher, "anna").sid and not verzeichnis_benutzer(speicher, "dora").sid


def test_abgebrochene_freigabe_behaelt_den_alten_stand(speicher: Speicher, tmp_path: Path):
    rechteabgleich.gleiche_ab(speicher, AUFTRAG, "x", befehl=ersatz(tmp_path, VOLL), uhr=lambda: 5000.0)
    halb = [
        {"art": "pfad", "kennung": "daten", "pfad": "", "daten": b64(nur(JEDER))},
        {"art": "pfad", "kennung": "daten", "pfad": "Buchhaltung/Bilanz.txt", "daten": b64(nur(JEDER))},
        {"art": "fehler", "bereich": "daten", "meldung": "Lesen abgebrochen"},
    ]
    ergebnis = rechteabgleich.gleiche_ab(speicher, AUFTRAG, "x", befehl=ersatz(tmp_path, halb),
                                         uhr=lambda: 6000.0)
    assert not ergebnis.in_ordnung and "daten" not in ergebnis.freigaben
    assert ergebnis.fehler == ["daten: Lesen abgebrochen"]
    stand = speicher.pfadrechte(["daten/Buchhaltung/Bilanz.txt"])["daten/Buchhaltung/Bilanz.txt"]
    assert stand.gelesen == 5000.0 and acl.lies(stand.daten).eintraege[0].sid == BUCH
    assert speicher.db.execute("SELECT COUNT(*) FROM pfad_rechte_neu").fetchone()[0] == 0
    # Mit Höchstalter werden die alten Rechte unsichtbar, statt falsch zu gelten.
    anna = verzeichnis_benutzer(speicher, "anna")
    assert AclPruefung(speicher).darf_lesen(anna, "daten/Buchhaltung/Bilanz.txt")
    assert not AclPruefung(speicher, hoechstalter=600, uhr=lambda: 6000.0).darf_lesen(
        anna, "daten/Buchhaltung/Bilanz.txt")


def test_absturz_und_unlesbare_zeilen_werden_gemeldet(speicher: Speicher, tmp_path: Path):
    befehl = ersatz(tmp_path, [{"art": "pfad", "kennung": "daten"}, {"ohne": "art"}], code=3)
    ergebnis = rechteabgleich.gleiche_ab(speicher, AUFTRAG, "x", befehl=befehl)
    assert len([f for f in ergebnis.fehler if "nicht lesbar" in f]) == 2
    assert "Hilfsprozess: letzte Meldung" in ergebnis.fehler
    assert "daten: nicht vollständig gelesen, der alte Stand bleibt" in ergebnis.fehler


def test_freigaberechte_vom_server_oder_gar_nicht(speicher: Speicher, tmp_path: Path):
    auftrag = Abgleichsauftrag("leser", "firma.test", (Freigabequelle("daten", "fs1", "Daten"),))
    zeilen = [VOLL[0], VOLL[3],
              {"art": "freigaberechte", "kennung": "daten", "daten": b64(nur(BUCH))},
              {"art": "freigabe_ende", "kennung": "daten", "pfade": 2, "fehler": 0, "sekunden": 0.1}]
    ergebnis = rechteabgleich.gleiche_ab(speicher, auftrag, "x", befehl=ersatz(tmp_path, zeilen))
    assert ergebnis.freigaben["daten"]["freigaberechte"] == "vom Server gelesen"
    dora = Benutzer("dora", (JEDER,), "domaene", S_DORA)
    anna = Benutzer("anna", (JEDER, BUCH), "domaene", S_ANNA)
    assert AclPruefung(speicher).darf_lesen(anna, "daten/Hausordnung.txt")
    assert not AclPruefung(speicher).darf_lesen(dora, "daten/Hausordnung.txt")

    andere = Abgleichsauftrag("leser", "firma.test", (Freigabequelle("neu", "fs1", "Neu"),))
    zeilen = [{"art": "pfad", "kennung": "neu", "pfad": "", "daten": b64(nur(JEDER))},
              {"art": "pfad", "kennung": "neu", "pfad": "a.txt", "daten": b64(nur(JEDER))},
              {"art": "fehler", "bereich": "neu", "meldung": "Freigaberechte nicht lesbar"},
              {"art": "freigabe_ende", "kennung": "neu", "pfade": 2, "fehler": 0, "sekunden": 0.1}]
    ergebnis = rechteabgleich.gleiche_ab(speicher, andere, "x", befehl=ersatz(tmp_path, zeilen, name="b.py"))
    assert ergebnis.freigaben["neu"]["freigaberechte"] == "nicht gelesen" and not ergebnis.in_ordnung
    assert not AclPruefung(speicher).darf_lesen(dora, "neu/a.txt")  # ohne Freigaberechte kein Treffer


def test_grosse_freigabe_geht_in_stapeln_in_den_index(speicher: Speicher, tmp_path: Path, monkeypatch):
    monkeypatch.setattr(rechteabgleich, "_STAPEL", 7)
    zeilen = [{"art": "pfad", "kennung": "daten", "pfad": "", "daten": b64(nur(JEDER))}]
    zeilen += [{"art": "pfad", "kennung": "daten", "pfad": f"d{n}.txt", "daten": b64(nur(JEDER))}
               for n in range(40)]
    zeilen.append({"art": "freigabe_ende", "kennung": "daten", "pfade": 41, "fehler": 0, "sekunden": 1})
    ergebnis = rechteabgleich.gleiche_ab(speicher, AUFTRAG, "x", befehl=ersatz(tmp_path, zeilen))
    assert ergebnis.freigaben["daten"]["pfade"] == 41 and ergebnis.freigaben["daten"]["verschiedene"] == 1
    assert len(speicher.pfadrechte([f"daten/d{n}.txt" for n in range(40)])) == 40
    assert speicher.rechteuebersicht()["pfade"] == 41


# --- Einstellungen -----------------------------------------------------------------

EINSTELLUNGEN = """
konto = "leser"
domaene = "firma.test"
kennwort_datei = "kennwort.txt"

[verzeichnis]
server = "dc1.firma.test"
basis = "DC=firma,DC=test"
zusatz_sids = ["S-1-5-32-545"]

[[freigabe]]
kennung = "daten"
server = "fs1.firma.test"
freigabe = "Daten"

[[freigabe]]
kennung = "archiv"
server = "fs1.firma.test"
freigabe = "Archiv$"
freigaberechte = "jeder"
"""


def test_einstellungen_lesen(tmp_path: Path, monkeypatch):
    datei = tmp_path / "rechte.toml"
    datei.write_text(EINSTELLUNGEN, encoding="utf-8")
    auftrag, kennwort_datei = rechteabgleich.lade_einstellungen(datei)
    assert auftrag.konto == "leser" and auftrag.domaene == "firma.test"
    assert auftrag.freigaben == (Freigabequelle("daten", "fs1.firma.test", "Daten"),
                                 Freigabequelle("archiv", "fs1.firma.test", "Archiv$", "jeder"))
    assert auftrag.verzeichnis == Verzeichnisquelle("dc1.firma.test", "DC=firma,DC=test",
                                                    zusatz_sids=("S-1-5-32-545",))
    assert rechte_leser.erlaubte_rechner(auftrag) == {"fs1.firma.test": {445}, "dc1.firma.test": {636}}
    assert kennwort_datei == tmp_path / "kennwort.txt"
    monkeypatch.delenv(rechte_leser.KENNWORT_VARIABLE, raising=False)
    with pytest.raises(rechteabgleich.EinstellungsFehler):
        rechteabgleich.lies_kennwort(kennwort_datei)
    kennwort_datei.write_text("aus der Datei\n", encoding="utf-8")
    assert rechteabgleich.lies_kennwort(kennwort_datei) == "aus der Datei"
    monkeypatch.setenv(rechte_leser.KENNWORT_VARIABLE, "aus der Umgebung")
    assert rechteabgleich.lies_kennwort(kennwort_datei) == "aus der Umgebung"


@pytest.mark.parametrize("text", [
    'konto = "a"\ndomaene = "b"\nkennwort = "geheim"\n[[freigabe]]\nkennung="d"\nserver="s"\nfreigabe="f"',
    'konto = "a"\ndomaene = "b"',                                                   # nichts zu lesen
    'domaene = "b"\n[[freigabe]]\nkennung="d"\nserver="s"\nfreigabe="f"',           # Konto fehlt
    'konto = "a"\ndomaene = "b"\n[[freigabe]]\nkennung="d/x"\nserver="s"\nfreigabe="f"',
    'konto = "a"\ndomaene = "b"\n[[freigabe]]\nkennung="d"\nserver="s"\nfreigabe="f"\nfreigaberechte="egal"',
    'konto = "a"\ndomaene = "b"\n[[freigabe]]\nkennung="d"\nserver="s"\nfreigabe="f"\n'
    '[[freigabe]]\nkennung="d"\nserver="s"\nfreigabe="g"',
    "kein toml [",
])
def test_einstellungen_mit_fehlern(tmp_path: Path, text: str):
    datei = tmp_path / "rechte.toml"
    datei.write_text(text, encoding="utf-8")
    with pytest.raises(rechteabgleich.EinstellungsFehler):
        rechteabgleich.lade_einstellungen(datei)


# --- Befehl und Hilfsprozess ----------------------------------------------------------

def test_befehl_meldet_fehlende_angaben(tmp_path: Path, capsys, monkeypatch):
    monkeypatch.delenv(rechte_leser.KENNWORT_VARIABLE, raising=False)
    datei = tmp_path / "rechte.toml"
    datei.write_text(EINSTELLUNGEN, encoding="utf-8")
    assert main(["rechte-abgleich", "--db", str(tmp_path / "fehlt.db"), "--einstellungen", str(datei)]) == 2
    assert "nicht gefunden" in capsys.readouterr().err
    Speicher(tmp_path / "index.db", einbetter_name="keiner").schliessen()
    assert main(["rechte-abgleich", "--db", str(tmp_path / "index.db"), "--einstellungen", str(datei)]) == 2
    assert "Kennwortdatei" in capsys.readouterr().err


def test_befehl_mit_unerreichbarem_server(tmp_path: Path, capsys, monkeypatch):
    """Der echte Hilfsprozess gegen einen Port auf dem eigenen Rechner, an dem nichts lauscht:
    Der Befehl meldet den Fehler, endet mit 1 und lässt den Index, wie er war."""
    pytest.importorskip("smbprotocol")
    pytest.importorskip("ldap3")
    datei = tmp_path / "rechte.toml"
    datei.write_text('konto = "leser"\ndomaene = "firma.test"\n[[freigabe]]\nkennung = "daten"\n'
                     'server = "127.0.0.1"\nfreigabe = "Daten"\nport = 1\n', encoding="utf-8")
    db = tmp_path / "index.db"
    speicher = Speicher(db, einbetter_name="keiner")
    speicher.setze_pfadrechte("daten/", {"daten/": nur(JEDER)}, 1000.0)
    speicher.schliessen()
    monkeypatch.setenv(rechte_leser.KENNWORT_VARIABLE, "x")
    assert main(["rechte-abgleich", "--db", str(db), "--einstellungen", str(datei)]) == 1
    assert "nicht erreichbar" in capsys.readouterr().err
    speicher = Speicher(db, nur_lesen=True)
    assert speicher.pfadrechte(["daten/"])["daten/"].gelesen == 1000.0
    speicher.schliessen()


def test_hilfsprozess_ohne_kennwort_oder_auftrag(monkeypatch, capsys):
    import io

    monkeypatch.delenv(rechte_leser.KENNWORT_VARIABLE, raising=False)
    monkeypatch.setattr(sys, "stdin", io.StringIO('{"konto": "a", "domaene": "b"}'))
    assert rechte_leser.main() == 2
    assert "Kein Kennwort" in capsys.readouterr().err
    monkeypatch.setenv(rechte_leser.KENNWORT_VARIABLE, "x")
    monkeypatch.setattr(sys, "stdin", io.StringIO("kein json"))
    assert rechte_leser.main() == 2
