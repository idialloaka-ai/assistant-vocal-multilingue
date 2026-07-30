"""
Interface Streamlit d'AfriVoice AI.

Interface alternative (au frontend HTML/JS) pour tester rapidement le pipeline
en local :

    streamlit run app/src/interface.py

Elle permet d'uploader un fichier audio, lance le pipeline et affiche
transcription, langue détectée, traduction française et contexte RAG.
"""

from __future__ import annotations

import sys
from pathlib import Path

# Permet d'exécuter le fichier directement (ajoute app/ au PYTHONPATH).
sys.path.append(str(Path(__file__).resolve().parent.parent))

from utils.config import Config  # noqa: E402
from src.pipeline import AfriVoicePipeline  # noqa: E402


def _load_pipeline() -> AfriVoicePipeline:
    """Charge le pipeline une seule fois (mis en cache par Streamlit)."""
    import streamlit as st

    @st.cache_resource(show_spinner="Chargement des modèles AfriVoice…")
    def _build() -> AfriVoicePipeline:
        pipeline = AfriVoicePipeline(Config.default())
        pipeline.setup()
        return pipeline

    return _build()


def main() -> None:
    """Point d'entrée de l'interface Streamlit."""
    import streamlit as st

    st.set_page_config(page_title="AfriVoice AI", page_icon="🎙️", layout="centered")
    st.title("AfriVoice AI")
    st.caption("Assistant vocal multilingue pour les langues africaines → français")

    uploaded = st.file_uploader(
        "Déposez un enregistrement audio (wav / mp3 / m4a)",
        type=["wav", "mp3", "m4a", "ogg"],
    )

    if uploaded is not None:
        tmp = Path("/tmp") / uploaded.name
        tmp.write_bytes(uploaded.getvalue())
        st.audio(uploaded)

        if st.button("Analyser"):
            pipeline = _load_pipeline()
            with st.spinner("Traitement en cours…"):
                result = pipeline.run(str(tmp))

            st.subheader("Transcription")
            st.write(result["transcription"])
            st.subheader("Langue détectée")
            st.info(result["detected_language"])
            st.subheader("Traduction française")
            st.success(result["translation_fr"])

            if result["context"]:
                st.subheader("Contexte similaire (RAG)")
                for item in result["context"]:
                    st.write(f"- {item['text']}  _(score={item['score']:.2f})_")


if __name__ == "__main__":
    main()
