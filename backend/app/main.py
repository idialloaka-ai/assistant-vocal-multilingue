"""
Point d'entrée principal de l'application Backend FastAPI Kasa.

Initialise l'application FastAPI, configure le middleware CORS,
enregistre l'ensemble des routeurs API et active la documentation Swagger/ReDoc.
"""

import os
import sys
from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

# Résolution universelle des chemins pour garantir le fonctionnement multi-répertoires
_current_dir = os.path.dirname(os.path.abspath(__file__))  # backend/app
_backend_dir = os.path.dirname(_current_dir)  # backend
_root_dir = os.path.dirname(_backend_dir)  # workspace root

for _path in [_root_dir, _backend_dir]:
    if _path not in sys.path:
        sys.path.insert(0, _path)

# Injection dynamique de FFmpeg (via imageio_ffmpeg) dans le PATH système
try:
    import shutil

    # pyrefly: ignore [missing-import]
    import imageio_ffmpeg

    ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
    ffmpeg_dir = os.path.dirname(ffmpeg_exe)
    ffmpeg_alias = os.path.join(
        ffmpeg_dir, "ffmpeg.exe" if os.name == "nt" else "ffmpeg"
    )
    if not os.path.exists(ffmpeg_alias):
        shutil.copy(ffmpeg_exe, ffmpeg_alias)
    if ffmpeg_dir not in os.environ.get("PATH", ""):
        os.environ["PATH"] = ffmpeg_dir + os.path.pathsep + os.environ.get("PATH", "")
except Exception:
    pass

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

try:
    from backend.app.api.routes import asr, audio, health, langid, retrieval
    from backend.app.api.v1.router import api_v1_router
    from backend.app.core.config import settings
    from backend.app.core.logging import logger
except ImportError:
    from app.api.routes import asr, audio, health, langid, retrieval
    from app.api.v1.router import api_v1_router
    from app.core.config import settings
    from app.core.logging import logger


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    """
    Gestionnaire de cycle de vie de l'application FastAPI.
    Exécute la journalisation de démarrage et de fermeture de l'API.
    """
    logger.info(
        "Démarrage de l'application %s (v%s) en environnement '%s'",
        settings.APP_NAME,
        settings.VERSION,
        settings.ENVIRONMENT,
    )
    yield
    logger.info("Fermeture de l'application %s", settings.APP_NAME)


# Instanciation principale de l'application FastAPI avec configuration Swagger
app = FastAPI(
    title=settings.SWAGGER_TITLE,
    description=settings.SWAGGER_DESCRIPTION,
    version=settings.VERSION,
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
    lifespan=lifespan,
)

# Configuration du middleware CORS (Autorisation explicite React http://localhost:5173)
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Enregistrement des routeurs d'endpoints API (Legacy & v1)
app.include_router(health.router)
app.include_router(audio.router)
app.include_router(langid.router)
app.include_router(asr.router)
app.include_router(retrieval.router)

# Enregistrement du routeur v1 sous le préfixe /api/v1
app.include_router(api_v1_router)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "backend.app.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG,
    )
