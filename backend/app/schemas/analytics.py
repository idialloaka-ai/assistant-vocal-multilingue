"""
Schémas Pydantic pour les statistiques et métriques IA Kasa (Macro-F1, Recall@k, WER/CER, LoRA Fine-Tuning).
"""

from pydantic import BaseModel, Field


class WERBenchmark(BaseModel):
    """
    Benchmark du taux d'erreur de mots (WER) et de caractères (CER) comparatif par langue.
    """

    language: str = Field(..., description="Nom de la langue")
    code: str = Field(..., description="Code ISO de la langue")
    base_wer: float | None = Field(
        None, description="Score WER modèle de base Whisper (ex: 34.2)"
    )
    wer_score: float = Field(
        ..., description="Score WER après LoRA Fine-Tuning en pourcentage (ex: 14.3)"
    )
    cer_score: float = Field(
        ..., description="Score CER après LoRA Fine-Tuning en pourcentage (ex: 5.9)"
    )
    f1_score: float | None = Field(None, description="Score F1 de la langue (ex: 0.93)")
    improvement: str | None = Field(
        None, description="Taux de réduction du WER (ex: '-58.2%')"
    )


class RecallMetrics(BaseModel):
    """
    Métriques Recall@k pour la recherche vectorielle FAISS.
    """

    recall_at_1: float = Field(..., description="Recall@1 (ex: 84.2)")
    recall_at_5: float = Field(..., description="Recall@5 (ex: 91.7)")
    recall_at_10: float = Field(..., description="Recall@10 (ex: 96.5)")
    baseline_version: str = Field(
        ..., description="Version du modèle de baseline (ex: 'Kasa LoRA v2.4')"
    )


class RegionalAccuracy(BaseModel):
    """
    Précision des prédictions par région géographique.
    """

    region: str = Field(..., description="Nom du cluster régional")
    accuracy: float = Field(
        ..., description="Taux de précision en pourcentage (ex: 94.2)"
    )


class AnalyticsResponse(BaseModel):
    """
    Réponse structurée contenant l'ensemble des statistiques d'évaluation IA Kasa.
    """

    macro_f1: float = Field(
        ..., description="Score Macro-F1 global d'identification de langue (ex: 0.92)"
    )
    wer_reduction_percent: str = Field(
        "-58.3%",
        description="Réduction moyenne globale du WER grâce au Fine-Tuning LoRA",
    )
    inference_speed_gain: str = Field(
        "+3.4x", description="Gain de vitesse d'inférence grâce à LoRA PEFT"
    )
    recall_metrics: RecallMetrics = Field(
        ..., description="Métriques de recherche vectorielle Recall@k"
    )
    wer_benchmarks: list[WERBenchmark] = Field(
        ..., description="Benchmarks WER/CER comparatifs par langue"
    )
    regional_accuracy: list[RegionalAccuracy] | None = Field(
        None, description="Taux de précision par cluster régional"
    )
    total_participants: int = Field(
        ..., description="Nombre de locuteurs participants aux jeux d'essais (ex: 2400)"
    )
