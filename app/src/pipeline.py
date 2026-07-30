"""
Orchestrateur du pipeline complet AfriVoice AI.

`AfriVoicePipeline` assemble tous les composants et expose une méthode unique
`process` qui exécute la chaîne :

    Voix -> Whisper (STT) -> Détection langue -> Traduction -> Contexte (FAISS)
"""

from __future__ import annotations

from pathlib import Path
from typing import Dict, List, Optional, Union

import numpy as np

from utils.base import PipelineComponent
from utils.config import Config

from .lang_detector import build_detector
from .retrieval import VectorRetriever
from .speech_to_text import SpeechToText
from .translator import Translator


class AfriVoicePipeline(PipelineComponent):
    """Assemble et orchestre l'ensemble des composants du projet."""

    name = "pipeline"

    def __init__(self, config: Optional[Config] = None, use_rag: bool = False) -> None:
        super().__init__(config)
        self.stt = SpeechToText(self.config)
        self.translator = Translator(self.config)
        self.detector = build_detector(self.config, deep=False)
        self.retriever = VectorRetriever(self.config) if use_rag else None
        self.use_rag = use_rag

    def setup(self) -> "AfriVoicePipeline":
        """Prépare les composants lourds (chargement des modèles)."""
        self.stt.setup()
        self.translator.setup()
        if self.retriever is not None:
            self.retriever.setup()
        self._is_ready = True
        return self

    def index_context(self, documents: List[str]) -> None:
        """Alimente la base vectorielle FAISS pour la recherche de contexte."""
        if self.retriever is None:
            self.retriever = VectorRetriever(self.config)
        self.retriever.build_index(documents)
        self.use_rag = True

    def run(self, audio: Union[str, Path, np.ndarray], source_lang: Optional[str] = None) -> Dict:
        """Exécute le pipeline complet sur un audio.

        Args:
            audio: chemin de fichier ou signal numpy.
            source_lang: code de langue forcé ; sinon Whisper/detecteur décident.

        Returns:
            Dictionnaire structuré prêt à être renvoyé au frontend.
        """
        # 1) Transcription
        stt_out = self.stt(audio)
        text = stt_out["text"]

        # 2) Langue : on privilégie la langue passée, sinon celle de Whisper
        detected = source_lang or stt_out.get("language") or "wo_sn"

        # 3) Traduction vers le français
        translation = self.translator(text, source_lang=detected)

        # 4) Contexte RAG optionnel
        context: List[Dict] = []
        if self.use_rag and self.retriever is not None:
            context = [
                {"text": doc, "score": score}
                for doc, score in self.retriever(translation, top_k=3)
            ]

        return {
            "transcription": text,
            "detected_language": detected,
            "translation_fr": translation,
            "context": context,
        }
