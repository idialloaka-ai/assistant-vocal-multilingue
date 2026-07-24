# Rules of AI Development - Kasa Project

Ce document régit l'ensemble des règles d'ingénierie et de développement pour le projet **Kasa**, assistant vocal IA multilingue (Yoruba, Wolof, Fula).

---

## 1. Règles Git & Gestion des Branches

- **Branche Main Protégée** : Il est strictement INTERDIT de développer ou d'effectuer des commits directement sur la branche `main`.
- **Feature Branches** : Toute nouvelle fonctionnalité, correctif ou tâche de documentation doit être développé(e) sur une branche dédiée nommée selon la convention `feature/<nom-de-fonctionnalite>` (ex: `feature/project-setup`, `feature/language-identification`, `feature/whisper-asr`).
- **Commits Atomiques & Fréquents** : Effectuer des commits courts et fréquents après chaque étape clé validée. Ne jamais accumuler de gros commits monolithiques.
- **Conventional Commits** : Chaque message de commit doit obligatoirement respecter la norme Conventional Commits :
  - `feat`: Nouvelle fonctionnalité.
  - `fix`: Correction de bug.
  - `docs`: Ajout ou modification de la documentation.
  - `style`: Reformatage de code (espaces, virgules) sans changement de logique.
  - `refactor`: Refactorisation du code sans changement de comportement.
  - `test`: Ajout ou modification de tests unitaires/d'intégration.
  - `build`: Changement affectant le système de build ou dépendances (requirements, package.json).
  - `ci`: Modification des scripts/workflows de CI/CD.
  - `chore`: Tâches de maintenance secondaires.

---

## 2. Normes de Code & Bonnes Pratiques

- **Simplicité & Pragmatisme** : Éviter la sur-ingénierie (KISS - Keep It Simple, Stupid). Privilégier un code lisible, maintenable et directement compréhensible.
- **Nommage & Langue** :
  - **Commentaires, Docstrings et Documentation** : Obligatoirement rédiger en **Français**.
  - **Identifiants de Code** (fichiers, dossiers, variables, classes, fonctions, constantes) : Obligatoirement rédiger en **Anglais** (ex: `LanguageClassifier`, `transcribe_audio`, `audio_bytes`).
- **Backend (Python / FastAPI)** :
  - Respecter strictement le guide de style **PEP 8**.
  - Typer systématiquement les arguments de fonctions et valeurs de retour (`type hints`).
  - Utiliser Pydantic pour la validation des schémas de données et de requêtes.
  - Isoler la logique métier dans les services (`backend/app/services/`).
- **Frontend (React)** :
  - Découpage modulaire des composants avec responsabilité unique.
  - Séparation nette entre logique (`hooks`), affichage (`components`) et communication réseau (`services`).
  - Utiliser des styles explicites et cohérents.
- **Intelligence Artificielle & Data** :
  - Ne jamais commiter de données brutes volumineuses ni de poids de modèles lourds dans Git.
  - Structurer le précurseur de traitement audio avec des fonctions découpées et testables.

---

## 3. Documentation & Qualité

- **Documentation Continue** : Chaque sous-dossier de l'architecture doit comporter un fichier `README.md` décrivant son rôle exact.
- **Tests** : Tout service critique backend doit être accompagné d'un test unitaire correspondant dans `backend/tests/`.
- **Variables d'environnement** : Ne jamais intégrer de mots de passe, clés API ou identifiants secrets dans le dépôt. Toujours utiliser des fichiers `.env` et documenter les variables dans `.env.example`.
