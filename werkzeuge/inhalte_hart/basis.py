"""Gemeinsame Bausteine für den härteren Testbestand der Suche.

Der fiktive Betrieb: Achleitner Metallbau GmbH in Sankt Veit am Forst (erfundener
Ort im erfundenen Bezirk Murfeld, Steiermark), rund 48 Mitarbeitende, Stahl- und
Metallbau, Schlosserei, Geländer, Fassaden, Hallenbau. Alle Firmen, Personen,
Nummern und Adressen sind frei erfunden. Der Bestand hat mit dem ersten
(``inhalte/``, Lindmoser Haustechnik) nichts gemeinsam.

Jeder Bereich des Firmenlaufwerks hat ein eigenes Modul. Es meldet seine
Dokumente mit ``dok`` an und legt seine Fragen in einer Liste ``FRAGEN`` ab:
(Frage, Pfad relativ zum Korpus, Art). Die Arten stehen in ``FRAGEARTEN``.
"""
from __future__ import annotations

from inhalte.basis import SCHLUSS_VERTRAG, absender, brief, eur, menge  # noqa: F401
from inhalte.basis import rechnung as _rechnung

DOKUMENTE: list[dict] = []

FRAGEARTEN = {
    "wortgleich": "wichtige Suchwörter stehen wörtlich im Zieldokument",
    "umschrieben": "die Inhaltswörter der Frage kommen im Zieldokument nicht vor",
    "nummer": "nur eine Kennung (Rechnungs-, Auftrags-, Artikel-, Polizzennummer), höchstens ein Wort dazu",
    "tippfehler": "kurze, schlampige Eingabe mit Tippfehlern, ohne Umlaute, mit Abkürzungen",
    "serie": "Ziel ist eines von mindestens vier fast gleichen Dokumenten, nur ein Detail unterscheidet es",
    "lang": "Einzelheit ab Seite 3 eines Dokuments mit mindestens fünf Seiten, umschrieben gefragt",
    "fremdsprache": "Frage und Dokument in verschiedenen Sprachen (Deutsch und Englisch)",
}


def dok(pfad: str, art: str, text: str = "", **opt) -> None:
    """Meldet ein Dokument an. ``nn=True`` markiert einen nichtssagenden Dateinamen."""
    DOKUMENTE.append(dict(pfad=pfad, art=art, text=text, **opt))


# --- der eigene Betrieb -----------------------------------------------------
FIRMA = "Achleitner Metallbau GmbH"
EMPF = [FIRMA, "Industriestraße 8", "8472 Sankt Veit am Forst"]
KOPF_AM = [
    ">> Achleitner Metallbau GmbH",
    ">> Stahlbau · Schlosserei · Geländer · Fassaden",
    ">> Industriestraße 8, 8472 Sankt Veit am Forst",
    ">> Tel. 03453 555 40-0 · office@achleitner-metallbau.example",
]
FUSS_AM = ("Achleitner Metallbau GmbH · FN 912345 k · LG Murfeld · UID ATU91234567 · "
           "Volksbank Murfeld · IBAN AT22 9999 7000 0815 4400")
AM = dict(name=FIRMA, kopf=KOPF_AM, fuss=FUSS_AM)


def rechnung(lief: dict, nr: str, datum: str, pos: list[tuple], **opt) -> str:
    """Wie ``inhalte.basis.rechnung``, Empfänger ist ohne Angabe Achleitner Metallbau."""
    opt.setdefault("empf", EMPF)
    return _rechnung(lief, nr, datum, pos, **opt)
