"""
Routeur principal agrégeant l'ensemble des endpoints API v1 Kasa.
"""

from fastapi import APIRouter

try:
    from backend.app.api.v1.endpoints import analytics, langid, search, transcribe
except ImportError:
    from app.api.v1.endpoints import analytics, langid, search, transcribe

api_v1_router = APIRouter(prefix="/api/v1")

# Enregistrement des sous-routeurs v1
api_v1_router.include_router(transcribe.router)
api_v1_router.include_router(langid.router)
api_v1_router.include_router(search.router)
api_v1_router.include_router(analytics.router)
