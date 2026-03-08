from fastapi import FastAPI, UploadFile, File
from app.pipeline import run_pipeline
app = FastAPI()

@app.post("/analyze")

async def analyze(file: UploadFile = File(...)):

    path = f"temp_{file.filename}"

    with open(path, "wb") as f:
        f.write(await file.read())

    result = run_pipeline(path)

    return result