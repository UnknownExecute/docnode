"""Windows-Rechte über SMB lesen (Prototyp für den Rechtetest, nicht Teil von docnode).

Liest von einer Freigabe je Datei und Ordner die Sicherheitsbeschreibung (Besitzer und
Zugriffsliste) im Binärformat, wie `docnode.acl.lies` es versteht. Läuft unter Linux
ohne eingehängte Freigabe und ohne Windows: reines Python über SMB 2/3 (`smbprotocol`).
Die Rechte der Freigabe selbst kommen über den Dienst srvsvc (`impacket`).

Geöffnet wird nur zum Lesen der Rechte (READ_CONTROL) und zum Auflisten. Geschrieben
wird nichts.
"""

from __future__ import annotations

import time
import uuid
from dataclasses import dataclass, field

from smbprotocol.connection import Connection
from smbprotocol.exceptions import SMBResponseException
from smbprotocol.file_info import FileInformationClass, InfoType
from smbprotocol.open import (
    CreateDisposition,
    CreateOptions,
    DirectoryAccessMask,
    FileAttributes,
    FilePipePrinterAccessMask,
    ImpersonationLevel,
    Open,
    ShareAccess,
    SMB2QueryInfoRequest,
    SMB2QueryInfoResponse,
)
from smbprotocol.session import Session
from smbprotocol.tree import TreeConnect

_BESITZER_GRUPPE_DACL = 0x1 | 0x2 | 0x4
_TEILEN = ShareAccess.FILE_SHARE_READ | ShareAccess.FILE_SHARE_WRITE | ShareAccess.FILE_SHARE_DELETE
_READ_CONTROL = 0x00020000


@dataclass
class Baum:
    """Ergebnis eines Durchlaufs: Pfade relativ zur Freigabe mit '/' als Trenner,
    Ordner mit '/' am Ende, die Wurzel als leerer Text."""

    rechte: dict[str, bytes] = field(default_factory=dict)
    fehler: dict[str, str] = field(default_factory=dict)
    sekunden: float = 0.0


