# Changelog - Kasa

Toutes les modifications notables apportées au projet **Kasa** seront documentées dans ce fichier.

Le format est basé sur [Keep a Changelog](https://keepachangelog.com/fr/1.0.0/)
et ce projet adhère au [Semantic Versioning](https://semver.org/lang/fr/).

## [Unreleased]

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
