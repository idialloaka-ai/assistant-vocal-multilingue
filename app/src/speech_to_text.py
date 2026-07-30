"""
Transcription voix -> texte avec Whisper.

`SpeechToText` encapsule le modèle Whisper de HuggingFace. Il fournit aussi
la langue détectée par Whisper, utile en complément du classifieur ML.
"""

from __future__ import annotations

from pathlib import Path
from typing import Dict, Optional, Union

import numpy as np

from utils.base import PipelineComponent, PipelineError
from utils.config import Config


class SpeechToText(PipelineComponent):
    """Wrapper autour de Whisper pour la reconnaissance vocale."""

    name = "speech_to_text"

    def __init__(self, config: Optional[Config] = None) -> None:
        super().__init__(config)
        self._pipe = None

    def setup(self) -> "SpeechToText":
        """Charge paresseusement le pipeline Whisper (téléchargement lourd)."""
        try:
            from transformers import pipeline  # import paresseux
        except ImportError as exc:  # pragma: no cover
            raise PipelineError(
                "`transformers` est requis pour Whisper. Installez `pip install transformers`."
            ) from exc

        self.logger.info("Chargement de Whisper : %s", self.config.whisper_model)
        self._pipe = pipeline(
            task="automatic-speech-recognition",
            model=self.config.whisper_model,
            chunk_length_s=self.config.max_duration_s,
        )
        self._is_ready = True
        return self

    def run(self, audio: Union[str, Path, np.ndarray]) -> Dict[str, str]:
        """Transcrit un audio et retourne texte + langue détectée par Whisper.

        Args:
            audio: chemin de fichier ou tableau numpy déjà chargé.
        """
        if not self._is_ready:
            self.setup()

        source: Union[str, Dict] = (
            str(audio)
            if isinstance(audio, (str, Path))
            else {"array": np.asarray(audio, dtype=np.float32), "sampling_rate": self.config.sample_rate}
        )

        result = self._pipe(
            source,
            return_timestamps=False,
            generate_kwargs={"task": "transcribe"},
        )
        text = (result.get("text") if isinstance(result, dict) else str(result)).strip()
        self.logger.info("Transcription (%d caractères)", len(text))
        return {"text": text, "language": result.get("language", "") if isinstance(result, dict) else ""}
