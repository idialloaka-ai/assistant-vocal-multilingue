"""
Endpoint API v1 pour le traitement multipart, l'upload et la transcription d'enregistrements audio.
"""

from pathlib import Path

from fastapi import APIRouter, File, HTTPException, UploadFile, status

try:
    from backend.app.core.logging import logger
    from backend.app.schemas.transcription import TranscriptionResponse
except ImportError:
    from app.core.logging import logger
    from app.schemas.transcription import TranscriptionResponse

router = APIRouter(prefix="/audio", tags=["Transcription ASR & Multipart Upload"])

# Formats d'extensions audio autorisés
ALLOWED_EXTENSIONS = {".wav", ".mp3", ".m4a", ".ogg", ".flac", ".webm"}
# Taille maximale de fichier autorisée (25 Mo)
MAX_FILE_SIZE_BYTES = 25 * 1024 * 1024

# Répertoire de stockage temporaire des uploads
UPLOAD_DIR = Path("backend/uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


@router.post(
    "/transcribe",
    response_model=TranscriptionResponse,
    status_code=status.HTTP_200_OK,
    summary="Upload multipart et transcription audio (ASR)",
    description="Reçoit et valide un fichier audio (.wav, .mp3, .m4a, .ogg, .flac, .webm) et le prépare pour Whisper ASR.",
)
async def transcribe_audio(
    file: UploadFile = File(..., description="Fichier audio à téléverser et transcrire")
) -> TranscriptionResponse:
    """
    Reçoit un fichier multipart, valide le format et la taille, le stocke temporairement et renvoie une réponse JSON typée.
    """
    if not file or not file.filename:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Un fichier audio valide doit être fourni.",
        )

    # 1. Validation de l'extension
    file_ext = Path(file.filename).suffix.lower()
    if file_ext not in ALLOWED_EXTENSIONS:
        logger.warning("Fichier rejeté (extension non autorisée) : %s", file.filename)
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Format d'extension '{file_ext}' non supporté. Formats autorisés : {', '.join(sorted(ALLOWED_EXTENSIONS))}",
        )

    # 2. Lecture et validation de la taille du fichier
    try:
        content = await file.read()
    except Exception as err:
        logger.error("Erreur de lecture du fichier audio uploadé : %s", err)
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Impossible de lire le contenu du fichier audio.",
        )

    size_bytes = len(content)
    if size_bytes > MAX_FILE_SIZE_BYTES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"La taille du fichier ({size_bytes / (1024*1024):.2f} Mo) dépasse la limite maximale autorisée de 25 Mo.",
        )

    # 3. Sauvegarde temporaire dans backend/uploads/
    safe_filename = Path(file.filename).name
    target_path = UPLOAD_DIR / safe_filename
    try:
        with open(target_path, "wb") as f:
            f.write(content)
        logger.info(
            "Fichier audio enregistré temporairement : %s (%d octets)",
            target_path,
            size_bytes,
        )
    except Exception as err:
        logger.error(
            "Échec de la sauvegarde du fichier audio %s : %s", target_path, err
        )

    # 4. Simulation de transcription ASR typée Pydantic
    content_type = file.content_type or "audio/wav"

    return TranscriptionResponse(
        filename=safe_filename,
        content_type=content_type,
        size_bytes=size_bytes,
        message="Fichier audio reçu et validé avec succès par Kasa API",
        text="Transcription simulée : [Audio prêt pour Whisper ASR] - Sannu de zuwa, barka da yini. Ina fatan komai yana tafiya lafiya.",
        language="Hausa",
        language_code="ha",
        confidence=0.98,
        duration_seconds=12.4,
        translation="Bienvenue, bonjour. J'espère que tout se passe bien. Nous sommes ravis de vous informer que notre nouveau système est fonctionnel.",
        wer_estimate=0.032,
    )
