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
| **Mission 4** | Module Identification de la Langue (LangID - Feature Extraction & Classifier) | ✅ Terminé |
| **Mission 5** | Intégration ASR Whisper (Transcription vocale) | ⏳ Prochaine étape |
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
  - `POST /langid/predict` : **✅ FONCTIONNEL** (Acceptation de fichiers audio WAV/MP3/FLAC/OGG, extraction MFCC/Spectrale et prédiction des langues Yoruba, Wolof, Fula).
  - `POST /audio/upload` : (Stub 501)
  - `POST /asr/transcribe` : (Stub 501 - Mission 5)
  - `POST /retrieval/search` : (Stub 501 - Mission 6)

### Frontend (`frontend/`)
- **Framework UI** : React 18 + Vite + Lucide Icons
- **Arborescence** : Structure créée (`components/`, `hooks/`, `layouts/`, `pages/`, `services/`).

---

## 📑 Journal des Sprints

### Sprint 4 (Récent) : Module Identification de Langue (LangID)
- **Résumé des travaux** :
  1. Création des schémas Pydantic `LanguagePredictResponse` et `LanguageConfidence` (`backend/app/schemas/langid.py`).
  2. Implémentation du module d'extraction de caractéristiques acoustiques `AudioProcessor` (`backend/app/utils/audio_processor.py`) : calcul des 20 MFCCs, Spectral Centroid, Rolloff, Zero Crossing Rate et Chroma STFT.
  3. Implémentation du service métier `LanguageIdentificationService` (`backend/app/services/langid_service.py`) gérant le chargement de modèles `.joblib` et le moteur de secours heuristique calibré.
  4. Implémentation de la route d'API `POST /langid/predict` dans `backend/app/api/routes/langid.py` gérant le chargement des fichiers audio et renvoyant une réponse JSON complète.
  5. Implémentation de la suite de tests unitaires `backend/tests/test_langid.py`.
- **Fichiers créés** :
  - `backend/app/schemas/langid.py`
  - `backend/app/utils/audio_processor.py`
  - `backend/app/services/langid_service.py`
  - `backend/tests/test_langid.py`
- **Fichiers modifiés** :
  - `backend/app/api/routes/langid.py`
  - `README.md`
  - `CHANGELOG.md`
  - `PROJECT_STATE.md`
- **Commits réalisés** :
  - `feat(langid): add Pydantic schemas, audio feature extraction, service, API route and tests for language identification`
  - `docs(project): update PROJECT_STATE.md for Sprint 4 completion`
- **Prochaine étape** : Mission 5 - Intégration ASR Whisper (Pipeline de transcription automatique pour le Yoruba, Wolof et Fula).
