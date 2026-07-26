"""
Suite de tests unitaires pour le service FAISS et l'endpoint de recherche RAG v1 (/api/v1/search).
"""

import pytest
from fastapi.testclient import TestClient

try:
    from backend.app.main import app
    from backend.app.services.faiss_service import FAISSService, faiss_service
except ImportError:
    from app.main import app
    from app.services.faiss_service import FAISSService, faiss_service

client = TestClient(app)


def test_faiss_service_initialization() -> None:
    """
    Vérifie que FAISSService s'initialise correctement et charge le corpus par défaut.
    """
    service = FAISSService()
    assert len(service.documents) > 0
    assert service.embedding_dim > 0


def test_faiss_service_add_document() -> None:
    """
    Vérifie l'ajout d'un nouveau document dans le store FAISS.
    """
    service = FAISSService()
    initial_count = len(service.documents)

    service.add_document(
        doc_id="doc_test_99",
        original_text="Test text in Yoruba language",
        translation="Traduction de test",
        language="Yoruba",
        language_code="yo",
        audio_duration="0:30",
        source="Test Unit"
    )

    assert len(service.documents) == initial_count + 1
    assert service.documents[-1]["id"] == "doc_test_99"


def test_faiss_service_search_query() -> None:
    """
    Vérifie l'exécution d'une recherche sémantique avec retour de résultats classés.
    """
    items, latency_ms = faiss_service.search("Prix du marché à Lagos", top_k=5)

    assert isinstance(items, list)
    assert len(items) > 0
    assert latency_ms >= 0.0
    assert "match_score" in items[0]
    assert "original_text" in items[0]
    assert "translation" in items[0]


def test_faiss_service_language_filtering() -> None:
    """
    Vérifie que le filtrage par langues restreint correctement les résultats.
    """
    # Filtrer uniquement pour Yoruba ('yo')
    items_yo, _ = faiss_service.search("Lagos market price", top_k=5, languages=["yo"])
    for item in items_yo:
        assert item["language_code"] in ["yo", "Yoruba"]

    # Filtrer uniquement pour Wolof ('wo')
    items_wo, _ = faiss_service.search("Lagos market price", top_k=5, languages=["wo"])
    for item in items_wo:
        assert item["language_code"] in ["wo", "Wolof"]


def test_api_v1_search_endpoint_success() -> None:
    """
    Vérifie le bon fonctionnement de l'endpoint API v1 POST /api/v1/search.
    """
    payload = {
        "query": "Prix du marché à Lagos",
        "top_k": 3,
        "languages": ["yo", "wo"]
    }

    response = client.post("/api/v1/search", json=payload)
    assert response.status_code == 200

    data = response.json()
    assert data["query"] == "Prix du marché à Lagos"
    assert "detected_language" in data
    assert "total_matches" in data
    assert "latency_ms" in data
    assert len(data["items"]) <= 3
    assert len(data["items"]) > 0

    first_item = data["items"][0]
    assert "id" in first_item
    assert "language" in first_item
    assert "match_score" in first_item
    assert "original_text" in first_item
    assert "translation" in first_item
