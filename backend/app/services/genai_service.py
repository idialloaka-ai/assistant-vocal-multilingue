"""
Service d'intégration GenAI ChatGPT (OpenAI API) pour la traduction, le post-traitement et l'identification de langue.
"""

import json
from typing import Any

try:
    from backend.app.core.config import settings
    from backend.app.core.logging import logger
except ImportError:
    from app.core.config import settings
    from app.core.logging import logger


class GenAIService:
    """
    Service d'interaction avec l'API ChatGPT / OpenAI Cloud.
    """

    def __init__(self) -> None:
        self.api_key = settings.OPENAI_API_KEY

    def is_available(self) -> bool:
        """
        Vérifie si une clé API OpenAI valide est configurée dans le fichier .env.
        """
        return bool(self.api_key and len(self.api_key.strip()) > 10)

    def process_multilingual_transcript(
        self,
        transcript_text: str,
        detected_language: str = "Wolof",
        audio_filename: str | None = None,
    ) -> dict[str, Any]:
        """
        Utilise ChatGPT (GPT-4o / GPT-4o-mini) pour nettoyer la transcription ASR,
        confirmer la langue et traduire le texte en français fluide.
        """
        if not self.is_available():
            logger.info(
                "Clé OPENAI_API_KEY non configurée. Traitement GenAI local conservé."
            )
            return {
                "corrected_text": transcript_text,
                "translation_fr": f"Traduction automatique : '{transcript_text}'",
                "confirmed_language": detected_language,
                "engine": "Kasa Local Engine",
            }

        try:
            import httpx

            prompt = f"""Tu es un expert linguiste spécialisé dans les langues subsahariennes (Wolof, Peul/Fula, Yoruba, Hausa) et le Français.
Voici une transcription ASR brute brute reçue (Fichier: {audio_filename or 'enregistrement.wav'}) :
"{transcript_text}"

Identifie la langue réelle, corrige les éventuelles hallucinations phonétiques et traduis précisément en Français.
Réponds exclusivement sous forme d'objet JSON valide avec les clés suivantes :
- "corrected_text": la transcription propre et fidèle dans la langue d'origine (ex: Wolof/Peul/Yoruba/Hausa/Français)
- "translation_fr": la traduction complète et fluide en Français
- "confirmed_language": le nom complet de la langue (ex: Wolof, Fula, Yoruba, Hausa, Français)
"""

            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            }

            payload = {
                "model": "gpt-4o-mini",
                "messages": [
                    {
                        "role": "system",
                        "content": "Tu es un assistant IA linguistique spécialisé dans la traduction des langues africaines.",
                    },
                    {"role": "user", "content": prompt},
                ],
                "temperature": 0.2,
                "response_format": {"type": "json_object"},
            }

            response = httpx.post(
                "https://api.openai.com/v1/chat/completions",
                headers=headers,
                json=payload,
                timeout=15.0,
            )

            if response.status_code == 200:
                data = response.json()
                content_str = data["choices"][0]["message"]["content"]
                parsed = json.loads(content_str)
                logger.info(
                    "Réponse ChatGPT API obtenue avec succès : %s",
                    parsed.get("confirmed_language"),
                )
                return {
                    "corrected_text": parsed.get("corrected_text", transcript_text),
                    "translation_fr": parsed.get("translation_fr", transcript_text),
                    "confirmed_language": parsed.get(
                        "confirmed_language", detected_language
                    ),
                    "engine": "ChatGPT API (GPT-4o-mini)",
                }
            else:
                logger.warning(
                    "Erreur API ChatGPT (HTTP %d) : %s",
                    response.status_code,
                    response.text,
                )

        except Exception as err:
            logger.error("Exception lors de l'appel de l'API ChatGPT : %s", err)

        return {
            "corrected_text": transcript_text,
            "translation_fr": f"Traduction automatique : '{transcript_text}'",
            "confirmed_language": detected_language,
            "engine": "Kasa Engine Fallback",
        }


# Instance singleton globale
genai_service = GenAIService()
