"""
Module de configuration globale de l'application FastAPI Kasa.

Ce module gère les paramètres du serveur, la lecture du fichier .env
et la configuration de la documentation OpenAPI / Swagger.
"""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Paramètres généraux de l'application Kasa.
    Les valeurs par défaut peuvent être surchargées via un fichier .env ou des variables d'environnement.
    """

    # Informations générales de l'application
    APP_NAME: str = "Kasa"
    VERSION: str = "0.1.0"
    SWAGGER_TITLE: str = "Kasa API"
    SWAGGER_DESCRIPTION: str = (
        "API du projet Kasa – Assistant vocal multilingue basé sur l'intelligence artificielle."
    )

    # Configuration du serveur web
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    DEBUG: bool = True
    ENVIRONMENT: str = "development"

    # Clés d'API tierces (Optionnel : OpenAI / ChatGPT API pour mode Cloud)
    OPENAI_API_KEY: str | None = None

    # Sécurité et CORS
    SECRET_KEY: str = "kasa_super_secret_development_key_change_in_production"
    CORS_ORIGINS: list[str] = [
        "http://localhost:3000",
        "http://localhost:5173",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:5173",
        "*",
    ]

    # Modèles de configuration Pydantic
    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", extra="ignore"
    )


# Instance unique globale des paramètres
settings = Settings()
