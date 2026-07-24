# État du Projet Kasa (PROJECT_STATE.md)

## 📌 Vue d'ensemble du projet
**Kasa** est un assistant vocal multilingue intelligent basé sur l'IA, ciblant trois langues subsahariennes peu dotées :
- 🇳🇬 **Yoruba (`yo`)**
- 🇸🇳 **Wolof (`wo`)**
- 🇬🇳/🇸🇳 **Fula / Peul (`ff`)**

Le projet est structuré selon une architecture modulaire hybride (FastAPI pour le backend, React/Vite/TailwindCSS pour le frontend).

---

## 🚦 Statut Général des Sprints / Missions

| Mission | Description | Statut |
| :--- | :--- | :--- |
| **Mission 1** | Initialisation & Architecture du projet | ✅ Terminé |
| **Mission 2** | Exploration & Préparation du Dataset Google FLEURS | ✅ Terminé |
| **Mission 3** | Socle Backend FastAPI (Core, Logging, Routes, Stubs 501, Tests) | ✅ Terminé |
| **Mission 4** | Module Identification de la Langue (LangID - Feature Extraction & Classifier) | ✅ Terminé |
| **Mission 5** | Construction du Frontend React & Navigation (Sprint 1 Frontend) | ✅ Terminé |
| **Mission 6** | Intégration ASR Whisper (Pipeline de transcription automatique) | ⏳ Prochaine étape |
| **Mission 7** | Module RAG & Base Vectorielle FAISS (Embeddings SentenceTransformers) | 🔴 Non démarré |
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
  - `POST /asr/transcribe` : (Stub 501 - Mission 6)
  - `POST /retrieval/search` : (Stub 501 - Mission 7)

### Frontend (`frontend/`)
- **Framework UI** : React 18 + Vite + TailwindCSS + React Router + Lucide Icons
- **Composants & Layouts** :
  - `Sidebar.jsx` : Barre latérale avec logo Kasa, navigation responsive et statut du backend API.
  - `MainLayout.jsx` : Structure réactive desktop/mobile.
- **Pages créées** :
  - `Home.jsx` (Accueil) : Titre "Kasa", sous-titre "Assistant vocal multilingue", zone d'import audio, boutons "Choisir un fichier" et "Enregistrer", zone de cartes de résultats ("En attente...").
  - `Transcription.jsx` : Contrôle d'enregistrement vocal direct.
  - `History.jsx` : Historique des sessions.
  - `Settings.jsx` : Sélecteurs de modèles (Whisper pré-entraîné / fine-tuné) et de langues (Yoruba, Wolof, Fula).
  - `About.jsx` : Présentation du projet et statistiques Google FLEURS.

---

## 📑 Journal des Sprints

### Sprint 1 Frontend React (Récent) : Construction de l'Interface Utilisateur Kasa
- **Résumé des travaux** :
  1. Configuration du build system Vite (`vite.config.js`), TailwindCSS (`tailwind.config.js`), PostCSS (`postcss.config.js`) et HTML5 (`index.html`).
  2. Implémentation du système de style global Tailwind avec la charte visuelle Kasa (Blanc, Bleu Kasa, Gris clair).
  3. Implémentation de la barre latérale responsive `Sidebar.jsx` et du routage applicatif `App.jsx`.
  4. Création des 5 pages de l'application (`Home`, `Transcription`, `History`, `Settings`, `About`).
- **Commits réalisés** :
  - `feat(frontend): setup Vite, TailwindCSS and React Router infrastructure`
  - `feat(frontend): implement responsive Sidebar, MainLayout and page components`
  - `docs(project): update PROJECT_STATE.md for Sprint 1 Frontend React completion`
- **Prochaine étape** : Mission 6 - Intégration ASR Whisper.
