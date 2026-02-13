import pandas as pd
from pathlib import Path

RAW_DATA_PATH = Path("data/raw/transactions.csv")

def ingest_data(source_path: str) -> pd.DataFrame:
    df = pd.read_csv(source_path)
    RAW_DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(RAW_DATA_PATH, index=False)
    return df

if __name__ == "__main__":
    ingest_data("sample_data/transactions.csv")
