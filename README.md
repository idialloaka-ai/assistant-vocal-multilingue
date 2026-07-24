<p align="center">
  <img src="assets/branding/logo_kasa_wordmark.png" alt="Logo Kasa" width="380" />
</p>

<h1 align="center">Kasa - Assistant Vocal Multilingue IA</h1>

<p align="center">
  <b>Système d'identification de langues africaines et assistant vocal intelligent (Yoruba, Wolof, Fula)</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue.svg" alt="Python 3.10+" />
  <img src="https://img.shields.io/badge/FastAPI-0.110.0-009688.svg" alt="FastAPI" />
  <img src="https://img.shields.io/badge/React-18-61DAFB.svg" alt="React 18" />
  <img src="https://img.shields.io/badge/Whisper-ASR-orange.svg" alt="Whisper ASR" />
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="License MIT" />
</p>

---

## 📌 Présentation

**Kasa** (mot signifiant *"Parler / Langue"* dans plusieurs dialectes africains) est un **assistant vocal multilingue fondé sur l'intelligence artificielle**. 

Le projet a pour ambition de briser les barrières linguistiques et technologiques en offrant une solution robuste d'**identification automatique de la langue**, de **transcription automatique de la parole (ASR)** et d'**assistance conversationnelle intelligente (RAG / GenAI)** pour les langues subsahariennes peu dotées :
- 🇳🇬 **Yoruba** (`yo`)
- 🇸🇳 **Wolof** (`wo`)
- 🇬🇳/🇸🇳 **Fula / Peul** (`ff`)

---

## 🎯 Objectifs du Projet

1. **Identification Automatique de Langue** : Classifier avec haute précision la langue d'un extrait audio parmi le Yoruba, le Wolof et le Fula.
2. **Transcription Vocale Améliorée (ASR)** : Adapter et exploiter le modèle **Whisper** pour transcrire fidèlement la parole dans les langues cibles.
3. **Recherche Vectorielle Contextuelle (RAG)** : Indexer et rechercher des informations dans une base vectorielle **FAISS** à l'aide d'embeddings multilingues (**Sentence Transformers**).
4. **Interface Vocal-Texte Ergonomique** : Offrir une application web moderne (**React / Vite**) couplée à une API haute performance (**FastAPI**).

---

## 📊 Exploration des Données (Dataset Google FLEURS)

Le projet s'appuie sur le jeu de données officiel **Google FLEURS** (`google/fleurs`), corpus audio multilingue haute fidélité (16 kHz mono) annoté en texte.

### Langues Sélectionnées et Codes BCP-47 :
- 🇳🇬 **Yoruba (`yo_ng`)** : 3 885 échantillons audio (~14.5 heures au total).
- 🇸🇳 **Wolof (`wo_sn`)** : 3 155 échantillons audio (~11.9 heures au total).
- 🇸🇳 **Fula (`ff_sn`)** : 3 395 échantillons audio (~12.8 heures au total).

### Justification des Langues :
Ces trois langues représentent plus de 80 millions de locuteurs en Afrique de l'Ouest. La combinaison de variantes nigérianes (`yo_ng`) et sénégalaises (`wo_sn`, `ff_sn`) permet d'évaluer la robustesse des modèles face à des zones géographiques et acoustiques variées.

### Synthèse des Données :
- **Total général** : 10 435 extraits audio parallèles pour une durée cumulée de **~39.2 heures**.
- **Format audio** : 16 000 Hz, mono, float32 (directement compatible avec OpenAI Whisper).
- **Durée moyenne des audios** : 13.5 secondes par extrait.
- **Rapport de synthèse détaillé** : Consulter [`backend/docs/dataset_summary.md`](backend/docs/dataset_summary.md) et le notebook d'exploration [`backend/notebooks/01_dataset_exploration.ipynb`](backend/notebooks/01_dataset_exploration.ipynb).

---

## 🛠️ Stack Technique

