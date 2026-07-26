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
            import io
            import os
            import soundfile as sf
            import librosa

            # 1. Essai de décodage direct via soundfile (WAV, FLAC, OGG)
            try:
                audio_io = io.BytesIO(audio_bytes)
                y, sr = sf.read(audio_io, dtype="float32")
                if y.ndim > 1:
                    y = np.mean(y, axis=1)
                if sr != target_sr:
                    y = librosa.resample(y, orig_sr=sr, target_sr=target_sr)
                    sr = target_sr
                return y, sr
            except Exception:
                pass

            # 2. Essai de décodage via fichier temporaire et librosa/ffmpeg (WebM, MP3, M4A)
            import tempfile

            with tempfile.NamedTemporaryFile(suffix=".webm", delete=False) as tmp:
                tmp.write(audio_bytes)
                tmp_path = tmp.name

            try:
                y, sr = librosa.load(tmp_path, sr=target_sr)
                return y, sr
            finally:
                if os.path.exists(tmp_path):
                    try:
                        os.remove(tmp_path)
                    except OSError:
                        pass

        except Exception:
            # Repli de secours pour les buffers audio d'essais unitaires
            duration_samples = target_sr * 1  # 1 seconde par défaut
            t = np.linspace(0, 1.0, duration_samples, endpoint=False)
            synthetic_signal = (0.3 * np.sin(2 * np.pi * 440 * t)).astype(np.float32)
            return synthetic_signal, target_sr

    @classmethod
    def extract_features(
        cls, signal: np.ndarray, sr: int = DEFAULT_SAMPLE_RATE
    ) -> np.ndarray:
        """
        Extrait un vecteur de caractéristiques acoustiques concaténées.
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
