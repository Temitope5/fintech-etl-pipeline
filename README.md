# Real-Time Transaction Pipeline (Simulation)

This project simulates a real-time data pipeline for a fintech company. It ingests, transforms, and loads transaction data using Python, mimicking a full data engineering workflow.

## 📌 Features

- Synthetic transaction data generation (CSV-based stream simulation)
- Batch ETL to compute daily metrics
- Load aggregated data into Google BigQuery
- Modular, job-relevant, and cloud-ready

## 🧰 Tech Stack

- Python
- Faker (for realistic names)
- Pandas
- Google BigQuery (via sandbox)
- CSV (simulated raw logs)

## 🔄 Pipeline Overview

[Python Generator]
↓
transactions.csv (raw)
↓
[ETL Script (Pandas)]
↓
daily_metrics.csv (aggregated)
↓
BigQuery (daily_metrics table)

shell
Copy
Edit
