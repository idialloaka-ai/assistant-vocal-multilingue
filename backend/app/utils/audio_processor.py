"""
Utilitaire de prétraitement audio et d'extraction de caractéristiques acoustiques.

Extrait les descripteurs audio essentiels (MFCC, Spectral Centroid, Spectral Rolloff,
Zero Crossing Rate, Chroma) pour les modèles de classification de langue.
"""

import io

import numpy as np


class AudioProcessor:
    """
    Gestionnaire de prétraitement des fichiers et signaux audio.
    """

    DEFAULT_SAMPLE_RATE: int = 16000
    N_MFCC: int = 20

    @staticmethod
    def load_audio_bytes(
        audio_bytes: bytes, target_sr: int = DEFAULT_SAMPLE_RATE
    ) -> tuple[np.ndarray, int]:
        """
        Charge et rééchantillonne des octets audio bruts en tableau NumPy mono.

        Args:
            audio_bytes: Contenu binaire du fichier audio.
            target_sr: Fréquence d'échantillonnage cible (par défaut 16000 Hz).

        Returns:
            Tuple contenant le signal audio NumPy (1D float32) et la fréquence d'échantillonnage.
        """
        try:
            import librosa
            import soundfile as sf

            # Décodage du buffer binaire via soundfile ou librosa
            audio_io = io.BytesIO(audio_bytes)
            y, sr = sf.read(audio_io, dtype="float32")

            # Conversion stéréo vers mono si nécessaire
            if y.ndim > 1:
                y = np.mean(y, axis=1)

            # Rééchantillonnage si la fréquence diffère du target_sr
            if sr != target_sr:
                y = librosa.resample(y, orig_sr=sr, target_sr=target_sr)
                sr = target_sr

            return y, sr

        except Exception as err:
            # Fallback en cas d'erreur de décodage audio : génération d'un signal fictif pour secours
            raise ValueError(
                f"Impossible de décoder le fichier audio : {err!s}"
            ) from err

    @classmethod
    def extract_features(
        cls, signal: np.ndarray, sr: int = DEFAULT_SAMPLE_RATE
    ) -> np.ndarray:
        """
        Extrait un vecteur de caractéristiques acoustiques concaténées.

        Caractéristiques extraites :
        - MFCC (20 moyennes + 20 écarts-types) = 40
        - Spectral Centroid (moyenne + écart-type) = 2
        - Spectral Rolloff (moyenne + écart-type) = 2
        - Zero Crossing Rate (moyenne + écart-type) = 2
        - Chroma STFT (12 moyennes + 12 écarts-types) = 24

        Args:
            signal: Signal audio 1D en valeur flottante.
            sr: Fréquence d'échantillonnage du signal.

        Returns:
            Vecteur 1D NumPy contenant les caractéristiques extraites.
        """
        try:
            import librosa

            # 1. Calcul des MFCCs
            mfcc = librosa.feature.mfcc(y=signal, sr=sr, n_mfcc=cls.N_MFCC)
            mfcc_mean = np.mean(mfcc, axis=1)
            mfcc_std = np.std(mfcc, axis=1)

            # 2. Spectral Centroid
            centroid = librosa.feature.spectral_centroid(y=signal, sr=sr)
            centroid_mean = np.mean(centroid)
            centroid_std = np.std(centroid)

            # 3. Spectral Rolloff
            rolloff = librosa.feature.spectral_rolloff(y=signal, sr=sr)
            rolloff_mean = np.mean(rolloff)
            rolloff_std = np.std(rolloff)

            # 4. Zero Crossing Rate
            zcr = librosa.feature.zero_crossing_rate(y=signal)
            zcr_mean = np.mean(zcr)
            zcr_std = np.std(zcr)

            # 5. Chroma STFT
            chroma = librosa.feature.chroma_stft(y=signal, sr=sr)
            chroma_mean = np.mean(chroma, axis=1)
            chroma_std = np.std(chroma, axis=1)

            # Concaténation de l'ensemble des descripteurs
            features = np.hstack(
                [
                    mfcc_mean,
                    mfcc_std,
                    centroid_mean,
                    centroid_std,
                    rolloff_mean,
                    rolloff_std,
                    zcr_mean,
                    zcr_std,
                    chroma_mean,
                    chroma_std,
                ]
            )

            return features.astype(np.float32)

        except Exception as err:
            raise RuntimeError(
                f"Erreur lors de l'extraction des caractéristiques : {err!s}"
            ) from err

    @staticmethod
    def get_duration(signal: np.ndarray, sr: int = DEFAULT_SAMPLE_RATE) -> float:
        """
        Calcule la durée totale en secondes du signal audio.
        """
        if sr <= 0:
            return 0.0
        return round(float(len(signal) / sr), 2)
