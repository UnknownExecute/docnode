"""Windows-Zugriffslisten lesen und auswerten, ohne Windows und ohne Netzwerk.

Eine Datei auf einer Windows- oder Samba-Freigabe trägt eine Sicherheitsbeschreibung
(Security Descriptor): Besitzer und Zugriffsliste (DACL) mit Einträgen (ACEs), die
Benutzern und Gruppen über ihre SID Rechte erlauben oder verweigern. Geerbte Einträge
stehen fertig an der Datei, die Ordner darüber müssen dafür nicht gelesen werden.

`lies` zerlegt das Binärformat (MS-DTYP 2.4.6, selbstrelativ), wie es SMB liefert.
`darf` rechnet die Zugriffsprüfung nach (MS-DTYP 2.5.3.2): Die Einträge werden in
der gespeicherten Reihenfolge durchlaufen. Ein Verweigern, das ein noch offenes Recht
trifft, beendet die Prüfung mit Nein. Sind alle verlangten Rechte erlaubt, mit Ja.
Bleibt am Ende ein Recht offen, heißt das Nein.

Im Zweifel fällt die Prüfung auf Nein: Unbekannte erlaubende Eintragsarten zählen
nicht, unbekannte verweigernde zählen immer, kaputte Daten erlauben nichts.
"""

from __future__ import annotations

import struct

from .typen import AclEintrag, Sicherheitsbeschreibung

# Rechte (Bitmaske). Bei Dateien heißt 0x1 "Daten lesen", bei Ordnern "Inhalt auflisten".
LESEN = 0x0001
_GENERISCH = {  # generische Rechte und was sie bei Dateien bedeuten (nur für Verweigern)
    0x80000000: 0x00120089,  # GENERIC_READ
    0x40000000: 0x00120116,  # GENERIC_WRITE
    0x20000000: 0x001200A0,  # GENERIC_EXECUTE
    0x10000000: 0x001F01FF,  # GENERIC_ALL
}

ERLAUBEN, VERWEIGERN = 0x00, 0x01
_ERLAUBEN_OBJEKT, _VERWEIGERN_OBJEKT = 0x05, 0x06
_VERWEIGERN_BEDINGT, _VERWEIGERN_BEDINGT_OBJEKT = 0x0A, 0x0C
_VERWEIGERND = {VERWEIGERN, _VERWEIGERN_OBJEKT, _VERWEIGERN_BEDINGT, _VERWEIGERN_BEDINGT_OBJEKT}
NUR_FUER_KINDER = 0x08  # INHERIT_ONLY: gilt nicht für das Objekt selbst
GEERBT = 0x10

_DACL_VORHANDEN = 0x0004
SID_JEDER = "S-1-1-0"
SID_ANGEMELDETE = "S-1-5-11"
SID_NETZWERK = "S-1-5-2"
SID_BESITZERRECHTE = "S-1-3-4"  # OWNER RIGHTS: steht für den Besitzer des Objekts


class UngueltigeBeschreibung(ValueError):
    pass


def _sid(daten: bytes, ab: int) -> tuple[str, int]:
    """Liest eine SID ab `ab`. Liefert Text und Länge in Bytes."""
    if ab + 8 > len(daten):
        raise UngueltigeBeschreibung("SID abgeschnitten")
    revision, anzahl = daten[ab], daten[ab + 1]
    ende = ab + 8 + 4 * anzahl
    if revision != 1 or anzahl > 15 or ende > len(daten):
        raise UngueltigeBeschreibung("SID ungültig")
    autoritaet = int.from_bytes(daten[ab + 2:ab + 8], "big")
    teile = struct.unpack_from(f"<{anzahl}I", daten, ab + 8)
    return "S-1-" + "-".join(str(t) for t in (autoritaet, *teile)), ende - ab


