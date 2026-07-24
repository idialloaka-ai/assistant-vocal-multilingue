# Changelog - Kasa

Toutes les modifications notables apportées au projet **Kasa** seront documentées dans ce fichier.

Le format est basé sur [Keep a Changelog](https://keepachangelog.com/fr/1.0.0/)
et ce projet adhère au [Semantic Versioning](https://semver.org/lang/fr/).

## [Unreleased]

## [0.5.0] - 2026-07-24

### Ajouté
- Configuration du framework web React 18 avec Vite, TailwindCSS et PostCSS (`vite.config.js`, `tailwind.config.js`, `postcss.config.js`).
- Composant `Sidebar.jsx` responsive avec branding Kasa, navigation et statut système.
- Layout principal `MainLayout.jsx` et routage SPA avec React Router (`App.jsx`).
- Page `Home.jsx` : Titre "Kasa", sous-titre "Assistant vocal multilingue", zone d'importation audio, boutons "Choisir un fichier" et "Enregistrer", et zone de cartes de résultats ("En attente...").
- Page `Settings.jsx` avec les sélecteurs de modèle Whisper (pré-entraîné / fine-tuné) et de langues (Yoruba, Wolof, Fula).
- Pages `Transcription.jsx`, `History.jsx` et `About.jsx`.

## [0.4.0] - 2026-07-24

### Ajouté
- Schémas Pydantic d'identification de la langue (`backend/app/schemas/langid.py`).
- Module d'extraction des caractéristiques acoustiques MFCC, Spectral Centroid, Rolloff, ZCR, Chroma (`backend/app/utils/audio_processor.py`).
- Service métier `LanguageIdentificationService` (`backend/app/services/langid_service.py`) supportant le Yoruba (`yo`), Wolof (`wo`) et Fula (`ff`).
- Implémentation fonctionnelle de l'endpoint `POST /langid/predict` (`backend/app/api/routes/langid.py`).
- Suite de tests unitaires et d'intégration (`backend/tests/test_langid.py`).

## [0.3.0] - 2026-07-24

### Ajouté
- Initialisation complète du socle FastAPI (`backend/app/main.py`).
- Module de configuration centralisé (`backend/app/core/config.py`) via `pydantic-settings`.
- Système de journalisation standardisé (`backend/app/core/logging.py`).
- Endpoints de santé et métadonnées (`GET /` et `GET /health`).
- Stubs d'endpoints API avec réponse HTTP 501 Not Implemented (`POST /audio/upload`, `POST /langid/predict`, `POST /asr/transcribe`, `POST /retrieval/search`).
- Documentation interactive Swagger UI (`/docs`) et ReDoc (`/redoc`).
- Suite de tests unitaires backend (`backend/tests/test_main.py`).

## [0.2.0] - 2026-07-24

### Ajouté
- Exploration et étude statistique complète du dataset Google FLEURS pour Yoruba (`yo_ng`), Wolof (`wo_sn`) et Fula (`ff_sn`).
- Notebook Jupyter d'exploration pédagogique (`backend/notebooks/01_dataset_exploration.ipynb`) avec graphiques Matplotlib.
- Document de synthèse technique et d'analyse des risques (`backend/docs/dataset_summary.md`).
- Définition de l'architecture du service backend `DatasetLoader` (`backend/app/services/data_loader.py`).
- Mise à jour du `README.md` principal avec la section d'exploration des données.

## [0.1.0] - 2026-07-24

### Ajouté
- Initialisation complète de l'architecture du projet (Backend FastAPI, Frontend React, Documentation, Assets).
- Création du guide de développement IA (`AI_DEVELOPMENT_RULES.md`).
- Intégration de l'identité visuelle de Kasa (`assets/branding/logo_kasa_wordmark.png`).
- Configuration du fichier `.gitignore` pour Python, React, VSCode, PyCharm et modèles d'IA.
- Préparation des manifestes de dépendances `requirements.txt` et `package.json`.
- Fichiers de documentation par module (`README.md` dans chaque dossier).
