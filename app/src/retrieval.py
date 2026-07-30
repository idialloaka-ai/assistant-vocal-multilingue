"""
Recherche intelligente (RAG) avec FAISS.

`VectorRetriever` construit une base vectorielle à partir d'embeddings de phrases
(Sentence Transformers) et permet de retrouver les expressions / traductions
les plus proches d'une requête.
"""

from __future__ import annotations

from pathlib import Path
from typing import List, Optional, Tuple

import numpy as np

from utils.base import PipelineComponent, PipelineError
from utils.config import Config


class VectorRetriever(PipelineComponent):
    """Index FAISS + embeddings multilingues pour la recherche sémantique."""

    name = "retrieval"

    def __init__(self, config: Optional[Config] = None) -> None:
        super().__init__(config)
        self._encoder = None
        self._index = None
        self._documents: List[str] = []

    def setup(self) -> "VectorRetriever":
        """Charge le modèle d'embedding."""
        try:
            from sentence_transformers import SentenceTransformer  # import paresseux
        except ImportError as exc:  # pragma: no cover
            raise PipelineError(
                "`sentence-transformers` est requis pour le retrieval."
            ) from exc

        self.logger.info("Chargement de l'encodeur : %s", self.config.embedding_model)
        self._encoder = SentenceTransformer(self.config.embedding_model)
        self._is_ready = True
        return self

    def build_index(self, documents: List[str]) -> "VectorRetriever":
        """Construit l'index FAISS à partir d'une liste de documents."""
        try:
            import faiss  # type: ignore
        except ImportError as exc:  # pragma: no cover
            raise PipelineError("`faiss-cpu` est requis pour l'index vectoriel.") from exc

        if not self._is_ready:
            self.setup()

        self._documents = list(documents)
        embeddings = self._encode(self._documents)
        dim = embeddings.shape[1]
        self._index = faiss.IndexFlatIP(dim)  # produit scalaire = similarité cosinus (vecteurs normés)
        faiss.normalize_L2(embeddings)
        self._index.add(embeddings)
        self.logger.info("Index FAISS construit : %d documents (dim=%d)", len(documents), dim)
        return self

    def run(self, query: str, top_k: int = 3) -> List[Tuple[str, float]]:
        """Retourne les `top_k` documents les plus proches de la requête."""
        if self._index is None:
            raise PipelineError("Index non construit : appelez build_index() d'abord.")

        import faiss  # type: ignore

        q = self._encode([query])
        faiss.normalize_L2(q)
        scores, idx = self._index.search(q, top_k)
        results = [
            (self._documents[i], float(s))
            for s, i in zip(scores[0], idx[0])
            if 0 <= i < len(self._documents)
        ]
        return results

    def save(self, path: Optional[str | Path] = None) -> Path:
        """Persiste l'index FAISS sur disque."""
        import faiss  # type: ignore

        path = Path(path or self.config.models_dir / "faiss.index")
        faiss.write_index(self._index, str(path))
        self.logger.info("Index FAISS sauvegardé : %s", path)
        return path

    def _encode(self, texts: List[str]) -> np.ndarray:
        """Encode une liste de textes en embeddings float32."""
        return np.asarray(self._encoder.encode(texts), dtype=np.float32)
