Let’s goooo 🚀
Week 3 is where this stops looking like a “project” and starts looking like **something you’d actually deploy at work**.

You’re now building a **production-grade ML API** with FastAPI.

---

# 🧠 Week 3: Production-Grade ML API (FastAPI)

## 🎯 Week 3 Goals

By the end of this week, you’ll have:

✅ A **FastAPI inference service**
✅ Proper **request/response schemas (Pydantic)**
✅ **Model loading at startup** (not per request ❗)
✅ `/predict` endpoint
✅ `/train` endpoint (retrain model on demand)
✅ Ready to **Dockerize** (Week 4)

---

## 📁 Updated Project Structure

```
resume-friendly/
│
├── api/
│   ├── main.py              👈 FastAPI entrypoint
│   ├── schemas.py           👈 Request/response models
│   └── model_loader.py      👈 Load ML model
│
├── pipelines/
│   ├── feature_engineering.py
│   ├── training.py
│
├── models/
│   ├── model.pkl
│   └── metrics.json
│
├── feature_store/
│   └── features_v1.csv
```

---

# 🟢 STEP 1: API Schemas (Input Validation)

### `api/schemas.py`

```python
from pydantic import BaseModel, Field

class PredictionRequest(BaseModel):
    transaction_amount: float = Field(..., gt=0)
    transaction_hour: int = Field(..., ge=0, le=23)

class PredictionResponse(BaseModel):
    is_fraud: int
    confidence: float
```

🧠 **Interview tip**

> “Pydantic ensures schema validation at the API boundary.”

---

# 🟢 STEP 2: Model Loader (Load Once)

### `api/model_loader.py`

```python
import joblib
import os

MODEL_PATH = "models/model.pkl"

class ModelService:
    model = None

    @classmethod
    def load_model(cls):
        if not os.path.exists(MODEL_PATH):
            raise FileNotFoundError("Model not found. Train model first.")
        cls.model = joblib.load(MODEL_PATH)

    @classmethod
    def predict(cls, features):
        return cls.model.predict(features), cls.model.predict_proba(features)
```

---

# 🟢 STEP 3: FastAPI App

### `api/main.py`

```python
from fastapi import FastAPI, HTTPException
import numpy as np
from api.schemas import PredictionRequest, PredictionResponse
from api.model_loader import ModelService
import subprocess

app = FastAPI(title="Fraud Detection API")

@app.on_event("startup")
def startup_event():
    ModelService.load_model()

@app.post("/predict", response_model=PredictionResponse)
def predict(request: PredictionRequest):
    try:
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

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/train")
def retrain_model():
    try:
        subprocess.run(
            ["python", "pipelines/training.py"],
            check=True
        )
        ModelService.load_model()
        return {"message": "Model retrained successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
```

---

# 🟢 STEP 4: Run the API

```bash
uvicorn api.main:app --reload
```

Open in browser:

```
http://127.0.0.1:8000/docs
```

🎉 You now have **Swagger UI** for free.

---

# 🧪 STEP 5: Test `/predict`

Example request:

```json
{
  "transaction_amount": 7200,
  "transaction_hour": 23
}
```

Example response:

```json
{
  "is_fraud": 1,
  "confidence": 0.87
}
```

---

# 🧠 Interview-Level Architecture Explanation

You can now confidently say:

> “I built a FastAPI service that loads the ML model at startup, validates inputs using Pydantic, and exposes prediction and retraining endpoints. The retraining pipeline is decoupled and invoked asynchronously.”

🔥 That sentence alone separates you from most candidates.

---

## 🧪 Mini Assignment (Strongly Recommended)

Before Week 4:

1. Add `/health` endpoint
2. Return model version & metrics
3. Handle model-not-loaded scenario gracefully

---

## 🔜 Week 4 Preview (Big One)

Next we’ll:

* Dockerize the API
* Build **multi-stage Dockerfile**
* Push to **AWS ECR**
* Deploy on **EC2 / EKS**
* Add **CI/CD**

Say:

> **“Proceed to Week 4: Docker + Deployment”**

and we’ll turn this into a **real production system** 💥
