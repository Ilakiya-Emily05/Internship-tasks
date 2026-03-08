from app.transcriber import transcribe
from app.features import extract_features
from app.scoring import compute_score
from app.s3_upload import upload_results

def run_pipeline(audio):

    transcript = transcribe(audio)

    features = extract_features(audio)

    score = compute_score(features)

    result = {
        "transcript": transcript,
        "features": features,
        "confidence_score": score
    }

    #upload_results(result, "speech-confidence-bucket", "analysis_result.json")

    return result