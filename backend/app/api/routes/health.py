"""
Routes de contrôle et d'état de santé de l'application Kasa.
"""

from typing import Dict
from fastapi import APIRouter

try:
    from app.core.config import settings
except ImportError:
    from backend.app.core.config import settings

router = APIRouter(tags=["Health & Status"])


@router.get(
    "/",
    summary="Informations de l'application",
    description="Retourne le nom de l'application, la version actuelle et son statut de fonctionnement."
)
async def get_root_info() -> Dict[str, str]:
    """
    Endpoint racine retournant les métadonnées de base de l'application.
    """
    return {
        "application": settings.APP_NAME,
        "version": settings.VERSION,
        "status": "running"
    }


@router.get(
    "/health",
    summary="Vérification de l'état de santé",
    description="Endpoint utilisé pour les sondes de santé (health checks) et le monitoring."
)
async def get_health_status() -> Dict[str, str]:
    """
    Endpoint de santé indiquant le bon fonctionnement du serveur backend.
    """
    return {
        "status": "healthy"
    }
