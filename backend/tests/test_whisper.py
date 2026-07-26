"""
Suite de tests unitaires et d'intégration pour le service ASR OpenAI Whisper Kasa.
"""

import wave
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

try:
    from backend.app.main import app
    from backend.app.services.whisper_service import whisper_service
except ImportError:
    from app.main import app
    from app.services.whisper_service import whisper_service

client = TestClient(app)


@pytest.fixture
def sample_wav_file(tmp_path: Path) -> str:
    """
    Génère un court fichier audio .wav factice valide (1 seconde de silence/onde sinusoïdale à 44.1kHz).
    """
    file_path = tmp_path / "test_whisper_sample.wav"
    sample_rate = 44100
    num_samples = sample_rate * 1  # 1 seconde

    with wave.open(str(file_path), "wb") as wav_file:
        wav_file.setnchannels(1)  # Mono
        wav_file.setsampwidth(2)  # 16-bit
        wav_file.setframerate(sample_rate)
        # Générer des échantillons muets (0)
        frames = b"\x00\x00" * num_samples
        wav_file.writeframes(frames)

    return str(file_path)


def test_whisper_service_singleton():
    """
    Test de vérification de l'instance singleton du service Whisper.
    """
    assert whisper_service is not None
    assert hasattr(whisper_service, "transcribe")
    assert hasattr(whisper_service, "load_model")


def test_whisper_service_transcribe(sample_wav_file: str):
    """
    Test de la méthode transcribe() sur le fichier .wav généré.
    """
    result = whisper_service.transcribe(sample_wav_file)

    assert isinstance(result, dict)
    assert "text" in result
    assert "language" in result
    assert "language_code" in result
    assert "confidence" in result
    assert result["confidence"] > 0
    assert result["duration_seconds"] >= 0.5


def test_api_v1_transcribe_whisper_integration(sample_wav_file: str):
    """
    Test d'intégration de l'endpoint POST /api/v1/audio/transcribe utilisant le service Whisper.
    """
    with open(sample_wav_file, "rb") as f:
        files = {"file": ("whisper_test.wav", f, "audio/wav")}
        response = client.post("/api/v1/audio/transcribe", files=files)

    assert response.status_code == 200
    data = response.json()
    assert data["filename"] == "whisper_test.wav"
    assert "text" in data
    assert "language" in data
    assert "engine" in data["message"] or "Transcription" in data["message"]
