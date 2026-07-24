# Backend - Kasa

Ce dossier contient l'ensemble du code backend, des services d'intelligence artificielle et des APIs du projet **Kasa**.

## Role du module

Le backend est conçu autour du framework **FastAPI** pour offrir des performances élevées lors du traitement audio en temps réel, de l'identification de langue, de la transcription et de la recherche vectorielle RAG.

## Structure interne

- `app/` : Application principale FastAPI et logique métier.
- `data/` : Répertoire de stockage des jeux de données (FLEURS) et des index vectoriels FAISS.
- `notebooks/` : Notebooks d'exploration, de prototypage et de fine-tuning.
- `scripts/` : Scripts utilitaires de prétraitement, d'entraînement et d'évaluation.
- `tests/` : Tests unitaires et d'intégration automatisés.
