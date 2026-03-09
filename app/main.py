from fastapi import FastAPI, File, UploadFile
from app.pipeline import run_pipeline
from app.utils import ensure_dir
import os

app = FastAPI(title="Speech Confidence Analyzer v2")

ensure_dir("temp")
ensure_dir("reports")

@app.post("/analyze")
async def analyze(file: UploadFile = File(...)):
    """
    Upload an audio file and return confidence analysis.
    """
    temp_path = os.path.join("temp", file.filename)
    with open(temp_path, "wb") as f:
        f.write(await file.read())

    result = run_pipeline(temp_path)

    return result