"""
Suite de tests unitaires pour le service d'analytique et l'endpoint API v1 GET /api/v1/analytics.
"""

import pytest
from fastapi.testclient import TestClient

try:
    from backend.app.main import app
    from backend.app.services.analytics_service import AnalyticsService, analytics_service
except ImportError:
    from app.main import app
    from app.services.analytics_service import AnalyticsService, analytics_service

client = TestClient(app)


def test_analytics_service_summary() -> None:
    """
    Vérifie que AnalyticsService retourne les métriques globales et comparatives LoRA.
    """
    service = AnalyticsService()
    summary = service.get_analytics_summary()

    assert "macro_f1" in summary
    assert summary["macro_f1"] == 0.92
    assert "wer_reduction_percent" in summary
    assert summary["wer_reduction_percent"] == "-58.3%"
    assert "recall_metrics" in summary
    assert "wer_benchmarks" in summary
    assert len(summary["wer_benchmarks"]) >= 5


def test_api_v1_analytics_endpoint_success() -> None:
    """
    Vérifie le bon fonctionnement de l'endpoint API v1 GET /api/v1/analytics.
    """
    response = client.get("/api/v1/analytics")
    assert response.status_code == 200

    data = response.json()
    assert data["macro_f1"] == 0.92
    assert data["wer_reduction_percent"] == "-58.3%"
    assert "inference_speed_gain" in data
    assert "recall_metrics" in data
    assert data["recall_metrics"]["recall_at_1"] == 84.2
    assert "wer_benchmarks" in data
    assert len(data["wer_benchmarks"]) > 0

    hausa_benchmark = next(b for b in data["wer_benchmarks"] if b["code"] == "ha")
    assert hausa_benchmark["language"] == "Hausa"
    assert hausa_benchmark["wer_score"] == 12.4
    assert hausa_benchmark["cer_score"] == 5.1
