import os
from pydub import AudioSegment, effects

TEMP_DIR = "temp"

def preprocess_audio(audio_path: str) -> str:
    if not os.path.exists(TEMP_DIR):
        os.makedirs(TEMP_DIR)
    audio = AudioSegment.from_file(audio_path)
    audio = effects.normalize(audio)
    audio = audio.strip_silence(silence_len=500, silence_thresh=-40)
    processed_path = os.path.join(TEMP_DIR, os.path.basename(audio_path))
    audio.export(processed_path, format="wav")

    return processed_path