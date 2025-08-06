import pandas as pd
from datetime import datetime

# Load transactions
df = pd.read_csv("transactions.csv")

# Convert timestamp to datetime and extract date
df["timestamp"] = pd.to_datetime(df["timestamp"])
df["date"] = df["timestamp"].dt.date

# Aggregate by date and country
agg = df.groupby(["date", "country"]).agg(
    txn_count=("transaction_id", "count"),
    total_amount=("amount", "sum")
).reset_index()

# Preview result
print("Aggregated Data:")
print(agg)

# Save to CSV (mocking BigQuery step)
agg.to_csv("daily_metrics.csv", index=False)
print("\nSaved daily_metrics.csv")
