"""
Script d'entraînement du modèle LangID Kasa à partir du dataset FLEURS (Google).

FLEURS (https://huggingface.co/datasets/google/fleurs) est un dataset audio
multilingue parallèle qui couvre exactement les langues cibles du projet
Kasa : Wolof (wo_sn), Fula (ff_sn), Yoruba (yo_ng), Hausa (ha_ng) et
Français (fr_fr).

===============================================
DÉPENDANCES
===============================================
pip install datasets scikit-learn joblib soundfile --break-system-packages

(datasets télécharge et met en cache les fichiers audio automatiquement,
aucun téléchargement manuel n'est nécessaire)

===============================================
UTILISATION
===============================================
Depuis la racine assistant-vocal-multilingue/backend :
    python scripts/train_langid_model_fleurs.py

Le modèle sera sauvegardé à :
    backend/data/models/langid_model.joblib

Le premier lancement peut prendre du temps (téléchargement des audios
FLEURS, ~4000 échantillons par langue, mis en cache localement par la
librairie datasets pour les lancements suivants).
"""

import io
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

try:
    from app.utils.audio_processor import AudioProcessor
except ImportError:
    from backend.app.utils.audio_processor import AudioProcessor

try:
    import joblib
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.model_selection import train_test_split
    from sklearn.metrics import classification_report
except ImportError:
    print(
        "Dépendances manquantes. Installe-les avec :\n"
        "  pip install scikit-learn joblib --break-system-packages"
    )
    sys.exit(1)

try:
    from datasets import Audio, load_dataset
except ImportError:
    print(
        "La librairie 'datasets' de Hugging Face est manquante. Installe-la avec :\n"
        "  pip install datasets soundfile --break-system-packages"
    )
    sys.exit(1)

try:
    import soundfile as sf
except ImportError:
    print(
        "La librairie 'soundfile' est manquante. Installe-la avec :\n"
        "  pip install soundfile --break-system-packages"
    )
    sys.exit(1)


# ===============================================
# CONFIGURATION
# ===============================================
# Mapping entre le code de langue interne Kasa et le config FLEURS correspondant
FLEURS_LANGUAGE_MAP: dict[str, str] = {
    "wo": "wo_sn",  # Wolof (Sénégal)
    "ff": "ff_sn",  # Fula / Peul (Sénégal)
    "yo": "yo_ng",  # Yoruba (Nigéria)
    "ha": "ha_ng",  # Hausa (Nigéria)
    "fr": "fr_fr",  # Français (France)
}

MODEL_OUTPUT_PATH = os.path.join("data", "models", "langid_model.joblib")

# Limite du nombre d'échantillons par langue (mets None pour tout utiliser).
# Utile pour un premier entraînement rapide ; augmente cette valeur (ou mets
# None) pour un modèle plus précis une fois que le pipeline fonctionne.
MAX_SAMPLES_PER_LANGUAGE = 500


def load_fleurs_split(lang_code: str, fleurs_config: str, split: str = "train"):
    """
    Télécharge (ou charge depuis le cache local) un split FLEURS pour une
    langue donnée, et retourne les échantillons audio bruts.

    Le décodage automatique de la colonne audio est désactivé
    (decode=False) : par défaut, `datasets` tente d'utiliser `torchcodec`
    pour décoder l'audio, une dépendance au support Windows expérimental et
    peu fiable (nécessite conda + une version précise de FFmpeg). On
    récupère donc les octets bruts et on les décode nous-mêmes avec
    `soundfile`, déjà utilisé ailleurs dans le projet Kasa.
    """
    print(f"Chargement de FLEURS[{fleurs_config}] (split={split})...")
    dataset = load_dataset("google/fleurs", fleurs_config, split=split)
    dataset = dataset.cast_column("audio", Audio(decode=False))

    if MAX_SAMPLES_PER_LANGUAGE is not None and len(dataset) > MAX_SAMPLES_PER_LANGUAGE:
        dataset = dataset.select(range(MAX_SAMPLES_PER_LANGUAGE))

    print(f"  -> {len(dataset)} échantillons chargés pour '{lang_code}' ({fleurs_config}).")
    return dataset


def extract_features_from_fleurs(dataset, lang_code: str) -> list[np.ndarray]:
    """
    Extrait les caractéristiques acoustiques (via AudioProcessor) de chaque
    échantillon audio FLEURS.

    Comme le décodage auto est désactivé (voir load_fleurs_split), chaque
    échantillon audio arrive sous forme d'octets bruts (WAV/FLAC selon le
    dataset). On les décode manuellement avec `soundfile`, ce qui évite
    complètement la dépendance à `torchcodec`.
    """
    features_list = []
    total = len(dataset)

    for idx, sample in enumerate(dataset, start=1):
        try:
            audio_bytes = sample["audio"]["bytes"]
            audio_array, sampling_rate = sf.read(io.BytesIO(audio_bytes), dtype="float32")

            # Certains fichiers peuvent être stéréo : on ramène en mono par sécurité
            if audio_array.ndim > 1:
                audio_array = audio_array.mean(axis=1)

            features = AudioProcessor.extract_features(audio_array, sampling_rate)
            features_list.append(features)

            if idx % 50 == 0 or idx == total:
                print(f"  [{lang_code}] {idx}/{total} échantillons traités")
        except Exception as err:
            print(f"  [{lang_code}] ERREUR sur l'échantillon {idx} : {err}")
            features_list.append(None)

    return features_list


def main() -> None:
    print("=" * 60)
    print("Entraînement du modèle LangID Kasa à partir de FLEURS")
    print("=" * 60)

    X_list: list[np.ndarray] = []
    y_list: list[str] = []

    # 1. Chargement + extraction des features pour chaque langue
    for lang_code, fleurs_config in FLEURS_LANGUAGE_MAP.items():
        dataset = load_fleurs_split(lang_code, fleurs_config, split="train")
        features = extract_features_from_fleurs(dataset, lang_code)

        for feat in features:
            if feat is not None:
                X_list.append(feat)
                y_list.append(lang_code)

    X = np.array(X_list)
    y = np.array(y_list)

    print(f"\nTotal : {len(X)} échantillons valides sur {len(FLEURS_LANGUAGE_MAP)} langues.")
    print(f"Distribution des classes : {dict(zip(*np.unique(y, return_counts=True)))}")

    if len(set(y)) < 2:
        print("ERREUR : il faut au moins 2 langues valides pour entraîner un classifieur.")
        sys.exit(1)

    # 2. Séparation train / test
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    # 3. Entraînement du classifieur
    print("\nEntraînement du modèle RandomForest...")
    model = RandomForestClassifier(
        n_estimators=300,
        max_depth=20,
        class_weight="balanced",
        random_state=42,
        n_jobs=-1,
    )
    model.fit(X_train, y_train)

    # 4. Évaluation
    print("\nÉvaluation sur le jeu de test :")
    y_pred = model.predict(X_test)
    print(classification_report(y_test, y_pred))

    # 5. Sauvegarde du modèle
    os.makedirs(os.path.dirname(MODEL_OUTPUT_PATH), exist_ok=True)
    joblib.dump(model, MODEL_OUTPUT_PATH)
    print(f"\nModèle sauvegardé avec succès à : {MODEL_OUTPUT_PATH}")
    print("Redémarre ton serveur FastAPI pour que langid_service.py charge ce nouveau modèle.")


if __name__ == "__main__":
    main()