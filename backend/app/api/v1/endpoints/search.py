"""
Endpoint API v1 pour la recherche multilingue RAG et FAISS.
"""

from fastapi import APIRouter, status

try:
    from backend.app.schemas.search import SearchQuery, SearchResponse, SearchResultItem
except ImportError:
    from app.schemas.search import SearchQuery, SearchResponse, SearchResultItem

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
    Simulation de recherche vectorielle FAISS typée Pydantic.
    """
    mock_items = [
        SearchResultItem(
            id="doc_yo_01",
            language="Yoruba",
            language_code="yo",
            match_score="98%",
            original_text='"Iye owo isu ni Lagos ti n lo soke lati igba ti ose koja, eyi ni n fa ifura..."',
            translation='Traduction : "Le prix de l\'igname à Lagos a augmenté depuis la semaine dernière..."',
            audio_duration="0:42",
            source="Actualités Lagos",
        ),
        SearchResultItem(
            id="doc_wo_02",
            language="Wolof",
            language_code="wo",
            match_score="85%",
            original_text='"Li am solo ci jaayu Lagos tay mooy ni ñu ngi wone ne iye owo isu..."',
            translation="Traduction : \"L'élément clé du commerce à Lagos aujourd'hui montre que les prix de l'igname sont...\"",
            audio_duration="1:15",
            source="Flux Régional",
        ),
        SearchResultItem(
            id="doc_ha_03",
            language="Hausa",
            language_code="ha",
            match_score="72%",
            original_text='"Kasuwar Lagos ta ga canjin farashi mai yawa a yau, musamman doya..."',
            translation='Traduction : "Le marché de Lagos a enregistré des changements de prix significatifs aujourd\'hui..."',
            audio_duration="0:58",
            source="Radio Communautaire",
        ),
    ]

    return SearchResponse(
        query=payload.query,
        detected_language="Anglais",
        total_matches=12,
        items=mock_items[: payload.top_k],
    )
