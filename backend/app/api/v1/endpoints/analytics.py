"""
Endpoint API v1 pour les statistiques globales Kasa (Macro-F1, Recall@k, WER/CER, LoRA Fine-Tuning).
"""

from fastapi import APIRouter, status

try:
    from backend.app.schemas.analytics import AnalyticsResponse
    from backend.app.services.analytics_service import analytics_service
except ImportError:
    from app.schemas.analytics import AnalyticsResponse
    from app.services.analytics_service import analytics_service

router = APIRouter(tags=["Statistiques & Métriques IA"])


@router.get(
    "/analytics",
    response_model=AnalyticsResponse,
    status_code=status.HTTP_200_OK,
    summary="Statistiques d'évaluation IA Kasa",
    description="Retourne le score Macro-F1, les métriques Recall@k FAISS, l'évaluation comparée LoRA (WER/CER) et la répartition régionale.",
)
async def get_analytics() -> AnalyticsResponse:
    """
    Retourne les métriques d'évaluation IA actuelles issues d'AnalyticsService.
    """
    summary = analytics_service.get_analytics_summary()
    return AnalyticsResponse(**summary)
