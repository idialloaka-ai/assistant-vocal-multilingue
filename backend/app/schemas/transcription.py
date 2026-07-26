"""
Schéma Pydantic pour la réponse de transcription ASR Whisper.
"""

from pydantic import BaseModel, Field


class TranscriptionResponse(BaseModel):
    """
    Réponse structurée de l'API de transcription vocale.
    """

    text: str = Field(
        ..., description="Texte transcrit à partir de l'enregistrement audio"
    )
    language: str = Field(
        ...,
        description="Nom de la langue détectée ou spécifiée ('Yoruba', 'Wolof', 'Fula', 'Hausa')",
    )
    language_code: str = Field(
        ..., description="Code ISO de la langue ('yo', 'wo', 'ff', 'ha')"
    )
    confidence: float = Field(
        ...,
        ge=0.0,
        le=1.0,
        description="Score de confiance de la transcription (0.0 à 1.0)",
    )
    duration_seconds: float = Field(
        ..., description="Durée de l'extrait audio en secondes"
    )
    translation: str | None = Field(
        None, description="Traduction française ou anglaise du texte transcrit"
    )
    wer_estimate: float | None = Field(
        None, description="Estimation du taux d'erreur de mot (WER)"
    )
