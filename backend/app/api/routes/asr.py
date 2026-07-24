"""
Routeur de transcription automatique de la parole (ASR - Whisper).
"""

from fastapi import APIRouter, HTTPException, status

router = APIRouter(prefix="/asr", tags=["Speech Recognition (ASR)"])


@router.post(
    "/transcribe",
    summary="Transcription audio vers texte via Whisper ASR",
    description="Génère la transcription textuelle exacte d'un extrait audio en Yoruba, Wolof ou Fula.",
)
async def transcribe_audio() -> None:
    """
    Transcription automatique de la parole.

    TODO (Mission 4 - ASR) :
    - Prétraitement de l'onde audio avec WhisperProcessor.
    - Inférence sur le modèle fine-tuné OpenAI Whisper.
    - Post-traitement et normalisation du texte généré.
    """
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="La fonctionnalité de transcription Whisper ASR sera développée dans la Mission 4.",
    )
