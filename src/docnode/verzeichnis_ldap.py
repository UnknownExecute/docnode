"""Benutzer und ihre Gruppen aus dem Verzeichnisdienst lesen. Nur der Hilfsprozess
`rechte_leser.py` lädt dieses Modul.

Fragt Active Directory (hier: Samba als Domänencontroller) über LDAP nach der SID des
Kontos und nach `tokenGroups`. Dieses berechnete Attribut liefert die SIDs aller
Sicherheitsgruppen des Kontos, auch der verschachtelten und der Primärgruppe.
"""

from __future__ import annotations

import ssl

from ldap3 import BASE, SUBTREE, Connection, Server, Tls
from ldap3.protocol.formatters.formatters import format_sid
from ldap3.utils.conv import escape_filter_chars

from .acl import SID_ANGEMELDETE, SID_JEDER, SID_NETZWERK
from .typen import Benutzer

_KONTO_GESPERRT = 0x2
# Jedes angemeldete Konto trägt diese SIDs, sie stehen aber nicht im Verzeichnis:
# Jeder, Authentifizierte Benutzer, Netzwerk (Zugriff über eine Freigabe).
ALLGEMEINE_SIDS = (SID_JEDER, SID_ANGEMELDETE, SID_NETZWERK)


class Verzeichnis:
    def __init__(self, server: str, benutzer: str, kennwort: str, basis: str, *,
                 zertifikat_pruefen: bool = True, ca_datei: str | None = None,
                 zusatz_sids: tuple[str, ...] = (), port: int = 636):
        """`zusatz_sids`: SIDs, die jedes Domänenkonto zusätzlich bekommt, etwa die lokale
        Gruppe „Benutzer“ (S-1-5-32-545) eines Dateiservers. Lokale Gruppen eines
        Mitgliedsservers kennt das Verzeichnis nicht."""
        tls = Tls(validate=ssl.CERT_REQUIRED if zertifikat_pruefen else ssl.CERT_NONE,
                  ca_certs_file=ca_datei)
        self._ldap = Connection(Server(server, port=port, use_ssl=True, tls=tls),
                                user=benutzer, password=kennwort, auto_bind=True)
        self._basis = basis
        self._zusatz = tuple(zusatz_sids)

    def eigene_anmeldung(self) -> str | None:
        """Der Anmeldename des Kontos, als das diese Verbindung angemeldet ist."""
        wer = self._ldap.extend.standard.who_am_i() or ""
        # Active Directory antwortet mit "u:DOMÄNE\\name"
        name = wer.split(":", 1)[-1].rsplit("\\", 1)[-1].strip()
        return name or None

    def schliessen(self) -> None:
        self._ldap.unbind()

    def alle_namen(self) -> list[str]:
        """Anmeldenamen aller Benutzerkonten (ohne Computerkonten), seitenweise gelesen."""
        eintraege = self._ldap.extend.standard.paged_search(
            self._basis, "(&(objectCategory=person)(objectClass=user)(sAMAccountName=*))", SUBTREE,
            attributes=["sAMAccountName"], paged_size=500, generator=True)
        return sorted(str(e["attributes"]["sAMAccountName"]) for e in eintraege
                      if e.get("type") == "searchResEntry")

    def benutzer(self, name: str) -> tuple[Benutzer, bool] | None:
        """Der Benutzer mit allen Gruppen-SIDs und ob das Konto aktiv ist.
        `None`, wenn es das Konto nicht gibt."""
        self._ldap.search(self._basis, f"(&(objectClass=user)(sAMAccountName={escape_filter_chars(name)}))",
                          SUBTREE, attributes=["objectSid", "userAccountControl"])
        eintraege = [e for e in self._ldap.response if e.get("type") == "searchResEntry"]
        if len(eintraege) != 1:
            return None
        dn = eintraege[0]["dn"]
        roh = eintraege[0]["raw_attributes"]
        sid = format_sid(roh["objectSid"][0])
        aktiv = not (int(roh["userAccountControl"][0]) & _KONTO_GESPERRT)
        self._ldap.search(dn, "(objectClass=*)", BASE, attributes=["tokenGroups"])
        gruppen = [format_sid(s) for s in self._ldap.response[0]["raw_attributes"]["tokenGroups"]]
        alle = tuple(dict.fromkeys([*gruppen, *ALLGEMEINE_SIDS, *self._zusatz]))
        return Benutzer(name=name.lower(), gruppen=alle, herkunft="domaene", sid=sid), aktiv
