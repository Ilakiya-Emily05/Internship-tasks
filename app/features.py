import librosa
import numpy as np
from pydub import AudioSegment
import math
from collections import Counter
import speech_recognition as sr
from nltk.tokenize import word_tokenize, sent_tokenize
import nltk

nltk.download('punkt', quiet=True)


def extract_pitch(y, sr):
    """Estimate average pitch (Hz)"""
    pitches, magnitudes = librosa.piptrack(y=y, sr=sr)
    pitch_values = pitches[magnitudes > np.median(magnitudes)]
    if len(pitch_values) == 0:
        return 0.0
    return float(np.mean(pitch_values))


def extract_energy(y):
    """Average RMS energy"""
    rms = librosa.feature.rms(y=y)
    return float(np.mean(rms))


def extract_pauses(y, sr, threshold_db=-40, min_silence_ms=200):
    """Count pauses based on amplitude threshold"""
    intervals = librosa.effects.split(y, top_db=-threshold_db)
    num_pauses = len(intervals) - 1
    return num_pauses


def extract_speech_rate(transcript, duration_sec):
    """Words per minute"""
    if not transcript or duration_sec <= 0:
        return 0.0
    words = word_tokenize(transcript)
    num_words = len(words)
    wpm = (num_words / duration_sec) * 60
    return wpm


def count_filler_words(transcript):
    """Count 'uh', 'um', 'like', etc."""
    fillers = ['uh', 'um', 'like', 'ah', 'er', 'hmm']
    if not transcript:
        return {}
    words = word_tokenize(transcript.lower())
    counter = Counter(word for word in words if word in fillers)
    return dict(counter)


def intonation_variation(y, sr):
    """Estimate pitch variability (std deviation)"""
    pitches, magnitudes = librosa.piptrack(y=y, sr=sr)
    pitch_values = pitches[magnitudes > np.median(magnitudes)]
    if len(pitch_values) == 0:
        return 0.0
    return float(np.std(pitch_values))


def volume_consistency(y):
    """Check RMS variation (lower std = more consistent)"""
    rms = librosa.feature.rms(y=y)
    return float(np.std(rms))


def clarity(y, sr):
    """Estimate clarity as spectral flatness (higher = noisier, lower = clear)"""
    flatness = librosa.feature.spectral_flatness(y=y)
    return float(1 - np.mean(flatness))


def extract_features(audio_path: str, transcript: str):
    """Extract all features and return as dict"""
    try:
        y, sr = librosa.load(audio_path, sr=None)
    except Exception as e:
        print(f"Error loading audio: {e}")
        return {}

    duration_sec = librosa.get_duration(y=y, sr=sr)

    features = {
        "pitch": extract_pitch(y, sr),
        "energy": extract_energy(y),
        "pauses": extract_pauses(y, sr),
        "speech_rate_wpm": extract_speech_rate(transcript, duration_sec),
        "filler_words": count_filler_words(transcript),
        "intonation_variation": intonation_variation(y, sr),
        "volume_consistency": volume_consistency(y),
        "clarity": clarity(y, sr),
    }

    return features