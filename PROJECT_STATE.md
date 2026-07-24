# État du Projet Kasa (PROJECT_STATE.md)

## 📌 Vue d'ensemble du projet
**Kasa** est un assistant vocal multilingue intelligent basé sur l'IA, ciblant trois langues subsahariennes peu dotées :
- 🇳🇬 **Yoruba (`yo`)**
- 🇸🇳 **Wolof (`wo`)**
- 🇬🇳/🇸🇳 **Fula / Peul (`ff`)**

Le projet est structuré selon une architecture modulaire hybride (FastAPI pour le backend, React/Vite pour le frontend).

---

## 🚦 Statut Général des Sprints / Missions

| Mission | Description | Statut |
| :--- | :--- | :--- |
| **Mission 1** | Initialisation & Architecture du projet | ✅ Terminé |
| **Mission 2** | Exploration & Préparation du Dataset Google FLEURS | ✅ Terminé |
| **Mission 3** | Socle Backend FastAPI (Core, Logging, Routes, Stubs 501, Tests) | ✅ Terminé |
| **Mission 4** | Module Identification de la Langue (LangID - Feature Extraction & Classifier) | ⏳ En cours |
| **Mission 5** | Intégration ASR Whisper (Transcription vocale) | 🔴 Non démarré |
| **Mission 6** | Module RAG & Base Vectorielle FAISS (Embeddings SentenceTransformers) | 🔴 Non démarré |
| **Mission 7** | Application Frontend React (Interface utilisateur interactive) | 🔴 Non démarré |
| **Mission 8** | Tests E2E, Évaluation des Métriques (WER, Accuracy) & Documentation finale | 🔴 Non démarré |

---

## 🛠️ État des Composants

### Backend (`backend/`)
- **API Framework** : FastAPI + Uvicorn + Pydantic v2
- **Routes actives** :
  - `GET /` : Racine API avec informations de statut.
  - `GET /health` : Diagnostic de santé.
  - `POST /audio/upload` : (Stub 501)
  - `POST /langid/predict` : (Stub 501 - Développement Mission 4 en cours)
  - `POST /asr/transcribe` : (Stub 501)
  - `POST /retrieval/search` : (Stub 501)

### Frontend (`frontend/`)
- **Framework UI** : React 18 + Vite + Lucide Icons
- **Arborescence** : Structure créée (`components/`, `hooks/`, `layouts/`, `pages/`, `services/`).

---

## 📑 Journal des Sprints

### Sprint 3 (Récemment achevé) : Socle Backend FastAPI
- **Résumé** : Implémentation du point d'entrée FastAPI `main.py`, gestionnaire de configuration `config.py`, logging standardisé `logging.py`, stubs d'endpoints et tests unitaires `test_main.py`.
- **Commits principaux** :
  - `feat(api): initialize FastAPI core configuration, logging and main entrypoint`
  - `feat(api): add health, audio, langid, asr and retrieval routes`
  - `test(api): add backend unit tests for root, health and 501 stub routes`
  - `fix(api): resolve multi-directory import resolution for uvicorn and pytest`

### Sprint 4 (En cours) : Module Identification de Langue (LangID)
- **Objectifs** :
  1. Service d'extraction de caractéristiques audio (MFCC, Mel Spectrogram, Spectral Centroid, Pitch/ZCR via `librosa`).
  2. Modèle de classification de langue (SVM / Random Forest / Logistic Regression entrainé sur Google FLEURS).
  3. Service de prédiction backend (`backend/app/services/langid_service.py`).
  4. Endpoint API fonctionnel (`POST /langid/predict`).
  5. Tests unitaires et d'intégration.

---

## 🧪 Statut des Tests
- Suite backend (`backend/tests/`) : Prête (attente de la fin de l'installation du venv pour exécution automatisée).
