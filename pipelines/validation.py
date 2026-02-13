import pandas as pd
from pathlib import Path

RAW_DATA_PATH = Path("data/raw/transactions.csv")
VALIDATED_DATA_PATH = Path("data/processed/transactions_clean.csv")

REQUIRED_COLUMNS = [
    "user_id",
    "transaction_amount",
    "transaction_time",
    "location",
    "is_fraud"
]

def validate_schema(df: pd.DataFrame):
    missing_cols = set(REQUIRED_COLUMNS) - set(df.columns)
    if missing_cols:
        raise ValueError(f"Missing columns: {missing_cols}")

def validate_data():
    df = pd.read_csv(RAW_DATA_PATH)
    validate_schema(df)
    VALIDATED_DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(VALIDATED_DATA_PATH, index=False)

if __name__ == "__main__":
    validate_data()
