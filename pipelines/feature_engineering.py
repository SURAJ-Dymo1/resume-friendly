import pandas as pd
import numpy as np

import os

INPUT_PATH = "data/processed/transactions_clean.csv"
FEATURE_STORE_PATH = "feature_store/features_v1.csv"

os.makedirs("feature_store", exist_ok=True)

def create_features(df: pd.DataFrame) -> pd.DataFrame:
    df["transaction_hour"] = pd.to_datetime(df["transaction_time"]).dt.hour
    df["is_high_amount"] = (df["transaction_amount"] > 5000).astype(int)
    df["amount_log"] = df["transaction_amount"].apply(lambda x: 0 if x <= 0 else round(np.log(x), 4))
    return df

def main():
    df = pd.read_csv(INPUT_PATH)
    feature_df = create_features(df)
    feature_df.to_csv(FEATURE_STORE_PATH, index=False)
    print(f"✅ Features saved to {FEATURE_STORE_PATH}")

if __name__ == "__main__":
    main()
