"""
Chargement du dataset Google FLEURS.

`FleursLoader` télécharge (ou lit depuis le cache) le sous-ensemble de langues
africaines ciblées et renvoie un DataFrame pandas homogène.
"""

from __future__ import annotations

from typing import List, Optional

import pandas as pd

from utils.base import PipelineComponent, PipelineError
from utils.config import Config


class FleursLoader(PipelineComponent):
    """Charge le dataset multilingue Google FLEURS via HuggingFace `datasets`.

    Le résultat est normalisé sous forme de DataFrame avec des colonnes
    standard : `path`, `audio`, `transcription`, `language`, `duration`.
    """

    name = "loader"

    def __init__(self, config: Optional[Config] = None) -> None:
        super().__init__(config)
        self._languages = list(self.config.target_languages)

    def run(self, split: str = "train", limit: Optional[int] = None) -> pd.DataFrame:
        """Charge les données et retourne un DataFrame concaténé multi-langues.

        Args:
            split: split du dataset ("train", "validation", "test").
            limit: nombre max d'exemples par langue (utile pour un prototypage rapide).
        """
        try:
            from datasets import load_dataset  # import paresseux (dépendance lourde)
        except ImportError as exc:  # pragma: no cover
            raise PipelineError(
                "Le package `datasets` de HuggingFace est requis. "
                "Installez-le avec `pip install datasets`."
            ) from exc

        frames: List[pd.DataFrame] = []
        for lang in self._languages:
            self.logger.info("Chargement FLEURS langue=%s split=%s", lang, split)
            try:
                ds = load_dataset(
                    self.config.dataset_name, lang, split=split, trust_remote_code=True
                )
            except Exception as exc:  # noqa: BLE001
                self.logger.warning("Langue %s ignorée (%s)", lang, exc)
                continue

            if limit:
                ds = ds.select(range(min(limit, len(ds))))

            frames.append(self._to_dataframe(ds, lang))

        if not frames:
            raise PipelineError("Aucune donnée chargée : vérifiez la connexion / langues.")

        df = pd.concat(frames, ignore_index=True)
        self.logger.info("Dataset chargé : %d exemples, %d langues", len(df), df["language"].nunique())
        return df

    def _to_dataframe(self, ds, language: str) -> pd.DataFrame:
        """Convertit un dataset HuggingFace en DataFrame homogène."""
        records = []
        for row in ds:
            audio = row.get("audio", {}) or {}
            records.append(
                {
                    "path": audio.get("path"),
                    "array": audio.get("array"),
                    "sampling_rate": audio.get("sampling_rate"),
                    "transcription": row.get("transcription") or row.get("raw_transcription"),
                    "language": language,
                    "num_samples": row.get("num_samples"),
                }
            )
        return pd.DataFrame.from_records(records)
