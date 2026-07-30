"""
Détection automatique de la langue parlée.

Ce module illustre l'héritage :
    - `BaseLanguageDetector` : contrat commun (entraînement, prédiction, sauvegarde).
    - `MLLanguageDetector`    : implémentation Machine Learning (RandomForest, XGBoost,
                                LightGBM, SVM).
    - `DeepLanguageDetector`  : implémentation Deep Learning (CNN sur spectrogrammes).

La fabrique `build_detector` choisit la bonne implémentation selon la config.
"""

from __future__ import annotations

import abc
import pickle
from pathlib import Path
from typing import Any, Dict, Optional

import numpy as np

from utils.base import PipelineComponent, PipelineError
from utils.config import Config


class BaseLanguageDetector(PipelineComponent):
    """Classe mère abstraite pour tous les détecteurs de langue."""

    name = "lang_detector"

    def __init__(self, config: Optional[Config] = None) -> None:
        super().__init__(config)
        self.model: Any = None
        self.classes_: list[str] = []

    # --- Contrat commun ------------------------------------------------ #
    @abc.abstractmethod
    def fit(self, X: np.ndarray, y: np.ndarray) -> "BaseLanguageDetector":
        """Entraîne le modèle."""

    @abc.abstractmethod
    def predict(self, X: np.ndarray) -> np.ndarray:
        """Prédit les codes de langue."""

    def predict_proba(self, X: np.ndarray) -> np.ndarray:
        """Retourne les probabilités par classe si disponible."""
        if hasattr(self.model, "predict_proba"):
            return self.model.predict_proba(X)
        raise PipelineError("Ce modèle ne supporte pas predict_proba.")

    def run(self, X: np.ndarray) -> np.ndarray:
        """Implémente le contrat PipelineComponent : prédiction."""
        return self.predict(X)

    # --- Persistance --------------------------------------------------- #
    def save(self, path: Optional[str | Path] = None) -> Path:
        path = Path(path or self.config.models_dir / f"{self.name}.pkl")
        with open(path, "wb") as fh:
            pickle.dump({"model": self.model, "classes": self.classes_}, fh)
        self.logger.info("Modèle sauvegardé : %s", path)
        return path

    def load(self, path: Optional[str | Path] = None) -> "BaseLanguageDetector":
        path = Path(path or self.config.models_dir / f"{self.name}.pkl")
        with open(path, "rb") as fh:
            data = pickle.load(fh)
        self.model = data["model"]
        self.classes_ = data["classes"]
        self._is_ready = True
        return self

    def evaluate(self, X: np.ndarray, y: np.ndarray) -> Dict[str, float]:
        """Calcule accuracy, precision, recall et F1 (macro)."""
        from sklearn.metrics import (
            accuracy_score,
            f1_score,
            precision_score,
            recall_score,
        )

        preds = self.predict(X)
        return {
            "accuracy": float(accuracy_score(y, preds)),
            "precision": float(precision_score(y, preds, average="macro", zero_division=0)),
            "recall": float(recall_score(y, preds, average="macro", zero_division=0)),
            "f1": float(f1_score(y, preds, average="macro", zero_division=0)),
        }


class MLLanguageDetector(BaseLanguageDetector):
    """Détecteur basé sur des modèles ML classiques scikit-learn / boosting."""

    name = "lang_detector_ml"

    def setup(self) -> "MLLanguageDetector":
        """Instancie le modèle selon `config.classifier_type`."""
        kind = self.config.classifier_type
        rs = self.config.random_state

        if kind == "random_forest":
            from sklearn.ensemble import RandomForestClassifier

            self.model = RandomForestClassifier(n_estimators=300, random_state=rs, n_jobs=-1)
        elif kind == "svm":
            from sklearn.svm import SVC

            self.model = SVC(kernel="rbf", probability=True, random_state=rs)
        elif kind == "xgboost":
            from xgboost import XGBClassifier  # type: ignore

            self.model = XGBClassifier(
                n_estimators=300, random_state=rs, use_label_encoder=False, eval_metric="mlogloss"
            )
        elif kind == "lightgbm":
            from lightgbm import LGBMClassifier  # type: ignore

            self.model = LGBMClassifier(n_estimators=300, random_state=rs)
        else:
            raise PipelineError(f"Type de classifieur inconnu : {kind}")

        self.logger.info("Classifieur ML initialisé : %s", kind)
        self._is_ready = True
        return self

    def fit(self, X: np.ndarray, y: np.ndarray) -> "MLLanguageDetector":
        if not self._is_ready:
            self.setup()
        self.logger.info("Entraînement ML sur X=%s", X.shape)
        self.model.fit(X, y)
        self.classes_ = list(np.unique(y))
        return self

    def predict(self, X: np.ndarray) -> np.ndarray:
        if self.model is None:
            raise PipelineError("Modèle non entraîné.")
        return self.model.predict(X)


class DeepLanguageDetector(BaseLanguageDetector):
    """Détecteur basé sur un CNN opérant sur des spectrogrammes Mel.

    Illustre l'extension de la classe mère vers le Deep Learning (Keras/TF).
    """

    name = "lang_detector_dl"

    def __init__(self, config: Optional[Config] = None, num_classes: int = 9) -> None:
        super().__init__(config)
        self.num_classes = num_classes

    def setup(self) -> "DeepLanguageDetector":
        try:
            import tensorflow as tf  # type: ignore
        except ImportError as exc:  # pragma: no cover
            raise PipelineError("TensorFlow est requis pour le détecteur Deep Learning.") from exc

        self.model = tf.keras.Sequential(
            [
                tf.keras.layers.Input(shape=(128, None, 1)),
                tf.keras.layers.Conv2D(32, 3, activation="relu", padding="same"),
                tf.keras.layers.MaxPooling2D(),
                tf.keras.layers.Conv2D(64, 3, activation="relu", padding="same"),
                tf.keras.layers.GlobalAveragePooling2D(),
                tf.keras.layers.Dense(128, activation="relu"),
                tf.keras.layers.Dropout(0.3),
                tf.keras.layers.Dense(self.num_classes, activation="softmax"),
            ]
        )
        self.model.compile(
            optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"]
        )
        self._is_ready = True
        return self

    def fit(self, X: np.ndarray, y: np.ndarray, epochs: int = 15) -> "DeepLanguageDetector":
        if not self._is_ready:
            self.setup()
        self.model.fit(X, y, epochs=epochs, validation_split=0.1)
        self.classes_ = list(np.unique(y))
        return self

    def predict(self, X: np.ndarray) -> np.ndarray:
        if self.model is None:
            raise PipelineError("Modèle non entraîné.")
        return self.model.predict(X).argmax(axis=1)


def build_detector(config: Optional[Config] = None, deep: bool = False) -> BaseLanguageDetector:
    """Fabrique qui retourne le détecteur adapté (polymorphisme)."""
    config = config or Config.default()
    detector: BaseLanguageDetector = (
        DeepLanguageDetector(config) if deep else MLLanguageDetector(config)
    )
    return detector
