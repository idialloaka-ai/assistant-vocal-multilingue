"""
Endpoint API v1 pour la recherche multilingue RAG et FAISS.
"""

from fastapi import APIRouter, status

try:
    from backend.app.schemas.search import SearchQuery, SearchResponse, SearchResultItem
    from backend.app.services.faiss_service import faiss_service
except ImportError:
    from app.schemas.search import SearchQuery, SearchResponse, SearchResultItem
    from app.services.faiss_service import faiss_service

router = APIRouter(tags=["Recherche Vectorielle & RAG"])


@router.post(
    "/search",
    response_model=SearchResponse,
    status_code=status.HTTP_200_OK,
    summary="Recherche vectorielle multilingue (RAG / FAISS)",
    description="Effectue une recherche sémantique dans le corpus multilingue FAISS à l'aide d'embeddings SentenceTransformers.",
)
async def search_multilingual(payload: SearchQuery) -> SearchResponse:
    """
    Exécute une recherche vectorielle FAISS sur la requête utilisateur.
    """
    query_lower = payload.query.lower()
    detected_lang = "Français"
    if any(
        w in query_lower
        for w in ["price", "market", "food", "inflation", "report", "lagos"]
    ):
        detected_lang = "Anglais"
    elif any(w in query_lower for w in ["isu", "owo", "yoruba"]):
        detected_lang = "Yoruba"
    elif any(w in query_lower for w in ["wolof", "ñu ngi", "marse"]):
        detected_lang = "Wolof"
    elif any(w in query_lower for w in ["fula", "peul", " Remoo"]):
        detected_lang = "Fula"

    formatted_items, latency_ms = faiss_service.search(
        query_text=payload.query,
        top_k=payload.top_k,
        languages=payload.languages,
        min_score=payload.min_score,
    )

    items = [SearchResultItem(**item) for item in formatted_items]

    return SearchResponse(
        query=payload.query,
        detected_language=detected_lang,
        total_matches=len(items),
        latency_ms=round(latency_ms, 2),
        items=items,
    )
