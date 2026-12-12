"""Sammelt die Inhalte des Testkorpus.

Die eigentlichen Texte stehen wegen ihres Umfangs im Paket ``inhalte/``,
gegliedert nach Bereichen des fiktiven Firmenlaufwerks. Dieses Modul stellt
sie dem Erzeuger als ``DOKUMENTE`` (Liste von Wörterbüchern) und ``FRAGEN``
(Liste aus Frage, erwarteter Datei, Art) bereit.
"""
from inhalte import basis
from inhalte import buchhaltung, vertraege, personal_versicherung, kunden_projekte, organisation, post  # noqa: F401
from inhalte.fragen import FRAGEN  # noqa: F401

DOKUMENTE = basis.DOKUMENTE
