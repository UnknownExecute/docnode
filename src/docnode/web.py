"""HTTP-Schnittstelle des Dienstes und Auslieferung der Oberfläche.

Die Routen stehen in docs/schnittstelle.md. Am Einzelplatz lauscht der Dienst nur
auf dem eigenen Rechner. Trotzdem kann jede Webseite im Browser versuchen, ihn
anzusprechen. Der Schutz hier prüft deshalb bei jeder Anfrage den Host-Kopf und
bei schreibenden Anfragen Inhaltstyp und Ursprung.

Im Firmenbetrieb (`zugang` gesetzt) lauscht der Dienst im Firmennetz. Dann braucht
jede Anfrage an die Schnittstelle eine Sitzung, Suche und Vorschau zeigen nur, was der
Benutzer nach den Windows-Rechten lesen darf, und alles Verwaltende ist Verwaltern
vorbehalten.
"""

from __future__ import annotations

import mimetypes
from pathlib import Path
from typing import Callable, Literal

from fastapi import FastAPI, Query, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import FileResponse, HTMLResponse, JSONResponse, Response
from pydantic import BaseModel
from starlette.exceptions import HTTPException as StarletteHTTPException

from . import oeffnen, verzeichnisse
from .anmeldung import (
    AnmeldungAbgelehnt,
    AnmeldungNichtMoeglich,
    Zugang,
    ZuVieleVersuche,
)
from .einstufung import EinstufungsFehler
from .klassifizierung import SchemaFehler
from .lenkung import LenkungsFehler
from .dienst import AssistentAus, AssistentBeschaeftigt, Dienst, OrdnerInArbeit
from .sprachmodell import SprachmodellFehler
from .quellen import QuellenFehler

STATISCH = Path(__file__).parent / "web_statisch"
ERLAUBTE_RECHNER = ("127.0.0.1", "localhost", "[::1]")
CSP = ("default-src 'self'; img-src 'self' data: blob:; style-src 'self'; frame-src 'self'; "
       "object-src 'self'; base-uri 'none'; form-action 'none'; frame-ancestors 'self'")
# Im Browser anzeigbar. Alles andere wird als Download ausgeliefert.
_ANZEIGBAR = {".pdf": "application/pdf", ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
              ".png": "image/png", ".bmp": "image/bmp", ".tif": "image/tiff", ".tiff": "image/tiff"}

_HINWEISSEITE = """<!doctype html>
<html lang="de"><head><meta charset="utf-8"><title>docnode</title></head>
<body><h1>docnode läuft</h1>
<p>Die Oberfläche ist noch nicht gebaut. Bitte einmal ausführen:</p>
<pre>cd oberflaeche &amp;&amp; npm ci &amp;&amp; npm run build</pre>
<p>Die Schnittstelle ist unter <code>/api/stand</code> erreichbar.</p></body></html>"""


SITZUNGS_COOKIE = "docnode_sitzung"
# Was im Firmenbetrieb jeder angemeldete Benutzer darf. Alles andere nur Verwalter.
_FUER_BENUTZER = {("GET", "/api/suche"), ("GET", "/api/vorschau"), ("GET", "/api/datei"),
                  ("GET", "/api/stand"), ("POST", "/api/abmeldung"), ("POST", "/api/frage")}
_OHNE_SITZUNG = {("POST", "/api/anmeldung"), ("GET", "/api/ich")}


class AnmeldungNeu(BaseModel):
    name: str
    kennwort: str


class Fehler(Exception):
    def __init__(self, status: int, meldung: str):
        self.status = status
        self.meldung = meldung


class FrageNeu(BaseModel):
    frage: str


class OrdnerNeu(BaseModel):
    pfad: str


class Oeffnen(BaseModel):
    pfad: str
    ziel: Literal["datei", "ordner"] = "datei"


class StufeNeu(BaseModel):
    kennung: str | None = None
    name: str


class RegelNeu(BaseModel):
    art: Literal["pfad", "text", "personendaten"]
    woerter: list[str]
    stufe: str
    ab: int = 1


class KlassifizierungNeu(BaseModel):
    stufen: list[StufeNeu]
    standard: str
    regeln: list[RegelNeu]


class EinstufungNeu(BaseModel):
    ziel: Literal["datei", "ordner"]
    pfade: list[str]
    stufe: str | None = None
    vorschlag_uebernehmen: bool = False
    anmerkung: str = ""


