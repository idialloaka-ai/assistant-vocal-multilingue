"""
Point d'entrée principal d'AfriVoice AI : serveur API FastAPI.

Il expose le pipeline via une API REST et sert le frontend HTML/JS statique.

Lancement :
    uvicorn app.main:app --reload
    # ou
    python -m app.main
"""

from __future__ import annotations

import sys
import tempfile
from pathlib import Path
from typing import Optional

# Ajoute app/ au PYTHONPATH pour permettre `import src`, `import utils`.
sys.path.append(str(Path(__file__).resolve().parent))

from fastapi import FastAPI, File, Form, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles

from utils.config import Config
from utils.logger import get_logger

logger = get_logger("afrivoice.api")
config = Config.default()

FRONTEND_DIR = Path(__file__).resolve().parent / "frontend"

app = FastAPI(
    title="AfriVoice AI",
    description="Assistant vocal multilingue pour les langues africaines → français.",
    version="1.0.0",
)

# CORS ouvert pour permettre au frontend d'appeler l'API en développement.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Chargement paresseux du pipeline (les modèles sont lourds).
_pipeline = None


def get_pipeline():
    """Instancie et met en cache le pipeline au premier appel."""
    global _pipeline
    if _pipeline is None:
        from src.pipeline import AfriVoicePipeline

        logger.info("Initialisation du pipeline AfriVoice…")
        _pipeline = AfriVoicePipeline(config).setup()
    return _pipeline


# ---------------------------------------------------------------------- #
# API
# ---------------------------------------------------------------------- #
@app.get("/api/health")
def health() -> dict:
    """Vérifie que le service est en ligne."""
    return {"status": "ok", "languages": config.target_languages}


@app.post("/api/process")
async def process_audio(
    file: UploadFile = File(...),
    source_lang: Optional[str] = Form(None),
) -> JSONResponse:
    """Exécute le pipeline complet sur un fichier audio envoyé par le frontend.

    Retourne transcription, langue détectée, traduction française et contexte.
    """
    suffix = Path(file.filename or "audio.wav").suffix or ".wav"
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        tmp.write(await file.read())
        tmp_path = tmp.name

    try:
        pipeline = get_pipeline()
        result = pipeline.run(tmp_path, source_lang=source_lang or None)
        return JSONResponse(result)
    except Exception as exc:  # noqa: BLE001
        logger.exception("Erreur pendant le traitement")
        return JSONResponse({"error": str(exc)}, status_code=500)
    finally:
        Path(tmp_path).unlink(missing_ok=True)


# ---------------------------------------------------------------------- #
# Frontend statique
# ---------------------------------------------------------------------- #
@app.get("/")
def index() -> FileResponse:
    """Sert la page d'accueil du frontend."""
    return FileResponse(FRONTEND_DIR / "index.html")


if FRONTEND_DIR.exists():
    app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")


def run() -> None:
    """Démarre le serveur via uvicorn (utilisé par `python -m app.main`)."""
    import uvicorn

    uvicorn.run("app.main:app", host=config.host, port=config.port, reload=True)


if __name__ == "__main__":
    run()
