"""
Routeur d'ingestion et de prétraitement des fichiers audio.
"""

from fastapi import APIRouter, HTTPException, status

router = APIRouter(prefix="/audio", tags=["Audio Ingestion"])


@router.post(
    "/upload",
    summary="Téléversement et enregistrement d'un fichier audio",
    description="Endpoint pour la réception des flux audio enregistrés depuis l'interface micro.",
)
async def upload_audio() -> None:
    """
    Téléversement d'un fichier audio.

    TODO (Prochaine mission) :
    - Réception du fichier audio (UploadFile / MP3 / WAV).
    - Validation du format et du taux d'échantillonnage (16 kHz).
    - Sauvegarde temporaire dans backend/data/raw/ ou buffer mémoire.
    """
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="La fonctionnalité d'upload audio sera développée dans une prochaine mission.",
    )
