"""Sammelt die Inhalte des Testkorpus.

Die eigentlichen Texte stehen wegen ihres Umfangs im Paket ``inhalte/``,
gegliedert nach Bereichen des fiktiven Firmenlaufwerks. Dieses Modul stellt
sie dem Erzeuger als ``DOKUMENTE`` (Liste von Wörterbüchern) und ``FRAGEN``
(Liste aus Frage, erwarteter Datei, Art) bereit.

Der zweite Bestand für den Klassifizierungsbericht steht getrennt davon in
``DOKUMENTE_BERICHT`` (Modul ``inhalte/bericht.py``), damit der erste Bestand
unverändert bleibt. ``EINSTUFUNG_ALT`` und ``GRUPPEN_ALT`` liefern die
Erwartung für die Dokumente des ersten Bestands.
"""
from inhalte import basis
from inhalte import buchhaltung, vertraege, personal_versicherung, kunden_projekte, organisation, post  # noqa: F401
from inhalte.fragen import FRAGEN  # noqa: F401

DOKUMENTE = basis.DOKUMENTE

# Zweiter Bestand; erst nach den Modulen oben laden, weil er auf Dokumente des ersten zurückgreift.
from inhalte import bericht  # noqa: E402
from inhalte.einstufung_alt import EINSTUFUNG_ALT  # noqa: E402,F401

DOKUMENTE_BERICHT = bericht.DOKUMENTE_BERICHT
GRUPPEN_ALT = bericht.GRUPPEN_ALT
