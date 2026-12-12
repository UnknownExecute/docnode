"""Antworten des Assistenten über die Anthropic-API (Claude). Cloud-Dienst, standardmäßig aus.

Läuft nie im Hauptprozess, sondern als eigener Hilfsprozess:

    python -m docnode.antwort_claude [--modell M]   < {"anweisung": "...", "nachricht": "..."}

`sprachmodell.ClaudeModell` startet ihn nur, wenn der Assistent ausdrücklich auf Claude
gestellt ist. Er bekommt die Frage und die Fundstellen, die der Benutzer lesen darf und
deren Stufe für die Cloud freigegeben ist, und schreibt {"text": "..."} auf die
Standardausgabe. Er öffnet weder den Index noch einen Quellordner.

Zugangsdaten sucht die Anthropic-Bibliothek selbst (`ant auth login` oder die
Umgebungsvariable ANTHROPIC_API_KEY). Im Index oder im Repository steht kein Schlüssel.
"""

from __future__ import annotations

import argparse
import json
import sys

STANDARD_MODELL = "claude-opus-5-5"
MAX_ANTWORT_TOKEN = 16000


class ClaudeAntwortFehler(RuntimeError):
    pass


def frage(client, modell: str, anweisung: str, nachricht: str) -> str:
    """`client` ist ein `anthropic.Anthropic` oder im Test ein Ersatz mit derselben Methode."""
    antwort = client.beta.messages.create(
        model=modell,
        max_tokens=MAX_ANTWORT_TOKEN,
        output_config={"effort": "medium"},
        # Lehnt das Modell ab, übernimmt ein Ersatzmodell von Anthropic.
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        system=anweisung,
        messages=[{"role": "user", "content": nachricht}],
    )
    if antwort.stop_reason == "refusal":
        raise ClaudeAntwortFehler("Das Modell hat die Antwort abgelehnt")
    if antwort.stop_reason == "max_tokens":
        raise ClaudeAntwortFehler("Antwort abgeschnitten")
    return "".join(b.text for b in antwort.content if b.type == "text")


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="python -m docnode.antwort_claude")
    p.add_argument("--modell", default=STANDARD_MODELL)
    args = p.parse_args(argv)
    try:
        auftrag = json.loads(sys.stdin.buffer.read().decode("utf-8"))
        anweisung, nachricht = str(auftrag["anweisung"]), str(auftrag["nachricht"])
    except (ValueError, KeyError, TypeError):
        print("Auftrag nicht lesbar", file=sys.stderr)
        return 3
    try:
        import anthropic
    except ImportError:
        print('Die Bibliothek anthropic fehlt. Installieren mit: uv pip install -e ".[cloud]"',
              file=sys.stderr)
        return 3
    try:
        text = frage(anthropic.Anthropic(), args.modell, anweisung, nachricht)
    except ClaudeAntwortFehler as fehler:
        print(str(fehler), file=sys.stderr)
        return 3
    except anthropic.AuthenticationError:
        print("Anmeldung an der Anthropic-API abgelehnt (Schlüssel ungültig)", file=sys.stderr)
        return 3
    except anthropic.PermissionDeniedError:
        print("Der Zugang hat keine Berechtigung für dieses Modell", file=sys.stderr)
        return 3
    except anthropic.NotFoundError:
        print(f"Modell {args.modell} nicht gefunden", file=sys.stderr)
        return 3
    except anthropic.RateLimitError:
        print("Anfragelimit der Anthropic-API erreicht, später erneut versuchen", file=sys.stderr)
        return 3
    except anthropic.APIStatusError as fehler:
        print(f"Anthropic-API meldet Fehler {fehler.status_code}: {fehler.message}"[:400],
              file=sys.stderr)
        return 3
    except anthropic.APIConnectionError:
        print("Anthropic-API nicht erreichbar (Netzwerk)", file=sys.stderr)
        return 3
    except anthropic.AnthropicError as fehler:
        print(f"Anthropic-Bibliothek meldet: {fehler}"[:400].replace("\n", " "), file=sys.stderr)
        return 3
    except TypeError as fehler:
        # So meldet die Bibliothek, dass sie weder Schlüssel noch Anmeldung gefunden hat.
        if "authentication" not in str(fehler):
            raise
        print("Keine Zugangsdaten für die Anthropic-API gefunden "
              "(ANTHROPIC_API_KEY setzen oder `ant auth login` ausführen)", file=sys.stderr)
        return 3
    json.dump({"text": text}, sys.stdout, ensure_ascii=False)
    return 0


if __name__ == "__main__":
    sys.exit(main())
