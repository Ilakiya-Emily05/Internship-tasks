import librosa
import numpy as np

def extract_features(file):

    y, sr = librosa.load(file)

    # Pitch
    pitches, _ = librosa.piptrack(y=y, sr=sr)
    pitch_mean = np.mean(pitches)

    # Energy
    energy = np.mean(librosa.feature.rms(y=y))

    # Pause detection
    silence = librosa.effects.split(y, top_db=30)
    pause_count = len(silence)

    return {
        "pitch": float(pitch_mean),
        "energy": float(energy),
        "pauses": pause_count
    }