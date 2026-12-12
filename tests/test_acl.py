"""Windows-Zugriffslisten zerlegen und auswerten."""

from __future__ import annotations

import pytest

from docnode import acl
from docnode.acl import ERLAUBEN, GEERBT, NUR_FUER_KINDER, VERWEIGERN

ADMINS = "S-1-5-32-544"
ANNA = "S-1-5-21-1-2-3-1103"
BERND = "S-1-5-21-1-2-3-1104"
BUCHHALTUNG = "S-1-5-21-1-2-3-1109"
PRAKTIKANTEN = "S-1-5-21-1-2-3-1110"
LESEN_AUSFUEHREN = 0x1200A9
VOLL = 0x1F01FF


def beschreibung(eintraege, besitzer=ADMINS):
    return acl.lies(acl.baue(besitzer, eintraege))


def test_lies_zerlegt_besitzer_und_eintraege():
    b = beschreibung([(VERWEIGERN, 0, 0x116, PRAKTIKANTEN), (ERLAUBEN, GEERBT, LESEN_AUSFUEHREN, BUCHHALTUNG)],
                     besitzer=ANNA)
    assert b.besitzer == ANNA
    assert [(e.art, e.schalter, e.maske, e.sid) for e in b.eintraege] == [
        (VERWEIGERN, 0, 0x116, PRAKTIKANTEN), (ERLAUBEN, GEERBT, LESEN_AUSFUEHREN, BUCHHALTUNG)]


def test_lies_echte_beschreibung_von_samba():
    # Über SMB von Samba 4.19 gelesen: O:BAG:DUD:AI(D;ID;0x1200a9;;;…-1110)(A;ID;FA;;;BA)(A;ID;0x1301bf;;;…-1109)
    roh = bytes.fromhex(
        "010004841400000024000000000000004000000001020000000000052000000020020000"
        "010500000000000515000000b40f28b6f9f42a7d68cca6d101020000"
        "020068000300000001102400a9001200010500000000000515000000b40f28b6f9f42a7d68cca6d156040000"
        "00101800ff011f0001020000000000052000000020020000"
        "00102400bf011300010500000000000515000000b40f28b6f9f42a7d68cca6d155040000")
    b = acl.lies(roh)
    domaene = "S-1-5-21-3056078772-2099967225-3517369448"
    assert b.besitzer == ADMINS
    assert [(e.art, e.sid) for e in b.eintraege] == [
        (VERWEIGERN, domaene + "-1110"), (ERLAUBEN, ADMINS), (ERLAUBEN, domaene + "-1109")]
    assert acl.darf(b, {domaene + "-1109"})
    assert not acl.darf(b, {domaene + "-1109", domaene + "-1110"})


def test_erlauben_ueber_gruppe_und_ohne_passenden_eintrag():
    b = beschreibung([(ERLAUBEN, 0, VOLL, ADMINS), (ERLAUBEN, 0, LESEN_AUSFUEHREN, BUCHHALTUNG)])
    assert acl.darf(b, {ANNA, BUCHHALTUNG})
    assert not acl.darf(b, {BERND})
    assert not acl.darf(b, set())


def test_verweigern_schlaegt_spaeteres_erlauben():
    b = beschreibung([(VERWEIGERN, 0, LESEN_AUSFUEHREN, PRAKTIKANTEN),
                      (ERLAUBEN, 0, LESEN_AUSFUEHREN, BUCHHALTUNG)])
    assert acl.darf(b, {ANNA, BUCHHALTUNG})
    assert not acl.darf(b, {BERND, BUCHHALTUNG, PRAKTIKANTEN})


def test_reihenfolge_zaehlt_erster_eintrag_gewinnt():
    b = beschreibung([(ERLAUBEN, 0, LESEN_AUSFUEHREN, ANNA), (VERWEIGERN, 0, LESEN_AUSFUEHREN, ANNA)])
    assert acl.darf(b, {ANNA})


def test_verweigern_anderer_rechte_stoert_das_lesen_nicht():
    b = beschreibung([(VERWEIGERN, 0, 0x116, PRAKTIKANTEN), (ERLAUBEN, 0, LESEN_AUSFUEHREN, BUCHHALTUNG)])
    assert acl.darf(b, {BERND, BUCHHALTUNG, PRAKTIKANTEN})


def test_nur_attribute_lesen_reicht_nicht():
    assert not acl.darf(beschreibung([(ERLAUBEN, 0, 0x80, ANNA)]), {ANNA})


def test_rechte_aus_mehreren_eintraegen_summieren_sich():
    b = beschreibung([(ERLAUBEN, 0, 0x1, ANNA), (ERLAUBEN, 0, 0x80, BUCHHALTUNG)])
    assert acl.darf(b, {ANNA, BUCHHALTUNG}, verlangt=0x81)
    assert not acl.darf(b, {ANNA}, verlangt=0x81)


def test_eintrag_nur_fuer_kinder_gilt_nicht_fuer_das_objekt():
    b = beschreibung([(ERLAUBEN, NUR_FUER_KINDER, LESEN_AUSFUEHREN, ANNA),
                      (VERWEIGERN, NUR_FUER_KINDER, LESEN_AUSFUEHREN, BERND),
                      (ERLAUBEN, 0, LESEN_AUSFUEHREN, BERND)])
    assert not acl.darf(b, {ANNA})
    assert acl.darf(b, {BERND})


def test_ohne_zugriffsliste_darf_jeder_mit_leerer_niemand():
    assert acl.darf(beschreibung(None), {ANNA})
    assert not acl.darf(beschreibung([]), {ANNA, ADMINS})


def test_besitzer_allein_darf_nicht_lesen_besitzerrechte_schon():
    assert not acl.darf(beschreibung([(ERLAUBEN, 0, VOLL, ADMINS)], besitzer=BERND), {BERND})
    b = beschreibung([(ERLAUBEN, 0, LESEN_AUSFUEHREN, acl.SID_BESITZERRECHTE)], besitzer=BERND)
    assert acl.darf(b, {BERND})
    assert not acl.darf(b, {ANNA})


def test_generische_rechte_erlauben_nichts_verweigern_aber():
    assert not acl.darf(beschreibung([(ERLAUBEN, 0, 0x80000000, ANNA)]), {ANNA})
    b = beschreibung([(VERWEIGERN, 0, 0x80000000, ANNA), (ERLAUBEN, 0, LESEN_AUSFUEHREN, ANNA)])
    assert not acl.darf(b, {ANNA})


def test_unbekannte_arten_im_zweifel_nein():
    bedingt_erlauben, bedingt_verweigern = 0x09, 0x0A
    assert not acl.darf(beschreibung([(bedingt_erlauben, 0, LESEN_AUSFUEHREN, ANNA)]), {ANNA})
    b = beschreibung([(bedingt_verweigern, 0, LESEN_AUSFUEHREN, ANNA), (ERLAUBEN, 0, LESEN_AUSFUEHREN, ANNA)])
    assert not acl.darf(b, {ANNA})


@pytest.mark.parametrize("roh", [b"", b"\x01" * 10, b"\x02" + b"\x00" * 30])
def test_kaputte_daten_werden_abgelehnt(roh):
    with pytest.raises(acl.UngueltigeBeschreibung):
        acl.lies(roh)


def test_abgeschnittene_zugriffsliste_wird_abgelehnt():
    roh = acl.baue(ADMINS, [(ERLAUBEN, 0, VOLL, ANNA)])
    with pytest.raises(acl.UngueltigeBeschreibung):
        acl.lies(roh[:-6])
