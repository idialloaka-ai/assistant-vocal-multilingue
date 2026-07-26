"""
Schémas Pydantic pour la recherche vectorielle multilingue RAG et FAISS.
"""

from typing import List, Optional
from pydantic import BaseModel, Field


class SearchQuery(BaseModel):
    """
    Requête de recherche multilingue envoyée au moteur RAG / FAISS.
    """

    query: str = Field(
        ..., description="Texte ou question de recherche (ex: 'Prix du marché à Lagos')"
    )
    languages: Optional[List[str]] = Field(
        None,
        description="Liste optionnelle de filtres de langues ('yo', 'wo', 'ff', 'ha')",
    )
    top_k: int = Field(
        5, ge=1, le=20, description="Nombre d'éléments les plus pertinents à retourner"
    )
    min_score: float = Field(
        0.0, ge=0.0, le=1.0, description="Seuil minimal de similarité cosinus (0.0 à 1.0)"
    )


class SearchResultItem(BaseModel):
    """
    Élément de résultat de recherche vectorielle FAISS.
    """

    id: str = Field(..., description="Identifiant unique du document ou passage audio")
    language: str = Field(
        ...,
        description="Nom de la langue de l'extrait ('Yoruba', 'Wolof', 'Fula', 'Hausa')",
    )
    language_code: str = Field(..., description="Code ISO de la langue")
    match_score: str = Field(
        ..., description="Score de pertinence au format pourcentage (ex: '98%')"
    )
    original_text: str = Field(
        ..., description="Citation ou texte original dans la langue cible"
    )
    translation: str = Field(..., description="Traduction française du résultat")
    audio_duration: str = Field(
        ..., description="Durée de l'extrait audio (ex: '0:42')"
    )
    source: str = Field(
        ...,
        description="Source de l'enregistrement (ex: 'Lagos News', 'Flux Régional')",
    )
    audio_url: Optional[str] = Field(
        None, description="URL du fichier audio correspondant"
    )


class SearchResponse(BaseModel):
    """
    Réponse complète de la recherche multilingue RAG.
    """

    query: str = Field(..., description="Requête originale de l'utilisateur")
    detected_language: str = Field(..., description="Langue détectée dans la requête")
    total_matches: int = Field(
        ..., description="Nombre total de correspondances trouvées"
    )
    latency_ms: float = Field(
        0.0, description="Latence de recherche vectorielle en millisecondes"
    )
    items: List[SearchResultItem] = Field(
        ..., description="Liste des résultats les plus pertinents"
    )
