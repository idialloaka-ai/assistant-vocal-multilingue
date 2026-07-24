# Application FastAPI - Kasa (`backend/app`)

Ce dossier héberge le code source principal de l'application backend **Kasa**.

## Rôle et organisation

- `api/` : Endpoints REST et routes web.
- `core/` : Configuration globale, constantes et sécurité.
- `services/` : Logique métier (ASR Whisper, identification de langue, FAISS RAG, GenAI).
- `models/` : Modèles de données internes ou entités.
- `schemas/` : Schémas de validation Pydantic (entrées/sorties API).
- `utils/` : Helpers de prétraitement audio et fonctions utilitaires.
