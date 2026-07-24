"""
Routeur de recherche vectorielle contextuelle (RAG & FAISS).
"""

from fastapi import APIRouter, HTTPException, status

router = APIRouter(prefix="/retrieval", tags=["RAG & FAISS Search"])


@router.post(
    "/search",
    summary="Recherche d'informations contextuelles dans la base FAISS",
    description="Effectue une recherche par similarité cosinus dans l'index FAISS à l'aide d'embeddings multilingues.",
)
async def search_context() -> None:
    """
    Recherche vectorielle contextuelle.

    TODO (Mission 5 - RAG) :
    - Encodage de la requête textuelle avec SentenceTransformers.
    - Recherche des k-plus proches voisins dans l'index FAISS.
    - Restitution des contextes pertinents pour le moteur GenAI.
    """
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="La fonctionnalité de recherche vectorielle RAG / FAISS sera développée dans la Mission 5.",
    )
