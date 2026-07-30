"""
Configuration centralisée du projet AfriVoice AI.

On utilise une dataclass pour regrouper tous les hyper-paramètres et chemins,
ce qui évite de disperser des constantes magiques dans le code.
"""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import List


# Racine du projet (dossier app/)
BASE_DIR = Path(__file__).resolve().parent.parent


@dataclass
class Config:
    """Regroupe toute la configuration du pipeline.

    Les valeurs peuvent être surchargées via des variables d'environnement,
    ce qui est pratique pour un déploiement (Docker, cloud, etc.).
    """

    # --- Chemins ---
    base_dir: Path = BASE_DIR
    data_dir: Path = BASE_DIR / "data"
    models_dir: Path = BASE_DIR / "models"

    # --- Dataset Google FLEURS ---
    dataset_name: str = "google/fleurs"
    # Sous-ensemble de langues africaines ciblées par le projet.
    target_languages: List[str] = field(
        default_factory=lambda: [
            "wo_sn",  # Wolof
            "yo_ng",  # Yoruba
            "ha_ng",  # Hausa
            "ff_sn",  # Fulfulde / Pulaar
            "ln_cd",  # Lingala
            "bm_ml",  # Bambara
            "sw_ke",  # Swahili
            "ig_ng",  # Igbo
            "am_et",  # Amharique
        ]
    )

    # --- Audio ---
    sample_rate: int = 16_000
    n_mfcc: int = 40
    max_duration_s: float = 30.0

    # --- Modèles ---
    whisper_model: str = "openai/whisper-small"
    translation_model: str = "facebook/nllb-200-distilled-600M"
    embedding_model: str = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
    target_translation_lang: str = "fra_Latn"  # Français (code NLLB)

    # --- Classifieur langue (ML) ---
    classifier_type: str = "random_forest"  # random_forest | xgboost | lightgbm | svm
    random_state: int = 42

    # --- Serveur ---
    host: str = "0.0.0.0"
    port: int = 8000

    def __post_init__(self) -> None:
        """Applique les surcharges via variables d'environnement et crée les dossiers."""
        self.whisper_model = os.getenv("AFRIVOICE_WHISPER_MODEL", self.whisper_model)
        self.translation_model = os.getenv(
            "AFRIVOICE_TRANSLATION_MODEL", self.translation_model
        )
        self.port = int(os.getenv("AFRIVOICE_PORT", self.port))

        for directory in (self.data_dir, self.models_dir):
            directory.mkdir(parents=True, exist_ok=True)

    @classmethod
    def default(cls) -> "Config":
        """Fabrique une configuration par défaut (raccourci lisible)."""
        return cls()
