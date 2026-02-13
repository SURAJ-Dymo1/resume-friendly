import joblib
import os

# Go up THREE levels to reach project root
BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

MODEL_PATH = os.path.join(BASE_DIR, "models", "model.pkl")

class ModelService:
    model = None

    @classmethod
    def load_model(cls):
        print("Loading model from:", MODEL_PATH)  # debug-safe
        if not os.path.exists(MODEL_PATH):
            raise FileNotFoundError(f"Model not found at {MODEL_PATH}")
        cls.model = joblib.load(MODEL_PATH)

    @classmethod
    def predict(cls, features):
        return cls.model.predict(features), cls.model.predict_proba(features)
