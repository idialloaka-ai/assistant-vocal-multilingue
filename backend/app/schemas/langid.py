"""
Schémas de validation Pydantic pour l'identification de la langue (LangID).
"""

from pydantic import BaseModel, Field


class LanguageConfidence(BaseModel):
    """
    Détails du score de confiance pour une langue spécifique.
    """

    code: str = Field(..., description="Code ISO de la langue ('yo', 'wo', 'ff')")
    name: str = Field(
        ..., description="Nom complet de la langue ('Yoruba', 'Wolof', 'Fula')"
    )
    confidence: float = Field(
        ..., ge=0.0, le=1.0, description="Score de probabilité (0.0 à 1.0)"
    )


class LanguagePredictResponse(BaseModel):
    """
    Réponse structurée de l'API d'identification de langue.
    """

    detected_language: str = Field(
        ..., description="Nom de la langue détectée avec la plus haute probabilité"
    )
    language_code: str = Field(
        ..., description="Code ISO 639-1 / BCP-47 de la langue détectée"
    )
    confidence: float = Field(
        ..., ge=0.0, le=1.0, description="Niveau de confiance principal (0.0 à 1.0)"
    )
    probabilities: dict[str, float] = Field(
        ...,
        description="Distribution des probabilités pour l'ensemble des langues supportées",
    )
    inference_time_ms: float = Field(
        ..., description="Temps de calcul en millisecondes"
    )
    audio_duration_seconds: float | None = Field(
        None, description="Durée totale de l'extrait audio analysé en secondes"
    )
