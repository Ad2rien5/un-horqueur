import librosa
import numpy as np


def load_audio(filename, sample_rate=22050):
    """
    Load an audio file and convert it to mono.
    """

    audio, sr = librosa.load(
        filename,
        sr=sample_rate,
        mono=True
    )

    if len(audio) == 0:
        raise ValueError("The audio file is empty.")

    # Normalize audio
    peak = np.max(np.abs(audio))

    if peak > 0:
        audio = audio / peak

    return audio, sr