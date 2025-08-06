import os
import pandas as pd
from google.cloud import bigquery

# === STEP 1: Set path to your service account key ===
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "C:/Users/olagokeet/OneDrive - Sterling Bank Plc/Desktop/Python Projects/GCP KEY/fintech-etl-project-f6017a172d73.json"
# Replace the above with the actual path to your downloaded JSON key file

# === STEP 2: Set project and table references ===
project_id = "fintech-etl-project"
dataset_id = "fintech_data"
table_id = "daily_metrics"
table_ref = f"{project_id}.{dataset_id}.{table_id}"

# === STEP 3: Load your aggregated CSV file ===
df = pd.read_csv("daily_metrics.csv", parse_dates=["date"])
df["date"] = pd.to_datetime(df["date"]).dt.date

# === STEP 4: Initialize BigQuery client ===
client = bigquery.Client(project=project_id)

# === STEP 5: Define table schema and load config ===
job_config = bigquery.LoadJobConfig(
    schema=[
        bigquery.SchemaField("date", "DATE"),
        bigquery.SchemaField("country", "STRING"),
        bigquery.SchemaField("txn_count", "INTEGER"),
        bigquery.SchemaField("total_amount", "FLOAT"),
    ],
    write_disposition="WRITE_TRUNCATE",  # Overwrite table if it exists
)

# === STEP 6: Upload DataFrame to BigQuery ===
load_job = client.load_table_from_dataframe(df, table_ref, job_config=job_config)
load_job.result()  # Wait for job to complete

print(f"✅ Loaded {len(df)} rows to {table_ref}")