def lies(daten: bytes) -> Sicherheitsbeschreibung:
    """Zerlegt eine selbstrelative Sicherheitsbeschreibung."""
    if len(daten) < 20:
        raise UngueltigeBeschreibung("zu kurz")
    revision, _, schalter, ab_besitzer, _ab_gruppe, _ab_sacl, ab_dacl = struct.unpack_from(
        "<BBHIIII", daten, 0)
    if revision != 1:
        raise UngueltigeBeschreibung(f"unbekannte Revision {revision}")
    besitzer = _sid(daten, ab_besitzer)[0] if ab_besitzer else ""
    if not (schalter & _DACL_VORHANDEN) or not ab_dacl:
        return Sicherheitsbeschreibung(besitzer, None)
    if ab_dacl + 8 > len(daten):
        raise UngueltigeBeschreibung("Zugriffsliste abgeschnitten")
    _, _, groesse, anzahl, _ = struct.unpack_from("<BBHHH", daten, ab_dacl)
    ende = ab_dacl + groesse
    if ende > len(daten):
        raise UngueltigeBeschreibung("Zugriffsliste abgeschnitten")
    eintraege, ab = [], ab_dacl + 8
    for _ in range(anzahl):
        if ab + 8 > ende:
            raise UngueltigeBeschreibung("Eintrag abgeschnitten")
        art, ace_schalter, laenge, maske = struct.unpack_from("<BBHI", daten, ab)
        if laenge < 8 or ab + laenge > ende:
            raise UngueltigeBeschreibung("Eintrag mit falscher Länge")
        ab_sid = ab + 8
        if art in (_ERLAUBEN_OBJEKT, _VERWEIGERN_OBJEKT, 0x0B, _VERWEIGERN_BEDINGT_OBJEKT):
            # Objekt-Einträge: nach der Maske folgen Schalter und bis zu zwei GUIDs
            (objekt_schalter,) = struct.unpack_from("<I", daten, ab_sid)
            ab_sid += 4 + 16 * bin(objekt_schalter & 0x3).count("1")
        sid, _ = _sid(daten[:ab + laenge], ab_sid)
        eintraege.append(AclEintrag(art, ace_schalter, maske, sid))
        ab += laenge
    return Sicherheitsbeschreibung(besitzer, tuple(eintraege))


def _rechte(maske: int) -> int:
    for generisch, bedeutung in _GENERISCH.items():
        if maske & generisch:
            maske = (maske & ~generisch) | bedeutung
    return maske


def darf(beschreibung: Sicherheitsbeschreibung, sids: frozenset[str] | set[str],
         verlangt: int = LESEN) -> bool:
    """Wahr, wenn ein Benutzer mit diesen SIDs die verlangten Rechte hat.

    `sids` enthält die eigene SID, alle Gruppen (auch verschachtelte) und die
    allgemeinen SIDs wie „Jeder“. Die stillen Rechte des Besitzers (Rechte ansehen
    und ändern) gehören nicht zum Lesen und spielen hier keine Rolle."""
    if beschreibung.eintraege is None:
        return True  # keine Zugriffsliste: Windows erlaubt alles
    offen = verlangt
    for eintrag in beschreibung.eintraege:
        if eintrag.schalter & NUR_FUER_KINDER:
            continue
        trifft = eintrag.sid in sids or (
            eintrag.sid == SID_BESITZERRECHTE and beschreibung.besitzer in sids)
        if not trifft:
            continue
        if eintrag.art in _VERWEIGERND:
            # Bedingte und Objekt-Verweigerungen gelten hier ohne Prüfung der Bedingung.
            # Generische Rechte werden beim Verweigern weit ausgelegt.
            if _rechte(eintrag.maske) & offen:
                return False
        elif eintrag.art == ERLAUBEN:
            # Generische Rechte (z. B. GENERIC_READ) in einem wirksamen Eintrag erlauben
            # nichts: Der Server übersetzt sie beim Setzen der ACL in Einzelrechte und
            # wertet sie bei der Prüfung nicht aus (gegen Samba gemessen).
            offen &= ~eintrag.maske
            if not offen:
                return True
        # Andere erlaubende Arten (bedingt, objektbezogen) zählen nicht: im Zweifel Nein.
    return False


def baue(besitzer: str, eintraege: list[tuple[int, int, int, str]] | None) -> bytes:
    """Erzeugt eine Sicherheitsbeschreibung im Binärformat. Für Tests und Beispiele.

    `eintraege`: Liste aus (art, schalter, maske, sid) oder `None` für „keine Zugriffsliste“."""
    def sid_bytes(sid: str) -> bytes:
        teile = [int(t) for t in sid.split("-")[2:]]
        return (bytes([1, len(teile) - 1]) + teile[0].to_bytes(6, "big")
                + struct.pack(f"<{len(teile) - 1}I", *teile[1:]))

    besitzer_bytes = sid_bytes(besitzer) if besitzer else b""
    dacl = b""
    if eintraege is not None:
        aces = b""
        for art, schalter, maske, sid in eintraege:
            s = sid_bytes(sid)
            aces += struct.pack("<BBHI", art, schalter, 8 + len(s), maske) + s
        dacl = struct.pack("<BBHHH", 2, 0, 8 + len(aces), len(eintraege), 0) + aces
    ab_besitzer = 20 if besitzer_bytes else 0
    ab_dacl = 20 + len(besitzer_bytes) if eintraege is not None else 0
    schalter = 0x8000 | (_DACL_VORHANDEN if eintraege is not None else 0)
    return struct.pack("<BBHIIII", 1, 0, schalter, ab_besitzer, 0, 0, ab_dacl) + besitzer_bytes + dacl
