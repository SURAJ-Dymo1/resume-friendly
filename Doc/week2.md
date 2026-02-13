Love it. 💪
Week 1 done means your **foundation is solid** — now we move into **real MLOps territory**.

---

# 🚀 Week 2: Feature Store + Model Training

This week is where your project starts looking **interview-ready**.

## 🎯 Week 2 Goals

By the end of Week 2, you will have:

✅ A **feature store** (offline, versioned)
✅ Clean **feature engineering pipeline**
✅ Reproducible **model training**
✅ Model + metrics saved as artifacts
✅ Clear separation of *data*, *features*, *training*

---

## 🧠 Important Concept (Interview Gold)

> **Feature Store** = a centralized place to store **clean, reusable, versioned features** for training & inference.

We’ll build:

* **Offline feature store** → CSV / Parquet (simple & realistic)
* (Online store comes later in advanced projects)

---

## 📁 Updated Project Structure (Week 2)

```
resume-friendly/
│
├── data/
│   ├── raw/
│   │   └── transactions.csv
│   ├── processed/
│   │   └── transactions_clean.csv
│
├── feature_store/
│   ├── features_v1.csv
│
├── pipelines/
│   ├── ingestion.py
│   ├── validation.py
│   ├── feature_engineering.py   👈 NEW
│   ├── training.py              👈 NEW
│
├── models/
│   ├── model.pkl
│   ├── metrics.json
│
├── requirements.txt
```

---

# 🟢 STEP 1: Feature Engineering Pipeline

### `pipelines/feature_engineering.py`

```python
import pandas as pd
import os

INPUT_PATH = "data/processed/transactions_clean.csv"
FEATURE_STORE_PATH = "feature_store/features_v1.csv"

os.makedirs("feature_store", exist_ok=True)

def create_features(df: pd.DataFrame) -> pd.DataFrame:
    df["transaction_hour"] = pd.to_datetime(df["timestamp"]).dt.hour
    df["is_high_amount"] = (df["amount"] > 5000).astype(int)
    df["amount_log"] = df["amount"].apply(lambda x: 0 if x <= 0 else round(pd.np.log(x), 4))
    return df

def main():
    df = pd.read_csv(INPUT_PATH)
    feature_df = create_features(df)
    feature_df.to_csv(FEATURE_STORE_PATH, index=False)
    print(f"✅ Features saved to {FEATURE_STORE_PATH}")

if __name__ == "__main__":
    main()
```

▶ Run:

```bash
python pipelines/feature_engineering.py
```

---

## 🧠 Interview Tip

> “We store **engineered features** separately so training and inference always use the **same transformations**.”

---

# 🟢 STEP 2: Model Training Pipeline

We’ll use **RandomForest** (good baseline, interview friendly).

### `pipelines/training.py`

```python
import pandas as pd
import joblib
import json
import os
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score

FEATURE_PATH = "feature_store/features_v1.csv"
MODEL_PATH = "models/model.pkl"
METRICS_PATH = "models/metrics.json"

os.makedirs("models", exist_ok=True)

def main():
    df = pd.read_csv(FEATURE_PATH)

    X = df[[
        "amount",
        "amount_log",
        "transaction_hour",
        "is_high_amount"
    ]]
    y = df["is_fraud"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = RandomForestClassifier(
        n_estimators=100,
        max_depth=8,
        random_state=42
    )

    model.fit(X_train, y_train)

    preds = model.predict(X_test)

    metrics = {
        "accuracy": round(accuracy_score(y_test, preds), 4),
        "f1_score": round(f1_score(y_test, preds), 4)
    }

    joblib.dump(model, MODEL_PATH)

    with open(METRICS_PATH, "w") as f:
        json.dump(metrics, f, indent=4)

    print("✅ Model trained")
    print("📊 Metrics:", metrics)

if __name__ == "__main__":
    main()
```

▶ Run:

```bash
python pipelines/training.py
```

---

# 🟢 STEP 3: Validate Outputs

Check:

```bash
ls feature_store/
ls models/
cat models/metrics.json
```

You should see:

```
features_v1.csv
model.pkl
metrics.json
```

🎉 Congrats — you now have a **real ML training pipeline**.

---

## 🧠 What You Can Say in Interviews (Very Important)

> “I built an offline feature store to decouple feature engineering from training.
> Feature pipelines are versioned, and training consumes features instead of raw data.”

That sentence alone = 🔥

---

## 🧪 Mini Assignment (Do This)

Before moving to Week 3:

1. Add **1 new feature** (e.g. `is_night_transaction`)
2. Create `features_v2.csv`
3. Retrain model using v2
4. Compare metrics

This shows **feature experimentation**, a key MLOps skill.

---

## 🔜 Week 3 Preview (Things Get Serious)

Next week we’ll add:

* ✅ **FastAPI inference service**
* ✅ **Model loading + prediction**
* ✅ **Training trigger API**
* ✅ **Input validation with Pydantic**
* ✅ **Dockerize the ML service**

Say the word:

> **“Move to Week 3”**

and we’ll build a production-grade ML API 🚀