| Domaine | Technologies Utilisées |
| :--- | :--- |
| **Jeux de données Audio** | Google FLEURS (Sub-Saharan Africa subset) |
| **Identification & ML** | Scikit-learn, PyTorch, Librosa |
| **Transcription ASR** | OpenAI Whisper / Hugging Face Transformers |
| **Vector DB & RAG** | FAISS, Sentence Transformers (`paraphrase-multilingual-MiniLM-L12-v2`) |
| **Backend API** | FastAPI, Uvicorn, Pydantic |
| **Frontend UI** | React 18, Vite, Lucide Icons |
| **Qualité & CI** | Pytest, Ruff, Conventional Commits |

---

## 📐 Architecture du Projet

```text
assistant-vocal-multilingue/
├── backend/                  # Application Backend & Moteurs IA
│   ├── app/                  # Application FastAPI
│   │   ├── api/              # Endpoints REST & WebSockets
│   │   ├── core/             # Configuration, Sécurité, Logging
│   │   ├── services/         # Services IA (data_loader.py, Language ID, Whisper ASR, FAISS)
│   │   ├── models/           # Entités métier internes
│   │   ├── schemas/          # Schémas de validation Pydantic
│   │   └── utils/            # Prétraitement audio & helpers
│   ├── data/                 # Jeux de données bruts/transformés & Index FAISS
│   ├── docs/                 # Documentation technique du dataset (dataset_summary.md)
│   ├── notebooks/            # Notebooks Jupyter (01_dataset_exploration.ipynb)
│   ├── scripts/              # Scripts d'automatisation et d'évaluation
│   └── tests/                # Suite de tests unitaires et d'intégration
├── frontend/                 # Application Frontend React
│   ├── public/               # Ressources statiques publiques
│   └── src/                  # Code source React (Composants, Pages, Hooks, Services)
├── docs/                     # Documentation d'architecture et présentations
│   └── presentation/         # Supports de soutenance de fin de formation
├── assets/                   # Identité visuelle et média
│   └── branding/             # Logo officiel Kasa
├── AI_DEVELOPMENT_RULES.md   # Règles strictes de développement du projet
├── CHANGELOG.md              # Journal des modifications
├── CONTRIBUTING.md           # Guide de contribution
├── LICENSE                   # Licence MIT
├── .env.example              # Template des variables d'environnement
├── .gitignore                # Gestion des exclusions Git
├── requirements.txt          # Dépendances Python Backend
└── package.json              # Dépendances Node.js Frontend
```

---

## 🗺️ Roadmap de Développement

- [x] **Mission 1 : Initialisation & Architecture** (Structure, règles Git, documentation, configurations)
- [x] **Mission 2 : Exploration & Préparation des Données** (Chargement & analyse de Google FLEURS Yoruba/Wolof/Fula)
- [ ] **Mission 3 : Identification de Langue** (Extraction de caractéristiques & Classifieur)
- [ ] **Mission 4 : Intégration ASR Whisper** (Pipeline de transcription automatique)
- [ ] **Mission 5 : Module RAG & FAISS** (Embeddings multilingues & recherche vectorielle)
- [ ] **Mission 6 : API FastAPI Backend** (Endpoints REST & WebSockets audio)
- [ ] **Mission 7 : Application Frontend React** (Interface interactive & enregistrement audio)
- [ ] **Mission 8 : Tests, Évaluation & Soutenance** (Mesure des métriques WER/Accuracy et présentation finalisée)

---

## ⚙️ Installation (À compléter)

```bash
# 1. Cloner le dépôt
git clone https://github.com/votre-compte/assistant-vocal-multilingue.git
cd assistant-vocal-multilingue

# 2. Configurer l'environnement virtuel Python Backend
python -m venv .venv
source .venv/bin/activate  # Sur Windows : .venv\Scripts\activate
pip install -r requirements.txt

# 3. Configurer l'environnement Frontend React
cd frontend
npm install
```

---

## 🚀 Utilisation (À compléter)

```bash
# Lancement du serveur backend FastAPI (Depuis la racine)
uvicorn backend.app.main:app --reload --port 8000

# Lancement de l'application frontend React (Depuis ./frontend)
npm run dev
```

---

## 📜 Licence

Ce projet est sous licence **MIT**. Consulter le fichier [LICENSE](LICENSE) pour plus d'informations.
