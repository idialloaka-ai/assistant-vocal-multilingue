"""
Schéma Pydantic pour la réponse de transcription ASR et d'upload multipart audio.
"""

from pydantic import BaseModel, Field


class TranscriptionResponse(BaseModel):
    """
    Réponse structurée de l'API d'upload et de transcription vocale Kasa.
    """

    filename: str = Field(..., description="Nom du fichier audio téléversé")
    content_type: str = Field(
        ..., description="Type MIME du fichier (ex: 'audio/wav', 'audio/webm')"
    )
    size_bytes: int = Field(..., description="Taille du fichier en octets")
    message: str = Field(
        "Fichier audio reçu avec succès",
        description="Message de confirmation de traitement",
    )
    text: str = Field(..., description="Texte transcrit ou simulation ASR")
    language: str = Field(
        ...,
        description="Nom de la langue détectée ou spécifiée ('Yoruba', 'Wolof', 'Fula', 'Hausa')",
    )
    language_code: str = Field(
        ..., description="Code ISO de la langue ('yo', 'wo', 'ff', 'ha')"
    )
    confidence: float = Field(
        ..., ge=0.0, le=1.0, description="Score de confiance (0.0 à 1.0)"
    )
    duration_seconds: float = Field(
        ..., description="Durée estimée de l'extrait audio en secondes"
    )
    translation: str | None = Field(
        None, description="Traduction française du texte transcrit"
    )
    wer_estimate: float | None = Field(
        None, description="Estimation du taux d'erreur de mot (WER)"
    )
