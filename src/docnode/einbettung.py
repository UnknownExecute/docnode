"""Schritt 4: Bedeutungsvektoren je Abschnitt.

`BgeM3Einbetter` ist das echte Modell (lokal abgelegt, läuft ohne Grafikkarte).
`HashEinbetter` ist ein schneller Ersatz ohne Modell für Tests und Trockenläufe.
Er versteht keine Bedeutung, nur Buchstabenfolgen. Zahlen damit sagen nichts
über die Qualität der Bedeutungssuche.

`lade_modell` ist die einzige Funktion im ganzen Paket, die ins Netz greift.
Sie wird nur vom Befehl `docnode modell-laden` aufgerufen.
"""

from __future__ import annotations

import hashlib
import os
import re
from pathlib import Path
from typing import Protocol

import numpy as np

MODELL_NAME = "BAAI/bge-m3"
STANDARD_MODELLPFAD = Path("modelle/bge-m3")


class Einbetter(Protocol):
    name: str
    dimension: int

    def einbetten(self, texte: list[str]) -> np.ndarray:
        """Gibt ein float32-Feld (Anzahl x dimension) mit Einheitsvektoren zurück."""
        ...


class HashEinbetter:
    """Zeichen-Trigramme in feste Fächer gehasht. Deterministisch, ohne Modell."""

    name = "hash"

    def __init__(self, dimension: int = 256):
        self.dimension = dimension

    def einbetten(self, texte: list[str]) -> np.ndarray:
        feld = np.zeros((len(texte), self.dimension), dtype=np.float32)
        for zeile, text in enumerate(texte):
            for wort in re.findall(r"\w+", text.lower()):
                wort = f"#{wort}#"
                for i in range(len(wort) - 2):
                    h = hashlib.blake2b(wort[i : i + 3].encode(), digest_size=4).digest()
                    feld[zeile, int.from_bytes(h, "little") % self.dimension] += 1.0
        norm = np.linalg.norm(feld, axis=1, keepdims=True)
        norm[norm == 0] = 1.0
        return feld / norm


class BgeM3Einbetter:
    """BGE-M3 (dichte Vektoren, 1024 Dimensionen) über sentence-transformers."""

    name = "bge-m3"
    dimension = 1024

    def __init__(
        self,
        modellpfad: Path = STANDARD_MODELLPFAD,
        *,
        stapel: int = 8,
        max_tokens: int = 1024,
        geraet: str = "cpu",
        threads: int | None = None,
    ):
        modellpfad = Path(modellpfad)
        if not (modellpfad / "config.json").exists():
            raise FileNotFoundError(
                f"Modell nicht gefunden unter {modellpfad}. "
                "Einmalig mit `docnode modell-laden` ablegen."
            )
        os.environ["HF_HUB_OFFLINE"] = "1"
        os.environ["TRANSFORMERS_OFFLINE"] = "1"
        os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")
        import torch
        from sentence_transformers import SentenceTransformer

        if threads:
            torch.set_num_threads(threads)
        self._modell = SentenceTransformer(
            str(modellpfad), device=geraet, local_files_only=True
        )
        self._modell.max_seq_length = max_tokens
        self._stapel = stapel
        self.geraet = geraet

    def einbetten(self, texte: list[str]) -> np.ndarray:
        if not texte:
            return np.zeros((0, self.dimension), dtype=np.float32)
        vektoren = self._modell.encode(
            texte,
            batch_size=self._stapel,
            normalize_embeddings=True,
            convert_to_numpy=True,
            show_progress_bar=False,
        )
        return np.asarray(vektoren, dtype=np.float32)


def erzeuge_einbetter(name: str, modellpfad: Path | None = None) -> Einbetter | None:
    """Fabrik für den Befehlszeilenschalter --einbetter."""
    if name in ("keiner", "", None):
        return None
    if name == "hash":
        return HashEinbetter()
    if name == "bge-m3":
        return BgeM3Einbetter(modellpfad or STANDARD_MODELLPFAD)
    raise ValueError(f"Unbekannter Einbetter: {name}")


def lade_modell(ziel: Path = STANDARD_MODELLPFAD) -> Path:
    """Legt BGE-M3 einmalig lokal ab. Der einzige Netzwerkzugriff des Pakets."""
    from huggingface_hub import snapshot_download

    ziel = Path(ziel)
    ziel.mkdir(parents=True, exist_ok=True)
    snapshot_download(
        MODELL_NAME,
        local_dir=str(ziel),
        # ONNX-Fassung, Bilder und die Köpfe für Sparse/ColBERT werden nicht gebraucht
        ignore_patterns=["onnx/*", "imgs/*", "*.onnx", "*.onnx_data", "*.jpg", "*.png",
                         "colbert_linear.pt", "sparse_linear.pt"],
    )
    return ziel
