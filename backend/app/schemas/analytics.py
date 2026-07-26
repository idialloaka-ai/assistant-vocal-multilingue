"""
Schémas Pydantic pour les statistiques et métriques IA Kasa (Macro-F1, Recall@k, WER/CER).
"""

from pydantic import BaseModel, Field


class WERBenchmark(BaseModel):
    """
    Benchmark du taux d'erreur de mots (WER) pour une langue spécifique.
    """

    language: str = Field(..., description="Nom de la langue")
    code: str = Field(..., description="Code ISO de la langue")
    wer_score: float = Field(..., description="Score WER en pourcentage")
    cer_score: float = Field(..., description="Score CER en pourcentage")


class RecallMetrics(BaseModel):
    """
    Métriques Recall@k pour la recherche vectorielle FAISS.
    """

    recall_at_1: float = Field(..., description="Recall@1 (ex: 84.2)")
    recall_at_5: float = Field(..., description="Recall@5 (ex: 91.7)")
    recall_at_10: float = Field(..., description="Recall@10 (ex: 96.5)")
    baseline_version: str = Field(
        ..., description="Version du modèle de baseline (ex: 'v2.4 Baseline')"
    )


class AnalyticsResponse(BaseModel):
    """
    Réponse structurée contenant l'ensemble des statistiques d'évaluation IA Kasa.
    """

    macro_f1: float = Field(
        ..., description="Score Macro-F1 global d'identification de langue (ex: 0.92)"
    )
    recall_metrics: RecallMetrics = Field(
        ..., description="Métriques de recherche vectorielle Recall@k"
    )
    wer_benchmarks: list[WERBenchmark] = Field(
        ..., description="Benchmarks WER/CER par langue"
    )
    total_participants: int = Field(
        ..., description="Nombre de locuteurs participants aux jeux d'essais (ex: 2400)"
    )
