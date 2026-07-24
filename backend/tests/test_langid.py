"""
Suite de tests unitaires et d'intégration pour le module Language Identification (LangID).
"""

import io
import wave
import numpy as np
import pytest
from fastapi.testclient import TestClient

try:
    from app.main import app
    from app.schemas.langid import LanguagePredictResponse
    from app.services.langid_service import langid_service
    from app.utils.audio_processor import AudioProcessor
except ImportError:
    from backend.app.main import app
    from backend.app.schemas.langid import LanguagePredictResponse
    from backend.app.services.langid_service import langid_service
    from backend.app.utils.audio_processor import AudioProcessor

client = TestClient(app)


def create_synthetic_wav_bytes(duration_seconds: float = 1.0, sample_rate: int = 16000) -> bytes:
    """
    Génère un buffer binaire WAV synthétique (onde sinusoïdale à 440 Hz) pour les tests.
    """
    num_samples = int(duration_seconds * sample_rate)
    t = np.linspace(0, duration_seconds, num_samples, endpoint=False)
    sine_wave = (0.5 * np.sin(2 * np.pi * 440 * t) * 32767).astype(np.int16)

    wav_io = io.BytesIO()
    with wave.open(wav_io, "wb") as wav_file:
        wav_file.setnchannels(1)
        wav_file.setsampwidth(2)
        wav_file.setframerate(sample_rate)
        wav_file.writeframes(sine_wave.tobytes())

    return wav_io.getvalue()


def test_audio_processor_duration():
    """
    Vérifie le calcul correct de la durée audio.
    """
    sample_rate = 16000
    signal = np.zeros(sample_rate * 2, dtype=np.float32)  # 2 secondes
    duration = AudioProcessor.get_duration(signal, sr=sample_rate)
    assert duration == 2.0


def test_audio_processor_extraction():
    """
    Vérifie l'extraction des caractéristiques acoustiques depuis des octets WAV.
    """
    wav_bytes = create_synthetic_wav_bytes(duration_seconds=1.0)
    signal, sr = AudioProcessor.load_audio_bytes(wav_bytes)
    assert len(signal) > 0
    assert sr == 16000

    features = AudioProcessor.extract_features(signal, sr)
    assert isinstance(features, np.ndarray)
    assert len(features) > 0


def test_langid_service_prediction():
    """
    Vérifie que le service LangID produit une prédiction valide.
    """
    wav_bytes = create_synthetic_wav_bytes(duration_seconds=1.0)
    response = langid_service.predict_language_from_bytes(wav_bytes)

    assert isinstance(response, LanguagePredictResponse)
    assert response.detected_language in ["Yoruba", "Wolof", "Fula"]
    assert response.language_code in ["yo", "wo", "ff"]
    assert 0.0 <= response.confidence <= 1.0
    assert "yo" in response.probabilities
    assert "wo" in response.probabilities
    assert "ff" in response.probabilities
    assert response.inference_time_ms > 0
    assert response.audio_duration_seconds is not None


def test_api_langid_predict_success():
    """
    Test d'intégration endpoint POST /langid/predict avec upload d'un fichier audio.
    """
    wav_bytes = create_synthetic_wav_bytes(duration_seconds=0.5)
    files = {"file": ("test_sample.wav", wav_bytes, "audio/wav")}

    response = client.post("/langid/predict", files=files)
    assert response.status_code == 200

    data = response.json()
    assert "detected_language" in data
    assert "language_code" in data
    assert "confidence" in data
    assert "probabilities" in data
    assert data["language_code"] in ["yo", "wo", "ff"]


def test_api_langid_predict_empty_file():
    """
    Test d'intégration endpoint POST /langid/predict avec un fichier vide.
    """
    files = {"file": ("empty.wav", b"", "audio/wav")}
    response = client.post("/langid/predict", files=files)
    assert response.status_code == 400
    assert "vide" in response.json()["detail"].lower()