class LenkungNeu(BaseModel):
    ziel: Literal["datei", "ordner"]
    pfade: list[str]
    freigabe: Literal["erteilen", "zuruecknehmen"] | None = None
    pruefdatum: str | None = None
    anmerkung: str = ""


def _antwort(status: int, meldung: str) -> JSONResponse:
    return JSONResponse({"fehler": meldung}, status_code=status)


class Schutz:
    """ASGI-Schicht: Host-Prüfung, Prüfung schreibender Anfragen, Sicherheitsköpfe."""

    def __init__(self, app, port: int | None = None, rechner: tuple[str, ...] = ERLAUBTE_RECHNER,
                 schema: str = "http"):
        self.app = app
        self.port = port
        self.rechner = tuple(r.lower() for r in rechner)
        self.schema = schema

    def _host_erlaubt(self, host: str) -> bool:
        host = host.strip().lower()
        rechner, port = host, None
        if host.startswith("["):
            ende = host.find("]")
            rechner, rest = host[: ende + 1], host[ende + 1:]
            port = rest[1:] if rest.startswith(":") else None
        elif ":" in host:
            rechner, port = host.rsplit(":", 1)
        if rechner not in self.rechner:
            return False
        if self.port is None:
            return True
        return (port or ("443" if self.schema == "https" else "80")) == str(self.port)

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            return await self.app(scope, receive, send)
        koepfe = {k.decode("latin-1").lower(): v.decode("latin-1") for k, v in scope["headers"]}
        host = koepfe.get("host", "")
        ablehnung = None
        if not self._host_erlaubt(host):
            ablehnung = ("Dieser Dienst antwortet nur auf dem eigenen Rechner." if self.rechner == ERLAUBTE_RECHNER
                         else "Dieser Dienst antwortet nur unter seinen eingetragenen Namen.")
        elif scope["path"].startswith("/api/") and koepfe.get("sec-fetch-site") == "cross-site":
            ablehnung = "Anfragen von fremden Seiten sind nicht erlaubt."
        elif scope["method"] not in ("GET", "HEAD", "OPTIONS"):
            ursprung = koepfe.get("origin")
            inhaltstyp = koepfe.get("content-type", "").split(";")[0].strip().lower()
            if ursprung is not None and ursprung.lower() != f"{self.schema}://{host.lower()}":
                ablehnung = "Anfragen von fremden Seiten sind nicht erlaubt."
            elif inhaltstyp != "application/json":
                ablehnung = "Schreibende Anfragen brauchen den Inhaltstyp application/json."
        elif scope["method"] == "OPTIONS":
            ablehnung = "Nicht erlaubt."
        if ablehnung:
            return await self._mit_koepfen(_antwort(403, ablehnung), scope)(scope, receive, send)

        async def sende(nachricht):
            if nachricht["type"] == "http.response.start":
                nachricht = dict(nachricht, headers=self._ergaenze(nachricht.get("headers", []), scope))
            await send(nachricht)

        await self.app(scope, receive, sende)

    def _mit_koepfen(self, antwort: Response, scope):
        async def app(scope_, receive, send):
            async def sende(nachricht):
                if nachricht["type"] == "http.response.start":
                    nachricht = dict(nachricht, headers=self._ergaenze(nachricht.get("headers", []), scope))
                await send(nachricht)
            await antwort(scope_, receive, sende)
        return app

    @staticmethod
    def _ergaenze(koepfe, scope) -> list:
        koepfe = list(koepfe)
        vorhanden = {k.lower() for k, _ in koepfe}
        zusatz = [(b"x-content-type-options", b"nosniff"), (b"referrer-policy", b"no-referrer")]
        inhaltstyp = next((v for k, v in koepfe if k.lower() == b"content-type"), b"")
        # Die PDF-Anzeige des Browsers verträgt keine einschränkende Richtlinie auf dem PDF selbst.
        if not (scope["path"] == "/api/datei" and inhaltstyp.startswith(b"application/pdf")):
            zusatz.append((b"content-security-policy", CSP.encode()))
        if scope["path"].startswith("/api/"):
            zusatz.append((b"cache-control", b"no-store"))
        return koepfe + [(k, v) for k, v in zusatz if k not in vorhanden]


