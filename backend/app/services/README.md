# Services Métier & IA (`backend/app/services`)

Ce dossier héberge les modules de traitement IA et la logique métier de Kasa.

## Rôle des services

- `language_id_service.py` : Identification de la langue audio (Yoruba, Wolof, Fula) à partir de caractéristiques ou embeddings audio.
- `asr_service.py` : Service de reconnaissance automatique de la parole utilisant Whisper.
- `faiss_service.py` : Moteur de recherche vectorielle FAISS pour le RAG multilingue.
- `genai_service.py` : Génération de réponses contextuelles basées sur les données RAG et LLM.
