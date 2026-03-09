import os
from .preprocessing import preprocess_audio
from .transcriber import transcribe_audio
from .features import extract_features
from .scoring import compute_confidence
from .s3_upload import upload_results
from datetime import datetime

def run_pipeline(audio_path: str, upload_to_s3: bool = False, bucket_name: str = None):

    if not os.path.exists(audio_path):
        raise FileNotFoundError(f"Audio file not found: {audio_path}")

    processed_audio_path = preprocess_audio(audio_path)

    transcript = transcribe_audio(processed_audio_path)

    features = extract_features(processed_audio_path, transcript)

    confidence_score = compute_confidence(features)

    result = {
        "transcript": transcript,
        "features": features,
        "confidence_score": confidence_score,
        "timestamp": datetime.utcnow().isoformat() + "Z"
    }

    if upload_to_s3 and bucket_name:
        filename = f"analysis_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}.json"
        upload_results(result, bucket_name, filename)

    return result