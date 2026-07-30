"""
Traduction du texte transcrit vers le français.

`Translator` encapsule NLLB-200 (par défaut) ou SeamlessM4T. Il gère le mapping
entre les codes de langue africains et les codes attendus par le modèle.
"""

from __future__ import annotations

from typing import Optional

from utils.base import PipelineComponent, PipelineError
from utils.config import Config


# Mapping code interne (FLEURS) -> code langue source NLLB.
NLLB_LANG_CODES = {
    "wo_sn": "wol_Latn",
    "yo_ng": "yor_Latn",
    "ha_ng": "hau_Latn",
    "ff_sn": "fuv_Latn",
    "ln_cd": "lin_Latn",
    "bm_ml": "bam_Latn",
    "sw_ke": "swh_Latn",
    "ig_ng": "ibo_Latn",
    "am_et": "amh_Ethi",
}


class Translator(PipelineComponent):
    """Traduit un texte source vers le français via NLLB-200."""

    name = "translator"

    def __init__(self, config: Optional[Config] = None) -> None:
        super().__init__(config)
        self._tokenizer = None
        self._model = None

    def setup(self) -> "Translator":
        """Charge le tokenizer et le modèle de traduction."""
        try:
            from transformers import (  # import paresseux
                AutoModelForSeq2SeqLM,
                AutoTokenizer,
            )
        except ImportError as exc:  # pragma: no cover
            raise PipelineError("`transformers` est requis pour la traduction.") from exc

        self.logger.info("Chargement du traducteur : %s", self.config.translation_model)
        self._tokenizer = AutoTokenizer.from_pretrained(self.config.translation_model)
        self._model = AutoModelForSeq2SeqLM.from_pretrained(self.config.translation_model)
        self._is_ready = True
        return self

    def run(self, text: str, source_lang: str = "wo_sn") -> str:
        """Traduit `text` de `source_lang` vers le français.

        Args:
            text: texte à traduire.
            source_lang: code interne de la langue source (ex. "wo_sn").
        """
        if not text.strip():
            return ""
        if not self._is_ready:
            self.setup()

        src_code = NLLB_LANG_CODES.get(source_lang, "eng_Latn")
        self._tokenizer.src_lang = src_code

        encoded = self._tokenizer(text, return_tensors="pt", truncation=True, max_length=512)
        target_id = self._tokenizer.convert_tokens_to_ids(self.config.target_translation_lang)
        generated = self._model.generate(
            **encoded, forced_bos_token_id=target_id, max_length=512
        )
        translation = self._tokenizer.batch_decode(generated, skip_special_tokens=True)[0]
        self.logger.info("Traduction %s -> français OK", src_code)
        return translation.strip()
