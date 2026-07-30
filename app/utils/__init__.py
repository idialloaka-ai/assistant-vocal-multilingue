"""
Package utils : composants transversaux réutilisables par tout le pipeline.

Expose les briques de base (classe abstraite PipelineComponent, configuration,
journalisation et utilitaires audio) pour éviter les imports profonds ailleurs
dans le projet.
"""

from .base import PipelineComponent, PipelineError
from .config import Config
from .logger import get_logger
from . import audio_utils

__all__ = [
    "PipelineComponent",
    "PipelineError",
    "Config",
    "get_logger",
    "audio_utils",
]
