"""
Schéma Pydantic pour la vérification de santé (Health Check) de l'API Kasa.
"""

from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    """
    Réponse de santé du serveur backend FastAPI Kasa.
    """

    status: str = Field(
        ..., description="Statut du serveur ('healthy', 'degraded', 'offline')"
    )
    version: str = Field(..., description="Version actuelle de l'application API Kasa")
    environment: str = Field(
        ..., description="Environnement d'exécution ('development', 'production')"
    )
    timestamp: str = Field(..., description="Horodatage ISO de la vérification")
