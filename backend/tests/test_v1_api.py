"""
Suite de tests unitaires et d'intégration pour les endpoints API v1 Kasa.
"""

from fastapi.testclient import TestClient

try:
    from backend.app.main import app
    from backend.app.schemas.analytics import AnalyticsResponse
    from backend.app.schemas.search import SearchResponse
    from backend.app.schemas.transcription import TranscriptionResponse
except ImportError:
    from app.main import app

client = TestClient(app)


def test_v1_audio_transcribe():
    """
    Test de l'endpoint POST /api/v1/audio/transcribe avec un fichier audio factice.
    """
    files = {
        "file": ("test_recording.wav", b"RIFF....WAVEfmt ...data....", "audio/wav")
    }
    response = client.post("/api/v1/audio/transcribe", files=files)

    assert response.status_code == 200
    data = response.json()
    assert "text" in data
    assert "language" in data
    assert "confidence" in data
    assert data["confidence"] > 0
    assert data["language_code"] in ["yo", "wo", "ff", "ha"]


def test_v1_search():
    """
    Test de l'endpoint POST /api/v1/search avec un payload de recherche RAG.
    """
    payload = {"query": "Prix du marché à Lagos", "top_k": 3}
    response = client.post("/api/v1/search", json=payload)

    assert response.status_code == 200
    data = response.json()
    assert data["query"] == "Prix du marché à Lagos"
    assert "total_matches" in data
    assert len(data["items"]) <= 3
    assert data["items"][0]["language_code"] in ["yo", "wo", "ff", "ha"]


def test_v1_analytics():
    """
    Test de l'endpoint GET /api/v1/analytics retournant les métriques d'évaluation.
    """
    response = client.get("/api/v1/analytics")

    assert response.status_code == 200
    data = response.json()
    assert data["macro_f1"] == 0.92
    assert "recall_metrics" in data
    assert data["recall_metrics"]["recall_at_1"] == 84.2
    assert len(data["wer_benchmarks"]) > 0
    assert data["total_participants"] >= 2400
