"""
Brique de base de l'architecture : la classe abstraite `PipelineComponent`.

Tous les composants du pipeline (loader, preprocessing, détecteur de langue,
speech-to-text, traducteur, retrieval...) héritent de cette classe.
Cela impose un contrat commun (`run`) et fournit des services partagés
(logger, config, mesure de temps).
"""

from __future__ import annotations

import abc
import time
from typing import Any

from .config import Config
from .logger import get_logger


class PipelineError(Exception):
    """Exception métier commune à tout le pipeline AfriVoice."""


class PipelineComponent(abc.ABC):
    """Classe mère abstraite de tous les composants du pipeline.

    Démontre l'héritage : chaque étape concrète implémente `run` mais
    réutilise le logger, la configuration et le décorateur de mesure de temps.
    """

    #: Nom lisible du composant (surchargé par les sous-classes).
    name: str = "component"

    def __init__(self, config: Config | None = None) -> None:
        self.config = config or Config.default()
        self.logger = get_logger(f"afrivoice.{self.name}")
        self._is_ready = False

    # ------------------------------------------------------------------ #
    # Contrat abstrait
    # ------------------------------------------------------------------ #
    @abc.abstractmethod
    def run(self, *args: Any, **kwargs: Any) -> Any:
        """Exécute la logique principale du composant. À implémenter."""
        raise NotImplementedError

    # ------------------------------------------------------------------ #
    # Cycle de vie optionnel (chargement de modèles lourds, etc.)
    # ------------------------------------------------------------------ #
    def setup(self) -> "PipelineComponent":
        """Prépare le composant (chargement paresseux des modèles).

        Par défaut ne fait rien ; les sous-classes peuvent surcharger.
        """
        self._is_ready = True
        self.logger.info("Composant '%s' prêt.", self.name)
        return self

    @property
    def is_ready(self) -> bool:
        return self._is_ready

    # ------------------------------------------------------------------ #
    # Utilitaires partagés
    # ------------------------------------------------------------------ #
    def timed(self, func, *args: Any, **kwargs: Any) -> Any:
        """Exécute `func` en journalisant sa durée."""
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        self.logger.debug("%s a pris %.3fs", getattr(func, "__name__", "call"), elapsed)
        return result

    def __call__(self, *args: Any, **kwargs: Any) -> Any:
        """Permet d'appeler le composant comme une fonction : component(x)."""
        if not self._is_ready:
            self.setup()
        return self.run(*args, **kwargs)

    def __repr__(self) -> str:  # pragma: no cover - cosmétique
        return f"<{self.__class__.__name__} name={self.name!r} ready={self._is_ready}>"
