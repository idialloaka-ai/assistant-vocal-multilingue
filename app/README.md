# AfriVoice AI

Assistant vocal intelligent multilingue pour les **langues africaines**.
Il écoute un utilisateur, identifie automatiquement la langue parlée, retranscrit
la voix, puis traduit le contenu en **français** — le tout via un pipeline
Whisper → détection de langue → FAISS → traduction NLLB-200.

Basé sur le dataset [Google FLEURS](https://huggingface.co/datasets/google/fleurs).

## Langues ciblées

Wolof · Yoruba · Hausa · Fulfulde · Lingala · Bambara · Swahili · Igbo · Amharique

## Architecture

```
app/
├── data/                     # Données (dataset, audio, CSV) — vide par défaut
├── models/                   # Modèles entraînés (.pkl, index FAISS)
├── notebooks/                # Exploration & visualisations
│   └── 01_exploration_fleurs.ipynb
├── src/                      # Étapes du pipeline (une classe par module)
│   ├── loader.py             # Chargement FLEURS (pandas)
│   ├── preprocessing.py      # Nettoyage, dropna, normalisation labels/audio
│   ├── feature_engineering.py# MFCC + spectrogrammes Mel
│   ├── lang_detector.py      # Détection langue (ML + Deep Learning, héritage)
│   ├── speech_to_text.py     # Whisper (voix → texte)
│   ├── translator.py         # NLLB-200 (texte → français)
│   ├── retrieval.py          # FAISS + Sentence Transformers (RAG)
│   ├── pipeline.py           # Orchestrateur complet
│   └── interface.py          # Interface Streamlit
├── utils/                    # Base réutilisable
│   ├── base.py               # Classe abstraite PipelineComponent (héritage)
│   ├── config.py             # Configuration centralisée (dataclass)
│   ├── logger.py             # Journalisation
│   └── audio_utils.py        # Chargement / normalisation audio
├── frontend/                 # Frontend HTML/JS
│   ├── index.html
│   ├── styles.css
│   └── app.js
├── requirements.txt
└── main.py                   # Serveur FastAPI + service du frontend
```

### Principes de conception logicielle

- **Classes & héritage** : tous les composants héritent de `PipelineComponent`
  (contrat `run`, logger, config partagés). `lang_detector.py` illustre une
  hiérarchie `BaseLanguageDetector → MLLanguageDetector / DeepLanguageDetector`.
- **Modules** : chaque étape du pipeline vit dans son propre module.
- **Fabrique / polymorphisme** : `build_detector()` retourne l'implémentation
  ML ou Deep Learning selon la configuration.

## Installation

```bash
cd app
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

## Lancement

### API + frontend HTML/JS

```bash
# depuis la racine du projet
uvicorn app.main:app --reload
```

Puis ouvrez http://localhost:8000 : enregistrez votre voix ou importez un
fichier audio, l'application affiche la transcription, la langue détectée et
la traduction française.

### Interface Streamlit (alternative)

```bash
streamlit run app/src/interface.py
```

## Pipeline

```
Voix → Whisper → Texte → Embedding → FAISS → Contexte → NLLB-200 → Français
```

## Endpoints API

| Méthode | Route           | Description                                  |
| ------- | --------------- | -------------------------------------------- |
| GET     | `/api/health`   | État du service + langues supportées         |
| POST    | `/api/process`  | Traite un audio (`file`, `source_lang` opt.) |

> Note : les modèles (Whisper, NLLB-200, embeddings) sont téléchargés au premier
> appel et peuvent être volumineux. Un GPU est recommandé pour de bonnes performances.
