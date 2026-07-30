"""
Package src : contient toutes les étapes métier du pipeline AfriVoice AI.

Chaque module expose une classe qui hérite de `utils.base.PipelineComponent`.
"""

from .loader import FleursLoader
from .preprocessing import Preprocessor
from .feature_engineering import FeatureEngineer
from .lang_detector import (
    BaseLanguageDetector,
    MLLanguageDetector,
    DeepLanguageDetector,
    build_detector,
)
from .speech_to_text import SpeechToText
from .translator import Translator
from .retrieval import VectorRetriever
from .pipeline import AfriVoicePipeline

__all__ = [
    "AfriVoicePipeline",
    "FleursLoader",
    "Preprocessor",
    "FeatureEngineer",
    "BaseLanguageDetector",
    "MLLanguageDetector",
    "DeepLanguageDetector",
    "build_detector",
    "SpeechToText",
    "Translator",
    "VectorRetriever",
]
