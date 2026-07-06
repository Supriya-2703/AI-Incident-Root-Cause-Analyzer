from fastapi import FastAPI, UploadFile, File
import shutil
import os

from backend.incident_analyzer import run_analysis

app = FastAPI()


@app.post("/analyze")
async def analyze(file: UploadFile = File(...)):

    temp_path = f"temp_{file.filename}"

    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    result = run_analysis(temp_path)

    os.remove(temp_path)

    return result