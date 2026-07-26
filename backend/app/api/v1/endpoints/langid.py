"""
Endpoint API v1 pour l'identification automatique de la langue (LangID).
"""

from fastapi import APIRouter, File, HTTPException, UploadFile, status

try:
    from backend.app.core.logging import logger
    from backend.app.schemas.langid import LanguagePredictResponse
    from backend.app.services.langid_service import langid_service
except ImportError:
    from app.core.logging import logger
    from app.schemas.langid import LanguagePredictResponse
    from app.services.langid_service import langid_service

router = APIRouter(prefix="/langid", tags=["Identification de Langue (LangID)"])


@router.post(
    "/predict",
    response_model=LanguagePredictResponse,
    status_code=status.HTTP_200_OK,
    summary="Identification automatique de la langue parlée (LangID)",
    description="Analyse le signal audio et identifie la langue parlée parmi les langues cibles (Hausa, Yoruba, Wolof, Fula, Lingala).",
)
async def predict_language_v1(
    file: UploadFile = File(
        ..., description="Fichier audio au format WAV, MP3, FLAC ou OGG"
    )
) -> LanguagePredictResponse:
    """
    Endpoint v1 d'identification de langue à partir d'un fichier audio binaire.
    """
    if not file or not file.filename:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Un fichier audio valide doit être fourni.",
        )

    try:
        audio_bytes = await file.read()
        if not audio_bytes:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Le fichier audio fourni est vide (0 octet).",
            )

        logger.info(
            "Début de l'identification de langue v1 pour le fichier %s", file.filename
        )
        response = langid_service.predict_language_from_bytes(audio_bytes)
        return response

    except HTTPException:
        raise
    except Exception as err:
        logger.error("Erreur d'identification de langue v1 : %s", err)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Une erreur interne est survenue lors de l'analyse acoustique de la langue.",
        )
