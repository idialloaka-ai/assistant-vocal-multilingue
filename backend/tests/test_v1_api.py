"""
Suite de tests unitaires et d'intégration pour les endpoints API v1 Kasa.
"""

import pytest
from fastapi.testclient import TestClient

try:
    from backend.app.main import app
except ImportError:
    from app.main import app

client = TestClient(app)


def test_v1_audio_transcribe_valid_wav():
    """
    Test de l'endpoint POST /api/v1/audio/transcribe avec un fichier .wav valide.
    """
    files = {"file": ("sample_record.wav", b"RIFF....WAVEfmt ...data....", "audio/wav")}
    response = client.post("/api/v1/audio/transcribe", files=files)

    assert response.status_code == 200
    data = response.json()
    assert data["filename"] == "sample_record.wav"
    assert data["content_type"] == "audio/wav"
    assert data["size_bytes"] > 0
    assert "LangID" in data["message"] or "ASR" in data["message"]
    assert "text" in data
    assert data["language_code"] in ["yo", "wo", "ff", "ha", "ln", "fr"]


def test_v1_audio_transcribe_valid_mp3():
    """
    Test de l'endpoint POST /api/v1/audio/transcribe avec un fichier .mp3 valide.
    """
    files = {"file": ("audio_sample.mp3", b"ID3....DATA...", "audio/mpeg")}
    response = client.post("/api/v1/audio/transcribe", files=files)

    assert response.status_code == 200
    data = response.json()
    assert data["filename"] == "audio_sample.mp3"


def test_v1_audio_transcribe_invalid_extension():
    """
    Test de rejet de fichier avec une extension non autorisée (.txt).
    """
    files = {"file": ("document.txt", b"Ceci est du texte simple", "text/plain")}
    response = client.post("/api/v1/audio/transcribe", files=files)

    assert response.status_code == 400
    data = response.json()
    assert "non supporté" in data["detail"].lower()


def test_v1_audio_transcribe_oversized_file():
    """
    Test de rejet de fichier dépassant la limite maximale autorisée (25 Mo).
    """
    oversized_data = b"0" * (26 * 1024 * 1024)
    files = {"file": ("huge_audio.wav", oversized_data, "audio/wav")}
    response = client.post("/api/v1/audio/transcribe", files=files)

    assert response.status_code == 400
    data = response.json()
    assert "dépasse la limite" in data["detail"].lower()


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


def test_v1_analytics():
    """
    Test de l'endpoint GET /api/v1/analytics retournant les métriques d'évaluation.
    """
    response = client.get("/api/v1/analytics")

    assert response.status_code == 200
    data = response.json()
    assert data["macro_f1"] == 0.92
    assert "recall_metrics" in data
    assert len(data["wer_benchmarks"]) > 0
