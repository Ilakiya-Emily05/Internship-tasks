import whisper
MODEL = whisper.load_model("base")  

def transcribe_audio(audio_path: str) -> str:
    """
    Transcribes audio file using Whisper model.
    Returns transcript string.
    """
    result = MODEL.transcribe(audio_path)
    return result["text"].strip()