"""
Routeur d'identification automatique de la langue (Language ID).
"""

from fastapi import APIRouter, File, HTTPException, UploadFile, status

try:
    from backend.app.schemas.langid import LanguagePredictResponse
    from backend.app.services.langid_service import langid_service
except ImportError:
    from app.schemas.langid import LanguagePredictResponse
    from app.services.langid_service import langid_service

router = APIRouter(prefix="/langid", tags=["Language Identification"])


@router.post(
    "/predict",
    response_model=LanguagePredictResponse,
    status_code=status.HTTP_200_OK,
    summary="Identification de la langue d'un extrait audio",
    description="Prédit la langue (Yoruba, Wolof ou Fula) et retourne les probabilités à partir d'un fichier audio servi.",
)
async def predict_language(
    file: UploadFile = File(
        ..., description="Fichier audio au format WAV, MP3, FLAC ou OGG"
    )
) -> LanguagePredictResponse:
    """
    Prédiction de la langue parlée dans le fichier audio envoyé.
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
                detail="Le fichier audio fourni est vide.",
            )

        result = langid_service.predict_language_from_bytes(audio_bytes)
        return result

    except HTTPException:
        raise
    except ValueError as val_err:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=str(val_err)
        ) from val_err
    except Exception as err:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erreur lors du traitement du fichier audio : {err!s}",
        ) from err