class Freigabe:
    """Eine angemeldete Verbindung zu einer Freigabe."""

    def __init__(self, server: str, freigabe: str, benutzer: str, kennwort: str, port: int = 445):
        self.verbindung = Connection(uuid.uuid4(), server, port)
        self.verbindung.connect(timeout=15)
        try:
            self.sitzung = Session(self.verbindung, benutzer, kennwort)
            self.sitzung.connect()
            self.baum = TreeConnect(self.sitzung, rf"\\{server}\{freigabe}")
            self.baum.connect()
        except Exception:
            self.verbindung.disconnect(True)
            raise

    def schliessen(self) -> None:
        self.verbindung.disconnect(True)

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.schliessen()

    # --- einzelne Abfragen -------------------------------------------------
    def beschreibung(self, pfad: str, ordner: bool) -> bytes:
        """Sicherheitsbeschreibung eines Pfads. Öffnen, Abfragen und Schließen gehen
        als eine verbundene Anfrage an den Server (ein Hin und Her je Datei)."""
        offen = Open(self.baum, pfad.replace("/", "\\").strip("\\"))
        oeffnen = offen.create(
            ImpersonationLevel.Impersonation, _READ_CONTROL, FileAttributes.FILE_ATTRIBUTE_NORMAL,
            _TEILEN, CreateDisposition.FILE_OPEN,
            CreateOptions.FILE_DIRECTORY_FILE if ordner else CreateOptions.FILE_NON_DIRECTORY_FILE,
            send=False)
        frage = SMB2QueryInfoRequest()
        frage["info_type"] = InfoType.SMB2_0_INFO_SECURITY
        frage["additional_information"] = _BESITZER_GRUPPE_DACL
        frage["output_buffer_length"] = 65535
        frage["file_id"] = b"\xff" * 16
        schliessen = offen.close(send=False)
        anfragen = self.verbindung.send_compound(
            [oeffnen[0], frage, schliessen[0]], self.sitzung.session_id, self.baum.tree_connect_id,
            related=True)
        oeffnen[1](anfragen[0])
        antwort = SMB2QueryInfoResponse()
        antwort.unpack(self.verbindung.receive(anfragen[1])["data"].get_value())
        schliessen[1](anfragen[2])
        return antwort["buffer"].get_value()

    def liste(self, pfad: str) -> list[tuple[str, bool]]:
        """Einträge eines Ordners als (Name, ist_ordner)."""
        offen = Open(self.baum, pfad.replace("/", "\\").strip("\\"))
        offen.create(ImpersonationLevel.Impersonation,
                     DirectoryAccessMask.FILE_LIST_DIRECTORY | DirectoryAccessMask.FILE_READ_ATTRIBUTES,
                     FileAttributes.FILE_ATTRIBUTE_DIRECTORY, _TEILEN, CreateDisposition.FILE_OPEN,
                     CreateOptions.FILE_DIRECTORY_FILE)
        try:
            ergebnis = []
            while True:
                try:
                    eintraege = offen.query_directory(
                        "*", FileInformationClass.FILE_DIRECTORY_INFORMATION,
                        max_output=65536)
                except SMBResponseException as fehler:
                    if fehler.status == 0x80000006:  # STATUS_NO_MORE_FILES
                        break
                    raise
                for e in eintraege:
                    name = e["file_name"].get_value().decode("utf-16-le")
                    if name in (".", ".."):
                        continue
                    ist_ordner = bool(e["file_attributes"].get_value()
                                      & FileAttributes.FILE_ATTRIBUTE_DIRECTORY)
                    ergebnis.append((name, ist_ordner))
            return ergebnis
        finally:
            offen.close()

    def darf_oeffnen(self, pfad: str) -> bool:
        """Versucht, die Datei zum Lesen zu öffnen. So entscheidet der Server selbst."""
        offen = Open(self.baum, pfad.replace("/", "\\").strip("\\"))
        try:
            offen.create(ImpersonationLevel.Impersonation, FilePipePrinterAccessMask.FILE_READ_DATA,
                         FileAttributes.FILE_ATTRIBUTE_NORMAL, _TEILEN, CreateDisposition.FILE_OPEN,
                         CreateOptions.FILE_NON_DIRECTORY_FILE)
        except SMBResponseException as fehler:
            if fehler.status in (0xC0000022, 0xC0000034, 0xC000003A):  # verweigert, nicht gefunden
                return False
            raise
        offen.close()
        return True

    # --- ganzer Baum -------------------------------------------------------
    def lies_baum(self) -> Baum:
        """Rechte aller Ordner und Dateien der Freigabe."""
        baum = Baum()
        beginn = time.perf_counter()
        offen = [""]
        while offen:
            ordner = offen.pop()
            try:
                baum.rechte[ordner] = self.beschreibung(ordner, True)
                eintraege = self.liste(ordner)
            except SMBResponseException as fehler:
                baum.fehler[ordner] = type(fehler).__name__
                continue
            for name, ist_ordner in eintraege:
                pfad = ordner + name
                if ist_ordner:
                    offen.append(pfad + "/")
                    continue
                try:
                    baum.rechte[pfad] = self.beschreibung(pfad, False)
                except SMBResponseException as fehler:
                    baum.fehler[pfad] = type(fehler).__name__
        baum.sekunden = time.perf_counter() - beginn
        return baum


def freigaberechte(server: str, freigabe: str, benutzer: str, kennwort: str, domaene: str = "") -> bytes:
    """Sicherheitsbeschreibung der Freigabe selbst (NetrShareGetInfo, Stufe 502).
    Braucht auf Windows ein Konto mit Verwaltungsrechten auf dem Dateiserver."""
    from impacket.dcerpc.v5 import srvs, transport

    kanal = transport.DCERPCTransportFactory(rf"ncacn_np:{server}[\pipe\srvsvc]")
    kanal.set_credentials(benutzer, kennwort, domaene)
    dce = kanal.get_dce_rpc()
    dce.connect()
    try:
        dce.bind(srvs.MSRPC_UUID_SRVS)
        antwort = srvs.hNetrShareGetInfo(dce, freigabe + "\x00", 502)
        daten = antwort["InfoStruct"]["ShareInfo502"]["shi502_security_descriptor"]
        return daten if isinstance(daten, bytes) else b"".join(daten)
    finally:
        dce.disconnect()


def freigaberechte_samba_lokal(freigabe: str) -> bytes:
    """Ersatzweg nur für die Testumgebung: liest die Rechte der Freigabe auf dem
    Samba-Rechner selbst (`sharesec`) und wandelt sie ins Binärformat. Samba als
    Domänencontroller gibt sie über srvsvc nicht heraus."""
    import subprocess

    sddl = subprocess.run(["sharesec", freigabe, "--viewsddl"], check=True, capture_output=True,
                          text=True).stdout.strip()
    programm = ("import sys; from samba.dcerpc import security; from samba.ndr import ndr_pack; "
                "sys.stdout.buffer.write(ndr_pack(security.descriptor.from_sddl(sys.argv[1], "
                "security.dom_sid('S-1-5-21-0-0-0'))))")
    return subprocess.run(["/usr/bin/python3.12", "-c", programm, sddl], check=True,
                          capture_output=True).stdout
