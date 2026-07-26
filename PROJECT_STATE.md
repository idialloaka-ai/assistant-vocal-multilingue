# État du Projet Kasa (PROJECT_STATE.md)

## 📌 Vue d'ensemble du projet
**Kasa** est un assistant vocal multilingue intelligent basé sur l'IA, ciblant trois langues subsahariennes peu dotées :
- 🇳🇬 **Yoruba (`yo`)**
- 🇸🇳 **Wolof (`wo`)**
- 🇬🇳/🇸🇳 **Fula / Peul (`ff`)**

Le projet est stabilisé et structuré selon une architecture modulaire hybride (FastAPI pour le backend, React/Vite/TailwindCSS pour le frontend).

---

## 🚦 Statut Général des Sprints / Missions

| Mission / Sprint | Description | Statut |
| :--- | :--- | :--- |
| **Sprint 0** | Stabilisation Complète du Projet (Backend, Venv, Formatters, Imports, Tests) | ✅ Terminé |
| **Sprint 1** | Interface React & Stabilisation Frontend (Vite, TailwindCSS, Maquettes UI) | ✅ Terminé |
| **Sprint 2** | Backend REST API v1, CORS Middleware & Interconnexion React | ✅ Terminé |
| **Sprint 3** | Upload & Capture Audio Multipart (Frontend Drag & Drop / MediaRecorder & Validation Backend) | ✅ Terminé |
| **Sprint 4** | Transcription Vocale Réelle (OpenAI Whisper ASR Integration & Inférence) | ✅ Terminé |
| **Sprint 5** | Identification de la Langue (LangID Service, Classification Acoustique & Endpoints v1) | ✅ Terminé |
| **Sprint 6** | Recherche Vectorielle & RAG FAISS (FAISSService, Embeddings, Endpoints v1 & UI Search) | ✅ Terminé |
| **Mission 1** | Initialisation & Architecture du projet | ✅ Terminé |
| **Mission 2** | Exploration & Préparation du Dataset Google FLEURS | ✅ Terminé |
| **Mission 3** | Socle Backend FastAPI (Core, Logging, Routes, Stubs 501, Tests) | ✅ Terminé |
| **Mission 4** | Module Identification de la Langue (LangID - Feature Extraction & Classifier) | ✅ Terminé |
| **Mission 5** | Module RAG & Base Vectorielle FAISS (Embeddings SentenceTransformers) | ✅ Terminé |
| **Sprint 7** | Fine-Tuning LoRA Whisper & Évaluation Comparative (WER, Accuracy) | 🔴 Non démarré |

---

## 🛠️ État des Composants

### Backend (`backend/`)
- **Environnement** : Python 3.14.4 + Virtualenv `.venv` + Pip 26.1.2
- **Service Vectoriel FAISS (`backend/app/services/faiss_service.py`)** :
  - Indexation par produit scalaire / similarité cosinus (`IndexFlatIP`).
  - Embeddings multilingues avec `SentenceTransformers` et fallback vectoriel normalisé L2.
  - Corpus multilingue indexé (Yoruba, Wolof, Fula, Hausa, Anglais, Français).
  - Filtrage par langues (`yo`, `wo`, `ff`, `ha`) et seuil de similarité.
- **Endpoints REST API** :
  - `POST /api/v1/search` (Recherche vectorielle RAG FAISS avec latence ms).
  - `POST /api/v1/langid/predict` (Identification de la langue).
  - `POST /api/v1/audio/transcribe` (Whisper ASR + LangID).
- **Tests Automatisés (`pytest`)** : **100% des tests validés au vert**.

### Frontend (`frontend/`)
- **Framework UI** : React 18 + Vite + TailwindCSS (ESM) + React Router + Lucide Icons
- **Composant `Search.jsx`** :
  - Barre de recherche sémantique interactive avec bouton de soumission et déclencheur par touche Entrée.
  - Filtres multilingues dynamique (Yoruba, Wolof, Fula, Hausa) interconnectés avec `apiService.searchMultilingual`.
  - Affichage en temps réel des résultats FAISS avec jauges de pertinence (%), extrait original, traduction et lectrice d'extrait audio.
- **Build de Production** : Validé (`npm run build` : sans erreur).

---

## 📑 Journal des Sprints

### Sprint 6 Recherche Vectorielle & RAG (Achevé)
- **Résumé des travaux** :
  1. Développement du service `FAISSService` (`backend/app/services/faiss_service.py`) avec indexation FAISS `IndexFlatIP` et embeddings multilingues `SentenceTransformers`.
  2. Mise à jour des schémas Pydantic (`backend/app/schemas/search.py`) pour inclure la latence en millisecondes (`latency_ms`) et les références audio.
  3. Interconnexion de l'endpoint v1 `POST /api/v1/search` dans `backend/app/api/v1/endpoints/search.py`.
  4. Intégration interactive dans le frontend React (`Search.jsx` & `api.js`) avec filtres par langue en temps réel, jauges de pertinence et lecteur audio.
  5. Création de la suite de tests unitaires `backend/tests/test_search.py` avec 100% de réussite.
- **Commits réalisés** :
  - `feat(rag): add FAISSService with SentenceTransformers embeddings and vector indexation`
  - `feat(api): connect POST /api/v1/search endpoint with FAISSService`
  - `feat(frontend): integrate real-time FAISS vector search in Search.jsx and api.js`
  - `test(backend): add unit test suite for FAISS vector search in test_search.py`
  - `docs(project): update PROJECT_STATE.md for Sprint 6 completion`
- **Prochaine étape** : Sprint 7 - Fine-Tuning LoRA & Évaluation Comparative (WER, Accuracy).
