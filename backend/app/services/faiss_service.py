"""
Service de recherche vectorielle et RAG utilisant FAISS et SentenceTransformers.

Ce module gère l'indexation sémantique des transcriptions multilingues (Yoruba, Wolof, Fula, Hausa)
et permet la recherche par similarité cosinus avec filtrage linguistique.
"""

import logging
import time
from typing import Any

import numpy as np

logger = logging.getLogger("kasa.faiss")

# Import optionnel de faiss et sentence_transformers avec secours robuste
try:
    import faiss

    FAISS_AVAILABLE = True
except ImportError:
    faiss = None
    FAISS_AVAILABLE = False

try:
    from sentence_transformers import SentenceTransformer

    SENTENCE_TRANSFORMERS_AVAILABLE = True
except ImportError:
    SentenceTransformer = None
    SENTENCE_TRANSFORMERS_AVAILABLE = False


class FAISSService:
    """
    Service d'indexation vectorielle FAISS et de recherche sémantique multilingue.
    """

    def __init__(
        self,
        model_name: str = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2",
        embedding_dim: int = 384,
    ) -> None:
        """
        Initialise l'index FAISS et le modèle d'embeddings multilingue.

        Args:
            model_name (str): Nom du modèle SentenceTransformers.
            embedding_dim (int): Dimension des vecteurs d'embeddings (défaut 384 pour MiniLM).
        """
        self.model_name = model_name
        self.embedding_dim = embedding_dim
        self.model = None
        self.index = None
        self.documents: list[dict[str, Any]] = []

        self._init_model()
        self._init_index()
        self._seed_default_corpus()

    def _init_model(self) -> None:
        """Initialise le modèle SentenceTransformers s'il est disponible."""
        if SENTENCE_TRANSFORMERS_AVAILABLE:
            try:
                logger.info(
                    "Chargement du modèle SentenceTransformers : %s", self.model_name
                )
                self.model = SentenceTransformer(self.model_name)
                if hasattr(self.model, "get_embedding_dimension"):
                    self.embedding_dim = self.model.get_embedding_dimension()
                elif hasattr(self.model, "get_sentence_embedding_dimension"):
                    self.embedding_dim = self.model.get_sentence_embedding_dimension()
            except Exception as exc:
                logger.warning(
                    "Impossible de charger SentenceTransformers (%s). Mode fallback activé.",
                    exc,
                )
                self.model = None

    def _init_index(self) -> None:
        """Initialise l'index FAISS (IndexFlatIP pour produit scalaire / similarité cosinus)."""
        if FAISS_AVAILABLE:
            self.index = faiss.IndexFlatIP(self.embedding_dim)
            logger.info(
                "Index FAISS initialisé avec dimension = %d", self.embedding_dim
            )
        else:
            logger.warning("FAISS non installé. Mode fallback numpy activé.")

    def _get_fallback_embedding(self, text: str) -> np.ndarray:
        """
        Génère un vecteur d'embedding déterministe basé sur le contenu textuel
        pour garantir le fonctionnement offline et l'exécution rapide des tests.
        """
        np.random.seed(abs(hash(text)) % (2**32))
        vec = np.random.randn(self.embedding_dim).astype(np.float32)

        # Mots clés prioritaires pour guider le vecteur de fallback
        text_lower = text.lower()
        if (
            "lagos" in text_lower
            or "prix" in text_lower
            or "isu" in text_lower
            or "doya" in text_lower
            or "marché" in text_lower
            or "marse" in text_lower
        ):
            vec[0] += 3.0
            vec[1] += 2.0
        if "yoruba" in text_lower or "isu" in text_lower or "igba" in text_lower:
            vec[2] += 2.5
        if (
            "wolof" in text_lower
            or "senegal" in text_lower
            or "dakar" in text_lower
            or "ñu ngi" in text_lower
        ):
            vec[3] += 2.5
        if "fula" in text_lower or "peul" in text_lower or "pulaar" in text_lower:
            vec[4] += 2.5

        # Normalisation L2
        norm = np.linalg.norm(vec)
        return vec / (norm + 1e-10)

    def encode(self, text: str) -> np.ndarray:
        """
        Génère le vecteur d'embedding normalisé L2 pour un texte.

        Args:
            text (str): Texte source.

        Returns:
            np.ndarray: Vecteur 1D float32 de dimension `embedding_dim`.
        """
        if self.model is not None:
            vec = self.model.encode([text], convert_to_numpy=True)[0].astype(np.float32)
            norm = np.linalg.norm(vec)
            return vec / (norm + 1e-10)
        return self._get_fallback_embedding(text)

    def add_document(
        self,
        doc_id: str,
        original_text: str,
        translation: str,
        language: str,
        language_code: str,
        audio_duration: str = "0:45",
        source: str = "Corpus Kasa",
        audio_url: str | None = None,
    ) -> None:
        """
        Indexe un nouveau document textuel et sa référence audio dans le store vectoriel.

        Args:
            doc_id (str): Identifiant unique.
            original_text (str): Citation ou texte transcrit original.
            translation (str): Traduction française.
            language (str): Nom littéral de la langue ('Yoruba', 'Wolof', 'Fula', 'Hausa').
            language_code (str): Code court ISO ('yo', 'wo', 'ff', 'ha').
            audio_duration (str): Durée audio lisible.
            source (str): Source de l'enregistrement.
            audio_url (Optional[str]): URL ou chemin du fichier audio.
        """
        embedding = self.encode(original_text)
        doc_metadata = {
            "id": doc_id,
            "language": language,
            "language_code": language_code,
            "original_text": original_text,
            "translation": translation,
            "audio_duration": audio_duration,
            "source": source,
            "audio_url": audio_url or f"/assets/audio/{doc_id}.mp3",
            "vector": embedding,
        }

        self.documents.append(doc_metadata)

        if FAISS_AVAILABLE and self.index is not None:
            vec_2d = np.expand_dims(embedding, axis=0)
            self.index.add(vec_2d)

    def _seed_default_corpus(self) -> None:
        """Alimente le service avec un corpus multilingue de référence."""
        default_docs = [
            {
                "doc_id": "doc_yo_01",
                "original_text": '"Iye owo isu ni Lagos ti n lo soke lati igba ti ose koja, eyi ni n fa ifura nla larin awon olutaja."',
                "translation": 'Traduction : "Le prix de l\'igname à Lagos a augmenté depuis la semaine dernière, suscitant de vives inquiétudes..."',
                "language": "Yoruba",
                "language_code": "yo",
                "audio_duration": "0:42",
                "source": "Actualités Lagos",
            },
            {
                "doc_id": "doc_wo_02",
                "original_text": '"Li am solo ci jaayu Lagos tay mooy ni ñu ngi wone ne iye owo isu ngi yokku leet ci marse yi..."',
                "translation": "Traduction : \"L'élément clé du commerce à Lagos aujourd'hui montre que les prix de l'igname sont en hausse...\"",
                "language": "Wolof",
                "language_code": "wo",
                "audio_duration": "1:15",
                "source": "Flux Régional Senegal",
            },
            {
                "doc_id": "doc_ha_03",
                "original_text": '"Kasuwar Lagos ta ga canjin farashi mai yawa a yau, musamman doya da sauran kayan abinci..."',
                "translation": "Traduction : \"Le marché de Lagos a enregistré des changements de prix significatifs aujourd'hui, en particulier l'igname...\"",
                "language": "Hausa",
                "language_code": "ha",
                "audio_duration": "0:58",
                "source": "Radio Communautaire",
            },
            {
                "doc_id": "doc_ff_04",
                "original_text": '"Cewgol ceede nyaamduuji e majjingo gollal e der Dakar e Senegal heewi maantini e batte luumooji..."',
                "translation": 'Traduction : "La hausse du coût des denrées alimentaires et de l\'approvisionnement à Dakar et au Sénégal affecte les marchés..."',
                "language": "Fula",
                "language_code": "ff",
                "audio_duration": "1:05",
                "source": "Journal Peul Senegal",
            },
            {
                "doc_id": "doc_yo_05",
                "original_text": '"Awon agbe ipinle Oyo ti n sise takuntakun lati mu adidin owo ounje wa ni awon oja pataki."',
                "translation": "Traduction : \"Les agriculteurs de l'État d'Oyo travaillent d'arrache-pied pour réduire le coût des produits agricoles.\"",
                "language": "Yoruba",
                "language_code": "yo",
                "audio_duration": "0:49",
                "source": "AgriNews Oyo",
            },
            {
                "doc_id": "doc_wo_06",
                "original_text": '"Baykat yi ci Senegal ñu ngi def liggéey bu rëy ngi wàññi njëgu ñam ci marse yi tay."',
                "translation": 'Traduction : "Les agriculteurs au Sénégal accomplissent un travail formidable pour stabiliser le prix de la nourriture."',
                "language": "Wolof",
                "language_code": "wo",
                "audio_duration": "0:55",
                "source": "RTS Senegal",
            },
            {
                "doc_id": "doc_ff_07",
                "original_text": '"Remoobe e der leydi Senegal na ngolla no feewi ngam ustagol ceede nyaamduuji e marseji di."',
                "translation": 'Traduction : "Les agriculteurs du Sénégal travaillent activement pour réduire le coût de la nourriture sur les marchés."',
                "language": "Fula",
                "language_code": "ff",
                "audio_duration": "1:10",
                "source": "Voix du Fouta",
            },
            {
                "doc_id": "doc_en_08",
                "original_text": '"Quarterly Report on Food Inflation and Agricultural Supply Chain in West Africa."',
                "translation": "Traduction : \"Rapport trimestriel sur l'inflation alimentaire et la chaîne d'approvisionnement agricole en Afrique de l'Ouest.\"",
                "language": "English",
                "language_code": "en",
                "audio_duration": "2:10",
                "source": "Rapport Economique",
            },
        ]

        for doc in default_docs:
            self.add_document(**doc)

    def search(
        self,
        query_text: str,
        top_k: int = 5,
        languages: list[str] | None = None,
        min_score: float = 0.0,
    ) -> tuple[list[dict[str, Any]], float]:
        """
        Effectue une recherche sémantique vectorielle dans le corpus FAISS.

        Args:
            query_text (str): Texte ou question de recherche.
            top_k (int): Nombre maximum de résultats à retourner.
            languages (Optional[List[str]]): Liste de codes langues à filtrer (ex: ['yo', 'wo']).
            min_score (float): Score de pertinence minimal (0.0 à 1.0).

        Returns:
            Tuple[List[Dict[str, Any]], float]: (Liste des documents pertinents, Latence en ms).
        """
        start_time = time.perf_counter()
        query_vec = self.encode(query_text)

        results: list[tuple[float, dict[str, Any]]] = []

        # Recherche avec FAISS si disponible
        if FAISS_AVAILABLE and self.index is not None and self.index.ntotal > 0:
            query_2d = np.expand_dims(query_vec, axis=0)
            scores, indices = self.index.search(
                query_2d, min(top_k * 3, len(self.documents))
            )

            for score, idx in zip(scores[0], indices[0]):
                if idx < 0 or idx >= len(self.documents):
                    continue
                doc = self.documents[idx]

                # Conversion du score produit scalaire en pourcentage de similarité cosinus [0, 1]
                similarity = float(
                    np.clip((score + 1.0) / 2.0 if score < 0 else score, 0.0, 1.0)
                )

                if similarity >= min_score:
                    results.append((similarity, doc))
        else:
            # Fallback recherche par produit scalaire Numpy
            for doc in self.documents:
                doc_vec = doc["vector"]
                sim = float(np.dot(query_vec, doc_vec))
                similarity = float(np.clip(sim, 0.0, 1.0))
                if similarity >= min_score:
                    results.append((similarity, doc))

        # Filtrage par langues si demandé
        if languages:
            norm_languages = [l.lower().strip() for l in languages]
            results = [
                (sim, doc)
                for sim, doc in results
                if doc["language_code"].lower() in norm_languages
                or doc["language"].lower() in norm_languages
            ]

        # Tri descendant par score de pertinence
        results.sort(key=lambda x: x[0], reverse=True)
        results = results[:top_k]

        # Formatage des éléments pour la réponse API
        formatted_items = []
        for sim, doc in results:
            score_percent = f"{int(round(sim * 100))}%"
            item = {
                "id": doc["id"],
                "language": doc["language"],
                "language_code": doc["language_code"],
                "match_score": score_percent,
                "original_text": doc["original_text"],
                "translation": doc["translation"],
                "audio_duration": doc["audio_duration"],
                "source": doc["source"],
                "audio_url": doc["audio_url"],
            }
            formatted_items.append(item)

        latency_ms = (time.perf_counter() - start_time) * 1000.0
        return formatted_items, latency_ms


# Instance globale singleton du service FAISS
faiss_service = FAISSService()
