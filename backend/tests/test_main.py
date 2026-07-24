"""
Suite de tests unitaires pour l'application FastAPI Kasa.

Valide les endpoints de base (/ et /health) ainsi que les réponses 501 des stubs API.
"""

import pytest
from fastapi.testclient import TestClient

try:
    from app.main import app
except ImportError:
    from backend.app.main import app

client = TestClient(app)


def test_root_endpoint() -> None:
    """
    Vérifie que l'endpoint racine GET / répond correctement avec les métadonnées de l'application.
    """
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["application"] == "Kasa"
    assert data["version"] == "0.1.0"
    assert data["status"] == "running"


def test_health_endpoint() -> None:
    """
    Vérifie que l'endpoint de santé GET /health répond avec le statut healthy.
    """
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"


@pytest.mark.parametrize("endpoint", [
    "/audio/upload",
    "/langid/predict",
    "/asr/transcribe",
    "/retrieval/search"
])
def test_stub_endpoints_return_501(endpoint: str) -> None:
    """
    Vérifie que les endpoints non encore implémentés renvoient un code HTTP 501 Not Implemented.
    """
    response = client.post(endpoint)
    assert response.status_code == 501
    assert "detail" in response.json()
