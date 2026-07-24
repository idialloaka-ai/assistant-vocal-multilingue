# API Endpoints & Routes (`backend/app/api`)

Ce répertoire contient la définition des routes HTTP et des endpoints WebSockets de l'application FastAPI.

## Rôle

- Exposer les points d'entrée REST pour la réception des flux audio.
- Fournir les endpoints de prédiction (identification de langue, transcription Whisper, requêtes RAG).
- Gérer la validation des requêtes et le formatage des réponses via Pydantic.
