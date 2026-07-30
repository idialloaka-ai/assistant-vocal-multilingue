"""
Utilitaires audio : chargement, rééchantillonnage et normalisation.

On isole ces fonctions bas niveau ici pour que les composants du pipeline
restent concentrés sur la logique métier.
"""

from __future__ import annotations

from pathlib import Path
from typing import Tuple

import numpy as np

try:
    import librosa  # type: ignore
    _HAS_LIBROSA = True
except Exception:  # pragma: no cover - dépendance optionnelle
    _HAS_LIBROSA = False


def load_audio(path: str | Path, sample_rate: int = 16_000) -> Tuple[np.ndarray, int]:
    """Charge un fichier audio en mono et le rééchantillonne.

    Args:
        path: chemin du fichier audio.
        sample_rate: fréquence d'échantillonnage cible.

    Returns:
        Un tuple (signal, sample_rate).
    """
    if not _HAS_LIBROSA:
        raise RuntimeError(
            "librosa est requis pour charger l'audio. "
            "Installez-le via `pip install librosa`."
        )
    signal, sr = librosa.load(str(path), sr=sample_rate, mono=True)
    return signal.astype(np.float32), sr


def normalize_signal(signal: np.ndarray) -> np.ndarray:
    """Normalise l'amplitude d'un signal entre -1 et 1."""
    peak = np.max(np.abs(signal)) or 1.0
    return signal / peak


def duration_seconds(signal: np.ndarray, sample_rate: int) -> float:
    """Retourne la durée du signal en secondes."""
    return float(len(signal)) / float(sample_rate)


def pad_or_trim(signal: np.ndarray, sample_rate: int, max_duration_s: float) -> np.ndarray:
    """Tronque ou complète un signal à une durée maximale fixe."""
    max_len = int(sample_rate * max_duration_s)
    if len(signal) > max_len:
        return signal[:max_len]
    if len(signal) < max_len:
        return np.pad(signal, (0, max_len - len(signal)))
    return signal
