"""
Prétraitement des données FLEURS.

`Preprocessor` nettoie le DataFrame : suppression des valeurs manquantes,
normalisation des labels de langue, calcul de la durée et normalisation audio.
"""

from __future__ import annotations

from typing import Optional

import numpy as np
import pandas as pd

from utils.audio_utils import normalize_signal
from utils.base import PipelineComponent
from utils.config import Config


# Correspondance code FLEURS -> nom lisible de langue africaine.
LANGUAGE_LABELS = {
    "wo_sn": "Wolof",
    "yo_ng": "Yoruba",
    "ha_ng": "Hausa",
    "ff_sn": "Fulfulde",
    "ln_cd": "Lingala",
    "bm_ml": "Bambara",
    "sw_ke": "Swahili",
    "ig_ng": "Igbo",
    "am_et": "Amharique",
}


class Preprocessor(PipelineComponent):
    """Nettoie et normalise le DataFrame issu du loader."""

    name = "preprocessing"

    def __init__(self, config: Optional[Config] = None) -> None:
        super().__init__(config)

    def run(self, df: pd.DataFrame) -> pd.DataFrame:
        """Applique la chaîne complète de nettoyage.

        Étapes : dropna -> normalisation labels -> durée -> normalisation audio.
        """
        self.logger.info("Prétraitement de %d exemples", len(df))
        df = self._drop_missing(df)
        df = self._normalize_labels(df)
        df = self._compute_duration(df)
        df = self._normalize_audio(df)
        self.logger.info("Prétraitement terminé : %d exemples valides", len(df))
        return df.reset_index(drop=True)

    # ------------------------------------------------------------------ #
    def _drop_missing(self, df: pd.DataFrame) -> pd.DataFrame:
        """Supprime les lignes sans audio ou sans transcription."""
        before = len(df)
        df = df.dropna(subset=["array", "transcription", "language"])
        df = df[df["transcription"].str.strip().astype(bool)]
        self.logger.debug("Valeurs manquantes supprimées : %d", before - len(df))
        return df

    def _normalize_labels(self, df: pd.DataFrame) -> pd.DataFrame:
        """Nettoie les transcriptions et ajoute un label lisible + un code entier."""
        df = df.copy()
        df["transcription"] = (
            df["transcription"].str.lower().str.strip().str.replace(r"\s+", " ", regex=True)
        )
        df["language_name"] = df["language"].map(LANGUAGE_LABELS).fillna(df["language"])
        df["label"] = df["language"].astype("category").cat.codes
        return df

    def _compute_duration(self, df: pd.DataFrame) -> pd.DataFrame:
        """Calcule la durée (s) à partir du nombre d'échantillons."""
        df = df.copy()

        def _dur(row) -> float:
            sr = row.get("sampling_rate") or self.config.sample_rate
            arr = row.get("array")
            n = len(arr) if arr is not None else (row.get("num_samples") or 0)
            return float(n) / float(sr) if sr else 0.0

        df["duration"] = df.apply(_dur, axis=1)
        # Filtre les audios trop longs.
        df = df[df["duration"] <= self.config.max_duration_s]
        return df

    def _normalize_audio(self, df: pd.DataFrame) -> pd.DataFrame:
        """Normalise l'amplitude de chaque signal audio."""
        df = df.copy()
        df["array"] = df["array"].apply(
            lambda a: normalize_signal(np.asarray(a, dtype=np.float32)) if a is not None else a
        )
        return df
