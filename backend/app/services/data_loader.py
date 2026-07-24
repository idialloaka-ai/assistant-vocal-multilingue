"""
Service de chargement et de gestion du jeu de données Google FLEURS.

Ce module définit l'architecture de la classe DatasetLoader pour le projet Kasa.
Il ne charge pas encore les données en mémoire mais fournit l'interface propre
et extensible nécessaire pour les étapes futures (Identification de langue et ASR).
"""

from typing import Dict, List, Optional, Union, Any


class DatasetLoader:
    """
    Classe responsable du chargement, de la validation et du découpage
    du jeu de données Google FLEURS pour les langues cibles (Yoruba, Wolof, Fula).
    """

    SUPPORTED_LANGUAGES: Dict[str, str] = {
        "yo": "yo_ng",  # Yoruba (Nigéria)
        "wo": "wo_sn",  # Wolof (Sénégal)
        "ff": "ff_sn",  # Fula (Sénégal)
    }

    def __init__(self, cache_dir: Optional[str] = None, streaming: bool = True) -> None:
        """
        Initialise le chargeur de jeu de données Kasa.

        Args:
            cache_dir (Optional[str]): Répertoire local de mise en cache du dataset.
            streaming (bool): Si True, active le mode streaming de Hugging Face Datasets.
        """
        self.cache_dir = cache_dir
        self.streaming = streaming

    def validate_language(self, language_code: str) -> str:
        """
        Vérifie si le code de langue fourni est pris en charge par le projet Kasa
        et retourne le code BCP-47 Hugging Face correspondant.

        Args:
            language_code (str): Code court de la langue ('yo', 'wo', 'ff') ou code BCP-47.

        Returns:
            str: Code BCP-47 officiel Hugging Face (ex: 'yo_ng').

        Raises:
            ValueError: Si la langue n'est pas prise en charge.
        """
        if language_code in self.SUPPORTED_LANGUAGES:
            return self.SUPPORTED_LANGUAGES[language_code]
        
        valid_bcp47 = set(self.SUPPORTED_LANGUAGES.values())
        if language_code in valid_bcp47:
            return language_code

        raise ValueError(
            f"Langue non supportée : '{language_code}'. "
            f"Les langues valides sont : {list(self.SUPPORTED_LANGUAGES.keys())} ou {list(valid_bcp47)}"
        )

    def load_language(self, language_code: str, split: Optional[str] = None) -> Any:
        """
        Charge les données audio et textuelles pour une langue spécifique.

        Args:
            language_code (str): Code de la langue à charger ('yo', 'wo', 'ff').
            split (Optional[str]): Sous-ensemble spécifique ('train', 'validation', 'test').

        Returns:
            Any: Objet Dataset ou IterableDataset Hugging Face.
        """
        raise NotImplementedError(
            "La méthode 'load_language' sera implémentée lors des prochaines missions."
        )

    def load_dataset(self, split: Optional[str] = None) -> Dict[str, Any]:
        """
        Charge l'ensemble des données pour toutes les langues cibles du projet Kasa.

        Args:
            split (Optional[str]): Sous-ensemble spécifique à charger.

        Returns:
            Dict[str, Any]: Dictionnaire associant chaque code de langue à son Dataset.
        """
        raise NotImplementedError(
            "La méthode 'load_dataset' sera implémentée lors des prochaines missions."
        )

    def get_train_split(self, language_code: str) -> Any:
        """
        Récupère l'ensemble d'entraînement ('train') pour une langue donnée.

        Args:
            language_code (str): Code de la langue ('yo', 'wo', 'ff').

        Returns:
            Any: Dataset d'entraînement.
        """
        raise NotImplementedError(
            "La méthode 'get_train_split' sera implémentée lors des prochaines missions."
        )

    def get_test_split(self, language_code: str) -> Any:
        """
        Récupère l'ensemble de test ('test') pour une langue donnée.

        Args:
            language_code (str): Code de la langue ('yo', 'wo', 'ff').

        Returns:
            Any: Dataset de test.
        """
        raise NotImplementedError(
            "La méthode 'get_test_split' sera implémentée lors des prochaines missions."
        )