def erzeuge_app(
    dienst: Dienst,
    *,
    port: int | None = None,
    oeffner: Callable[[Path, str], None] = oeffnen.oeffne,
    statisch: Path = STATISCH,
    zugang: Zugang | None = None,
    rechtetakt=None,
) -> FastAPI:
    """`zugang` schaltet den Firmenbetrieb ein (Anmeldung, Rechte, Rollen). `rechtetakt`
    ist der laufende Rechteabgleich, dessen Stand Verwalter sehen."""
    # Die eingebaute Dokumentationsseite lädt Skripte von einem CDN, deshalb ist sie aus.
    app = FastAPI(title="docnode", docs_url=None, redoc_url=None, openapi_url=None)
    if zugang is None:
        app.add_middleware(Schutz, port=port)
        sicher = False
    else:
        angaben = zugang.angaben
        sicher = bool(angaben.tls_zertifikat) or angaben.ohne_tls
        app.add_middleware(
            Schutz, port=None if angaben.ohne_tls else port,
            rechner=ERLAUBTE_RECHNER + tuple(angaben.rechner_namen),
            schema="https" if sicher else "http")

        @app.middleware("http")
        async def _sitzung_pruefen(request: Request, call_next):
            ziel = (request.method, request.url.path)
            if request.url.path.startswith("/api/") and ziel not in _OHNE_SITZUNG:
                sitzung = zugang.sitzung(request.cookies.get(SITZUNGS_COOKIE))
                if sitzung is None:
                    return _antwort(401, "Bitte anmelden.")
                if not sitzung.verwalter and ziel not in _FUER_BENUTZER:
                    return _antwort(403, "Dafür braucht es Verwaltungsrechte in docnode.")
                request.state.sitzung = sitzung
            return await call_next(request)

    def _sitzung(request: Request):
        return getattr(request.state, "sitzung", None)

    def _pruefe_leserecht(request: Request, pfad: str, werkzeug: str) -> None:
        """Im Firmenbetrieb: 404 wie bei einer unbekannten Datei, wenn der Benutzer sie
        nicht lesen darf. Der Zugriff steht im Protokoll."""
        sitzung = _sitzung(request)
        if sitzung is None:
            return
        if not zugang.darf_lesen(sitzung.benutzer, pfad):
            zugang.protokoll.schreibe(sitzung.benutzer, werkzeug, dateien=[pfad],
                                      abgelehnt="nicht im Index oder nicht freigegeben")
            raise Fehler(404, "Diese Datei steht nicht im Index.")

    @app.get("/api/ich")
    def ich(request: Request):
        if zugang is None:
            return {"firmenbetrieb": False, "angemeldet": True, "name": None, "verwalter": True}
        sitzung = zugang.sitzung(request.cookies.get(SITZUNGS_COOKIE))
        if sitzung is None:
            return {"firmenbetrieb": True, "angemeldet": False, "name": None, "verwalter": False}
        return {"firmenbetrieb": True, "angemeldet": True, "name": sitzung.benutzer.name,
                "verwalter": sitzung.verwalter}

    @app.post("/api/anmeldung")
    def anmeldung(koerper: AnmeldungNeu):
        if zugang is None:
            raise Fehler(404, "Nicht gefunden.")
        try:
            schluessel, sitzung = zugang.anmelden(koerper.name, koerper.kennwort)
        except AnmeldungAbgelehnt as fehler:
            raise Fehler(401, "Name oder Kennwort stimmen nicht.") from fehler
        except ZuVieleVersuche as fehler:
            raise Fehler(429, "Zu viele Fehlversuche. Bitte in ein paar Minuten erneut versuchen.") from fehler
        except AnmeldungNichtMoeglich as fehler:
            raise Fehler(503, "Die Anmeldung ist gerade nicht möglich (Verzeichnis nicht erreichbar).") from fehler
        antwort = JSONResponse({"name": sitzung.benutzer.name, "verwalter": sitzung.verwalter})
        antwort.set_cookie(SITZUNGS_COOKIE, schluessel, httponly=True, samesite="strict", secure=sicher,
                           max_age=int(zugang.angaben.sitzung_stunden * 3600), path="/")
        return antwort

    @app.post("/api/abmeldung", status_code=204)
    def abmeldung(request: Request):
        if zugang is None:
            raise Fehler(404, "Nicht gefunden.")
        zugang.abmelden(request.cookies.get(SITZUNGS_COOKIE) or "")
        antwort = Response(status_code=204)
        antwort.delete_cookie(SITZUNGS_COOKIE, path="/")
        return antwort

    @app.exception_handler(Fehler)
    def _fehler(_: Request, fehler: Fehler):
        return _antwort(fehler.status, fehler.meldung)

    @app.exception_handler(RequestValidationError)
    def _ungueltig(_: Request, fehler: RequestValidationError):
        felder = ", ".join(sorted({str(e["loc"][-1]) for e in fehler.errors() if e.get("loc")}))
        return _antwort(400, f"Ungültige Anfrage ({felder})." if felder else "Ungültige Anfrage.")

    @app.exception_handler(StarletteHTTPException)
    def _http(_: Request, fehler: StarletteHTTPException):
        meldungen = {404: "Nicht gefunden.", 405: "Diese Anfrage ist hier nicht erlaubt."}
        return _antwort(fehler.status_code, meldungen.get(fehler.status_code, str(fehler.detail)))

    def _datei_oder_404(pfad: str) -> Path:
        ziel = dienst.datei_pfad(pfad)
        if ziel is None:
            raise Fehler(404, "Diese Datei steht nicht im Index oder ist nicht mehr vorhanden.")
        return ziel

    @app.get("/api/stand")
    def stand(request: Request):
        alles = dienst.stand()
        sitzung = _sitzung(request)
        if sitzung is None:
            return alles
        if not sitzung.verwalter:  # Benutzer erfahren nichts über Ordner und Pfade des Servers
            return {"version": alles["version"], "einbetter": alles["einbetter"], "modell": alles["modell"],
                    "ocr_verfuegbar": False, "ordner": [], "assistent": alles["assistent"],
                    "index": {"dateien": 0, "seiten": 0, "abschnitte": 0, "fehler": 0},
                    "arbeit": {"zustand": "ruht", "ordner": None, "datei": None, "erledigt": 0,
                               "gesamt": 0, "meldung": None}}
        alles["rechte"] = {**dienst.rechteuebersicht(),
                           "abgleich": rechtetakt.stand() if rechtetakt is not None else None}
        return alles

    # --- Verwaltung im Firmenbetrieb (nur Verwalter, das prüft die Sitzungsschicht) ---

    def _nur_firmenbetrieb() -> None:
        if zugang is None:
            raise Fehler(404, "Das gibt es nur im Firmenbetrieb.")

    @app.get("/api/verwaltung/rechte")
    def verwaltung_rechte():
        _nur_firmenbetrieb()
        return {**dienst.rechtestand_je_ordner(),
                "abgleich": rechtetakt.stand() if rechtetakt is not None else None,
                "abgleich_minuten": zugang.angaben.abgleich_minuten,
                "hoechstalter_stunden": zugang.angaben.hoechstalter_stunden}

    @app.post("/api/verwaltung/rechteabgleich", status_code=202)
    def verwaltung_rechteabgleich():
        _nur_firmenbetrieb()
        if rechtetakt is None or not rechtetakt.jetzt():
            raise Fehler(409, "Der Rechteabgleich läuft gerade oder ist abgeschaltet.")
        return {"gestartet": True}

    @app.get("/api/verwaltung/protokoll")
    def verwaltung_protokoll(anzahl: int = 200, benutzer: str | None = None):
        _nur_firmenbetrieb()
        if not 1 <= anzahl <= 2000:
            raise Fehler(400, "anzahl muss zwischen 1 und 2000 liegen.")
        return {"eintraege": zugang.protokoll.lies_letzte(anzahl, benutzer=benutzer)}

    @app.get("/api/ordner")
    def ordner_liste():
        return dienst.ordner_liste()

    @app.post("/api/ordner", status_code=201)
    def ordner_neu(koerper: OrdnerNeu):
        try:
            return dienst.ordner_hinzufuegen(koerper.pfad)
        except QuellenFehler as fehler:
            raise Fehler(400, str(fehler)) from fehler

    @app.delete("/api/ordner/{kennung}", status_code=204)
    def ordner_weg(kennung: str):
        try:
            dienst.ordner_entfernen(kennung)
        except KeyError:
            raise Fehler(404, f"Den Ordner „{kennung}“ gibt es nicht.") from None
        except OrdnerInArbeit as fehler:
            raise Fehler(409, str(fehler)) from fehler
        return Response(status_code=204)

    @app.post("/api/ordner/{kennung}/abgleich", status_code=202)
    def ordner_abgleich(kennung: str):
        try:
            dienst.abgleich_anstossen(kennung)
        except KeyError:
            raise Fehler(404, f"Den Ordner „{kennung}“ gibt es nicht.") from None
        return {"angestossen": kennung}

    @app.get("/api/verzeichnisse")
    def verzeichnis_liste(pfad: str | None = None):
        try:
            return verzeichnisse.liste(pfad)
        except verzeichnisse.VerzeichnisFehler as fehler:
            raise Fehler(400, str(fehler)) from fehler

    @app.get("/api/suche")
    def suche(request: Request, q: str = "", modus: Literal["hybrid", "volltext", "vektor"] = "hybrid",
              k: int = Query(20, ge=1, le=50)):
        sitzung = _sitzung(request)
        try:
            ergebnis = dienst.suche(q, modus=modus, k=k,
                                    erlaubt=zugang.filter(sitzung.benutzer) if sitzung else None)
        except ValueError as fehler:
            raise Fehler(400, str(fehler)) from fehler
        if sitzung:
            zugang.protokoll.schreibe(sitzung.benutzer, "suche", frage=ergebnis["frage"],
                                      dateien=[t["pfad"] for t in ergebnis["treffer"]],
                                      zeichen=sum(len(t["ausschnitt"]) for t in ergebnis["treffer"]))
        return ergebnis

    @app.post("/api/frage")
    def frage(request: Request, koerper: FrageNeu):
        """Assistent: Antwort aus den Fundstellen, die der Benutzer lesen darf, mit Quellen."""
        sitzung = _sitzung(request)
        if len(koerper.frage) > 2000:
            raise Fehler(400, "Die Frage ist zu lang (höchstens 2000 Zeichen).")
        try:
            return dienst.frage(
                koerper.frage,
                erlaubt=zugang.filter(sitzung.benutzer) if sitzung else None,
                benutzer=sitzung.benutzer if sitzung else None,
                protokoll=zugang.protokoll if sitzung else None)
        except AssistentAus as fehler:
            raise Fehler(404, "Der Assistent ist nicht eingeschaltet.") from fehler
        except ValueError as fehler:
            raise Fehler(400, str(fehler)) from fehler
        except AssistentBeschaeftigt as fehler:
            raise Fehler(503, str(fehler)) from fehler
        except SprachmodellFehler as fehler:
            raise Fehler(502, str(fehler)) from fehler

    @app.get("/api/vorschau")
    def vorschau(request: Request, pfad: str, seite: int | None = Query(None, ge=1),
                 abschnitt: int | None = None, q: str | None = None):
        _pruefe_leserecht(request, pfad, "vorschau")
        ergebnis = dienst.vorschau(pfad, seite, abschnitt, q)
        if ergebnis is None:
            raise Fehler(404, "Diese Datei steht nicht im Index.")
        if _sitzung(request):
            zugang.protokoll.schreibe(_sitzung(request).benutzer, "vorschau", dateien=[pfad])
        return ergebnis

    @app.get("/api/datei")
    def datei(request: Request, pfad: str):
        _pruefe_leserecht(request, pfad, "datei")
        ziel = _datei_oder_404(pfad)
        if _sitzung(request):
            zugang.protokoll.schreibe(_sitzung(request).benutzer, "datei", dateien=[pfad])
        typ = _ANZEIGBAR.get(ziel.suffix.lower())
        return FileResponse(
            ziel,
            media_type=typ or mimetypes.guess_type(ziel.name)[0] or "application/octet-stream",
            filename=ziel.name,
            content_disposition_type="inline" if typ else "attachment",
        )

    @app.post("/api/oeffnen", status_code=204)
    def oeffne(koerper: Oeffnen):
        if zugang is not None:  # würde die Datei auf dem Server öffnen, nicht beim Benutzer
            raise Fehler(404, "Im Firmenbetrieb gibt es das Öffnen auf dem Server nicht.")
        ziel = _datei_oder_404(koerper.pfad)
        try:
            oeffner(ziel, koerper.ziel)
        except Exception as fehler:
            raise Fehler(500, f"Die Datei ließ sich nicht öffnen ({type(fehler).__name__}).") from fehler
        return Response(status_code=204)

    @app.get("/api/fehler")
    def fehlerliste():
        return dienst.fehlerliste()

    # --- Klassifizierung und Bericht (Phase 2) ---
    def _mit_ordner(aufruf, ordner: str | None, *args, **kwargs):
        try:
            return aufruf(ordner or None, *args, **kwargs)
        except KeyError:
            raise Fehler(404, f"Den Ordner „{ordner}“ gibt es nicht.") from None

    @app.get("/api/klassifizierung")
    def klassifizierung_lesen():
        return dienst.klassifizierung()

    @app.put("/api/klassifizierung")
    def klassifizierung_schreiben(koerper: KlassifizierungNeu):
        try:
            return dienst.setze_klassifizierung(koerper.model_dump())
        except SchemaFehler as fehler:
            raise Fehler(400, str(fehler)) from fehler

    @app.get("/api/bericht")
    def bericht_ueberblick(ordner: str | None = None):
        return _mit_ordner(dienst.bericht, ordner)

    @app.get("/api/bericht/dokumente")
    def bericht_dokumente(
        ordner: str | None = None, pfad: str | None = None, vorschlag: str | None = None,
        stufe: str | None = None,
        status: Literal["bestaetigt", "geerbt", "offen"] | None = None,
        art: str | None = None,
        nur: Literal["abweichungen", "personendaten", "duplikate", "fehler", "ohne_freigabe",
                     "pruefung_faellig"] | None = None,
        versatz: int = Query(0, ge=0), anzahl: int = Query(100, ge=1, le=500),
    ):
        return _mit_ordner(dienst.bericht_dokumente, ordner, pfad=pfad, vorschlag=vorschlag,
                           stufe=stufe, status=status, art=art, nur=nur, versatz=versatz, anzahl=anzahl)

    @app.get("/api/bericht/duplikate")
    def bericht_duplikate(ordner: str | None = None):
        return _mit_ordner(dienst.bericht_duplikate, ordner)

    @app.get("/api/bericht/export")
    def bericht_export(format: Literal["html", "md", "csv", "xlsx"] = "html", ordner: str | None = None):
        try:
            inhalt, typ, name = dienst.bericht_export(format, ordner or None)
        except KeyError:
            raise Fehler(404, f"Den Ordner „{ordner}“ gibt es nicht.") from None
        return Response(inhalt, media_type=typ,
                        headers={"Content-Disposition": f'attachment; filename="{name}"'})

    @app.post("/api/einstufung")
    def einstufung_neu(koerper: EinstufungNeu):
        try:
            return dienst.einstufen(koerper.ziel, koerper.pfade, koerper.stufe,
                                    vorschlag_uebernehmen=koerper.vorschlag_uebernehmen,
                                    anmerkung=koerper.anmerkung)
        except EinstufungsFehler as fehler:
            raise Fehler(400, str(fehler)) from fehler

    @app.post("/api/lenkung")
    def lenkung_neu(koerper: LenkungNeu):
        try:
            return dienst.lenken(koerper.ziel, koerper.pfade, freigabe=koerper.freigabe,
                                 pruefdatum=koerper.pruefdatum, anmerkung=koerper.anmerkung)
        except LenkungsFehler as fehler:
            raise Fehler(400, str(fehler)) from fehler

    @app.get("/api/lenkung/verlauf")
    def lenkung_verlauf(pfad: str | None = None):
        return dienst.lenkungsverlauf(pfad or None)

    @app.get("/api/einstufung/verlauf")
    def einstufung_verlauf(pfad: str | None = None):
        return dienst.einstufungsverlauf(pfad or None)

    @app.api_route("/api/{rest:path}", methods=["GET", "POST", "PUT", "DELETE", "PATCH"])
    def api_unbekannt(rest: str):
        raise Fehler(404, "Nicht gefunden.")

    @app.get("/{rest:path}")
    def oberflaeche(rest: str):
        wurzel = Path(statisch).resolve()
        start = wurzel / "index.html"
        if not start.is_file():
            return HTMLResponse(_HINWEISSEITE)
        if rest:
            ziel = (wurzel / rest).resolve()
            if wurzel in ziel.parents and ziel.is_file():
                # Gebaute Dateien tragen eine Prüfsumme im Namen und dürfen im Browser bleiben.
                dauerhaft = "assets" in ziel.relative_to(wurzel).parts
                return FileResponse(ziel, headers={
                    "Cache-Control": "public, max-age=31536000, immutable" if dauerhaft else "no-cache"})
            if "." in rest.rsplit("/", 1)[-1]:
                raise Fehler(404, "Nicht gefunden.")
        return FileResponse(start, headers={"Cache-Control": "no-cache"})

    return app
