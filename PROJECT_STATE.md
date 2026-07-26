# État du Projet Kasa (PROJECT_STATE.md)

## 📌 Vue d'ensemble du projet
**Kasa** est un assistant vocal multilingue intelligent basé sur l'IA, ciblant trois langues subsahariennes peu dotées :
- 🇳🇬 **Yoruba (`yo`)**
- 🇸🇳 **Wolof (`wo`)**
- 🇬🇳/🇸🇳 **Fula / Peul (`ff`)**

Le projet est stabilisé et structuré selon une architecture modulaire hybride (FastAPI pour le backend, React/Vite/TailwindCSS pour le frontend).

---

## 🚦 Statut Général des Sprints / Missions

| Mission | Description | Statut |
| :--- | :--- | :--- |
| **Sprint 0** | Stabilisation Complète du Projet (Backend, Venv, Formatters, Imports, Tests) | ✅ Terminé |
| **Sprint 1** | Interface React & Stabilisation Frontend (Vite, TailwindCSS, Maquettes UI) | ✅ Terminé |
| **Sprint 2** | Backend REST API v1, CORS Middleware & Interconnexion React | ✅ Terminé |
| **Sprint 3** | Upload & Capture Audio Multipart (Frontend Drag & Drop / MediaRecorder & Validation Backend) | ✅ Terminé |
| **Mission 1** | Initialisation & Architecture du projet | ✅ Terminé |
| **Mission 2** | Exploration & Préparation du Dataset Google FLEURS | ✅ Terminé |
| **Mission 3** | Socle Backend FastAPI (Core, Logging, Routes, Stubs 501, Tests) | ✅ Terminé |
| **Mission 4** | Module Identification de la Langue (LangID - Feature Extraction & Classifier) | ✅ Terminé |
| **Mission 5** | Intégration ASR Whisper (Pipeline de transcription automatique) | ⏳ Prochaine étape |
| **Mission 6** | Module RAG & Base Vectorielle FAISS (Embeddings SentenceTransformers) | 🔴 Non démarré |
| **Mission 7** | Tests E2E, Évaluation des Métriques (WER, Accuracy) & Documentation finale | 🔴 Non démarré |

---

## 🛠️ État des Composants

### Backend (`backend/`)
- **Environnement** : Python 3.14.4 + Virtualenv `.venv` + Pip 26.1.2
- **API Framework** : FastAPI 0.139.2 + Uvicorn 0.51.0 + Pydantic v2
- **CORS Middleware** : Autorisation explicite de `http://localhost:5173`, `http://127.0.0.1:5173`, `http://localhost:3000`.
- **Validation Multipart & Stockage** :
  - Endpoint `POST /api/v1/audio/transcribe` acceptant les fichiers `multipart/form-data`.
  - Validation stricte des extensions autorisées (`.wav`, `.mp3`, `.m4a`, `.ogg`, `.flac`, `.webm`).
  - Validation de la taille maximale (25 Mo max, HTTP 400 si dépassé).
  - Stockage temporaire dans `backend/uploads/`.
- **Tests Automatisés (`pytest`)** : **16/16 tests au vert (100% de réussite)**.

### Frontend (`frontend/`)
- **Framework UI** : React 18 + Vite + TailwindCSS (ESM) + React Router + Lucide Icons
- **Service API** : `frontend/src/services/api.js` (`transcribeAudio` gérant l'envoi `FormData`).
- **Composant `Transcription.jsx`** :
  - Zone de Drag & Drop visuelle avec feedback vert au survol.
  - Sélecteur de fichier audio système.
  - Capture microphone en direct `useAudioRecorder` (API `MediaRecorder`).
  - Indicateur de chargement dynamique et lecteur audio réécoute.
- **Build de Production** : Validé (`npm run build` : `dist/` généré en 6.54s sans erreur).

---

## 📑 Journal des Sprints

### Sprint 3 Upload & Capture Audio Multipart (Achevé)
- **Résumé des travaux** :
  1. Mise à jour de l'endpoint `POST /api/v1/audio/transcribe` pour le traitement multipart `UploadFile`.
  2. Implémentation du contrôle de format (reject `.txt`, `.pdf`, `.exe`) et de la limite de taille à 25 Mo.
  3. Sauvegarde temporaire des fichiers dans `backend/uploads/`.
  4. Intégration de la zone Drag & Drop et du sélecteur de fichiers dans `Transcription.jsx`.
  5. Ajout des tests d'intégration multipart dans `test_v1_api.py` (16/16 tests validés au vert).
- **Commits réalisés** :
  - `feat(backend): implement multipart audio upload validation and temporary storage in uploads/`
  - `feat(frontend): add Drag & Drop audio upload and MediaRecorder integration in Transcription page`
  - `docs(project): update PROJECT_STATE.md for Sprint 3 completion`
- **Prochaine étape** : Mission 5 - Intégration ASR Whisper.
