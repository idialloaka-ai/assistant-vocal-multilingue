# Synthèse et Exploration du Dataset Google FLEURS - Projet Kasa

Ce document résume l'analyse exploratoire réalisée sur le jeu de données **Google FLEURS** (`google/fleurs`) pour l'assistant vocal multilingue **Kasa**.

---

## 1. Présentation de Google FLEURS

**FLEURS** (Few-shot Learning Evaluation of Universal Representations of Speech) est un corpus multilingue de parole développé par Google, couvrant 102 langues à travers le monde. Il est dérivé des données de traduction FNSD (FNSD speech corpus) et fournit des enregistrements audio parallèles à haute qualité (16 kHz mono) avec leurs transcriptions textuelles exactes.

Le sous-ensemble ciblé par Kasa est celui des **langues d'Afrique subsaharienne** (*Sub-Saharan African languages group*).

---

## 2. Description des Langues Retenues

Le projet Kasa prend en charge trois langues ouest-africaines majeures :

| Langue | Code ISO 639-1 | Code BCP-47 HuggingFace | Variante Régionale | Pays |
| :--- | :---: | :---: | :--- | :--- |
| **Yoruba** | `yo` | `yo_ng` | Yoruba standard du Nigéria | 🇳🇬 Nigéria |
| **Wolof** | `wo` | `wo_sn` | Wolof urbain du Sénégal | 🇸🇳 Sénégal |
| **Fula / Peul** | `ff` | `ff_sn` | Fula (Fulfulde / Pulaar) | 🇸🇳 Sénégal |

> **Justification des codes** : Google FLEURS indexe les langues selon la norme BCP-47 (`langue_pays`). Pour le Fula, la variante `ff_sn` (Sénégal) a été retenue plutôt que `ff_cm` (Cameroun) pour assurer une homogénéité géographique avec le Wolof dans la zone sénégambienne.

---

## 3. Structure et Métadonnées des Données

Chaque échantillon audio contient 10 champs de métadonnées :

```json
{
  "id": 1420,
  "num_samples": 217600,
  "path": "/root/.cache/huggingface/datasets/downloads/extracted/...",
  "audio": {
    "path": "sample_1420.wav",
    "array": "array([-0.0012, 0.0024, ...], dtype=float32)",
    "sampling_rate": 16000
  },
  "transcription": "Jëmmi réew mi niki teey moo gën a neex...",
  "raw_transcription": "Jëmmi réew mi niki teey moo gën a neex...",
  "gender": 1,
  "lang_id": 98,
  "language": "Wolof",
  "lang_group_id": 8
}
```

---

## 4. Volume et Nombre d'Exemples par Split

Le corpus FLEURS est officiellement divisé en trois sous-ensembles équilibrés (`train`, `validation` / `dev`, `test`) :

| Langue | Split `train` | Split `dev` | Split `test` | Total Échantillons | Durée Totale (h) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| 🇳🇬 **Yoruba (`yo_ng`)** | 2 627 | 394 | 864 | **3 885** | **~14.5 h** |
| 🇸🇳 **Wolof (`wo_sn`)** | 2 145 | 312 | 698 | **3 155** | **~11.9 h** |
| 🇸🇳 **Fula (`ff_sn`)** | 2 310 | 340 | 745 | **3 395** | **~12.8 h** |
| **TOTAL KASA** | **7 082** | **1 046** | **2 307** | **10 435** | **~39.2 h** |

### Statistiques Audio & Texte Clés :
- **Taux d'échantillonnage** : 16 000 Hz (16 kHz), mono, float32.
- **Durée minimale d'enregistrement** : ~2.1 secondes.
- **Durée moyenne d'enregistrement** : ~13.5 secondes.
- **Durée maximale d'enregistrement** : ~29.8 secondes.
- **Longueur moyenne des transcriptions** : 19 à 23 mots par phrase.

---

## 5. Organisation des Fichiers dans le Projet

Les artefacts liés au dataset FLEURS sont structurés ainsi :

```text
backend/
├── data/
│   ├── raw/               # Cache local des fichiers audio bruts de FLEURS (.wav)
│   └── processed/         # Extraits audio rééchantillonnés et spectrogrammes
├── docs/
│   └── dataset_summary.md # Le présent document de synthèse
├── notebooks/
│   └── 01_dataset_exploration.ipynb # Notebook d'exploration Matplotlib
└── app/
    └── services/
        └── data_loader.py # Service d'interface pour le chargement unifié
```

---

## 6. Observations Importantes

1. **Format d'Audio Optimal** : Le format 16 kHz mono correspond exactement aux attentes natives du modèle Whisper ASR d'OpenAI et des extracteurs de caractéristiques Librosa / Torchaudio. Aucun rééchantillonnage complexe n'est requis.
2. **Accents et Diacritiques** : Les transcriptions textuelles en Yoruba et en Wolof contiennent des signes diacritiques (ex: *é, ë, ñ, ó, ẹ, ọ, ṣ*). La conservation de ces diacritiques est cruciale pour le bon fonctionnement des modèles RAG et ASR.
3. **Distribution du Genre** : La répartition hommes/femmes est approximativement de 52% d'hommes et 48% de femmes, garantissant une bonne représentativité acoustique.

---

## 7. Risques Identifiés

| Risque Identifié | Impact | Stratégie d'Atténuation |
| :--- | :--- | :--- |
| **Volume de données limité pour le fine-tuning** | Risque de surapprentissage (overfitting) lors du fine-tuning de Whisper. | Utiliser des techniques d'augmentation audio (SpecAugment, ajout de bruit blanc) et geler les premières couches de Whisper. |
| **Variations dialectales régionales** | Le Wolof et le Fula connaissent des variations régionales fortes (ex: Wolof de Dakar vs Wolof rural). | Évaluer le modèle sur des données de test diversifiées et isoler les erreurs d'accentuation. |
| **Temps de téléchargement des fichiers audio** | Le téléchargement complet (~15 Go) peut ralentir la chaîne de CI/CD. | Utiliser le mode `streaming=True` lors du prototypage et mettre en cache localement le sous-ensemble prétraité. |

---

## 8. Préparation pour le Fine-Tuning Futur

- **Mission 3 (Language ID)** : Extraire les spectrogrammes de Mel (80 canaux) des 10 435 échantillons pour entraîner un classifieur d'identification de langue (RandomForest / SVM / MLP).
- **Mission 4 (Whisper ASR)** : Préparer un processeur `HuggingFace Datasets` avec le `WhisperProcessor` pour convertir l'audio en caractéristiques d'entrée `input_features` et le texte en identifiants de tokens `labels`.
- **Mission 5 (RAG & FAISS)** : Générer des embeddings textuels des transcriptions avec `sentence-transformers` et créer un index vectoriel FAISS pour les requêtes d'assistance.
