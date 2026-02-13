import pandas as pd
import random
from datetime import datetime, timedelta

random.seed(42)

NUM_RECORDS = 120

users = [f"user_{i}" for i in range(1, 21)]
locations = ["Mumbai", "Delhi", "Bangalore", "Pune", "Hyderabad"]
devices = ["mobile", "web"]
categories = ["shopping", "food", "travel", "electronics"]

start_time = datetime.now() - timedelta(days=30)

data = []

for _ in range(NUM_RECORDS):
    user_id = random.choice(users)
    amount = round(random.uniform(50, 5000), 2)
    location = random.choice(locations)
    device = random.choice(devices)
    category = random.choice(categories)
    time = start_time + timedelta(
        minutes=random.randint(0, 60 * 24 * 30)
    )

    # simple fraud logic (for realism)
    is_fraud = 1 if amount > 3000 and device == "web" else 0

    data.append({
        "user_id": user_id,
        "transaction_amount": amount,
        "transaction_time": time.isoformat(),
        "location": location,
        "device_type": device,
        "merchant_category": category,
        "is_fraud": is_fraud
    })

df = pd.DataFrame(data)
df.to_csv("sample_data/transactions.csv", index=False)

print("transactions.csv generated with", len(df), "records")
