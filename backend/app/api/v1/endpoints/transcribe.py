"""
Endpoint API v1 pour la transcription vocale ASR Whisper.
"""

from fastapi import APIRouter, File, HTTPException, UploadFile, status

try:
    from backend.app.schemas.transcription import TranscriptionResponse
except ImportError:
    from app.schemas.transcription import TranscriptionResponse

router = APIRouter(prefix="/audio", tags=["Transcription ASR"])


@router.post(
    "/transcribe",
    response_model=TranscriptionResponse,
    status_code=status.HTTP_200_OK,
    summary="Transcription d'un fichier audio (ASR Whisper)",
    description="Transcrit un enregistrement audio en texte et estime la langue et la confiance.",
)
async def transcribe_audio(
    file: UploadFile = File(
        ..., description="Fichier audio WAV, MP3, FLAC ou OGG à transcrire"
    )
) -> TranscriptionResponse:
    """
    Endpoint de pré-intégration ASR. Retourne une réponse typée Pydantic.
    """
    if not file or not file.filename:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Un fichier audio valide doit être fourni.",
        )

    # Inférence stub/mockée typée Pydantic
    return TranscriptionResponse(
        text="Sannu de zuwa, barka da yini. Ina fatan komai yana tafiya lafiya. Muna farin cikin sanar da ku cewa sabon tsarinmu ya riga ya fara aiki.",
        language="Hausa",
        language_code="ha",
        confidence=0.98,
        duration_seconds=12.4,
        translation="Bienvenue, bonjour. J'espère que tout se passe bien. Nous sommes ravis de vous informer que notre nouveau système est déjà opérationnel.",
        wer_estimate=0.032,
    )
