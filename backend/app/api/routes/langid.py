"""
Routeur d'identification automatique de la langue (Language ID).
"""

from fastapi import APIRouter, HTTPException, status

router = APIRouter(prefix="/langid", tags=["Language Identification"])


@router.post(
    "/predict",
    summary="Identification de la langue d'un extrait audio",
    description="Prédit la langue (Yoruba, Wolof ou Fula) à partir d'un échantillon audio."
)
async def predict_language() -> None:
    """
    Prédiction de la langue parlée.

    TODO (Mission 3 - IA) :
    - Extraction des caractéristiques spectrales / MFCC / Mel-spectrogrammes.
    - Passage du vecteur dans le modèle de classification (Scikit-learn / PyTorch).
    - Retour de la langue prédite ('yo', 'wo', 'ff') et du niveau de confiance.
    """
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="La fonctionnalité d'identification de langue sera développée dans la Mission 3 IA."
    )
