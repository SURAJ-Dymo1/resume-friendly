from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import numpy as np
import subprocess

from api.schemas import PredictionRequest, PredictionResponse
from api.model_loader import ModelService
import os
import sys
BASE_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..")
)
app = FastAPI(title="Fraud Detection API")

# ✅ CORS MUST COME FIRST (before routes)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # later can restrict
    allow_credentials=True,
    allow_methods=["*"],  # includes OPTIONS
    allow_headers=["*"],
)

@app.on_event("startup")
def startup_event():
    ModelService.load_model()

@app.post("/predict", response_model=PredictionResponse)
def predict(request: PredictionRequest):
    features = np.array([[
        request.transaction_amount,
        np.log(request.transaction_amount),
        request.transaction_hour,
        int(request.transaction_amount > 5000)
    ]])

    pred, proba = ModelService.predict(features)

    return PredictionResponse(
        is_fraud=int(pred[0]),
        confidence=round(float(max(proba[0])), 4)
    )

@app.post("/train")
def retrain_model():
    try:
        subprocess.run(
            [
                sys.executable,
                os.path.join(BASE_DIR, "pipelines", "training.py")
            ],
            check=True,
            cwd=BASE_DIR
        )

        ModelService.load_model()
        return {"message": "Model retrained successfully"}

    except subprocess.CalledProcessError as e:
        raise HTTPException(
            status_code=500,
            detail=f"Training failed: {str(e)}"
        )
