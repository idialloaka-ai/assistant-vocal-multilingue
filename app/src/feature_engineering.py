"""
Extraction de caractéristiques audio.

`FeatureEngineer` transforme un signal brut en features exploitables par les
modèles de Machine Learning (MFCC agrégés) et de Deep Learning (spectrogrammes
Mel).
"""

from __future__ import annotations

from typing import Optional

import numpy as np
import pandas as pd

from utils.base import PipelineComponent, PipelineError
from utils.config import Config

try:
    import librosa  # type: ignore
    _HAS_LIBROSA = True
except Exception:  # pragma: no cover
    _HAS_LIBROSA = False


class FeatureEngineer(PipelineComponent):
    """Génère des features audio (MFCC, spectrogrammes Mel)."""

    name = "feature_engineering"

    def __init__(self, config: Optional[Config] = None) -> None:
        super().__init__(config)
        if not _HAS_LIBROSA:
            self.logger.warning("librosa indisponible : l'extraction de features échouera.")

    def run(self, df: pd.DataFrame) -> pd.DataFrame:
        """Ajoute une colonne `features` (vecteur MFCC) au DataFrame."""
        if not _HAS_LIBROSA:
            raise PipelineError("librosa est requis pour l'extraction de features.")

        self.logger.info("Extraction MFCC sur %d exemples", len(df))
        df = df.copy()
        df["features"] = df["array"].apply(self.extract_mfcc_vector)
        return df

    def extract_mfcc_vector(self, signal: np.ndarray) -> np.ndarray:
        """Extrait un vecteur de features MFCC agrégé (moyenne + écart-type).

        Ce format compact (taille fixe) convient aux modèles ML classiques.
        """
        signal = np.asarray(signal, dtype=np.float32)
        mfcc = librosa.feature.mfcc(
            y=signal, sr=self.config.sample_rate, n_mfcc=self.config.n_mfcc
        )
        # Agrégation temporelle : moyenne et écart-type par coefficient.
        return np.concatenate([mfcc.mean(axis=1), mfcc.std(axis=1)]).astype(np.float32)

    def extract_mel_spectrogram(self, signal: np.ndarray) -> np.ndarray:
        """Extrait un spectrogramme Mel (2D) pour un CNN/LSTM."""
        signal = np.asarray(signal, dtype=np.float32)
        mel = librosa.feature.melspectrogram(
            y=signal, sr=self.config.sample_rate, n_mels=128
        )
        return librosa.power_to_db(mel, ref=np.max).astype(np.float32)

    def to_matrix(self, df: pd.DataFrame) -> np.ndarray:
        """Empile la colonne `features` en une matrice X (n_samples, n_features)."""
        return np.vstack(df["features"].to_list())
