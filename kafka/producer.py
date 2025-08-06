import csv
import random
import time
import uuid
from datetime import datetime
# Ensure the Faker library is installed before running this script
from faker import Faker

fake = Faker()

# Config
NUM_USERS = 10
TRANSACTION_TYPES = ['purchase', 'refund', 'transfer', 'withdrawal']
COUNTRIES = ['NG', 'GH', 'KE', 'ZA']

# File paths
TRANSACTION_LOG = 'transactions.csv'
USER_FILE = 'users.csv'

# Step 1: Generate users only once
users = [{"user_id": f"user_{i}", "user_name": fake.name()} for i in range(NUM_USERS)]

# Save users to users.csv (if not already exists)
try:
    with open(USER_FILE, mode='x', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['user_id', 'user_name'])
        for user in users:
            writer.writerow([user["user_id"], user["user_name"]])
except FileExistsError:
    pass  # Don't overwrite existing user file

# Step 2: Prepare transactions.csv
try:
    with open(TRANSACTION_LOG, mode='x', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([
            'transaction_id',
            'user_id',
            'amount',
            'transaction_type',
            'country',
            'timestamp'
        ])
except FileExistsError:
    pass  # Already exists

# Step 3: Generate and append transactions
while True:
    user = random.choice(users)
    txn = [
        str(uuid.uuid4()),              # transaction_id
        user['user_id'],                # user_id (not name!)
        round(random.uniform(5, 500), 2),
        random.choice(TRANSACTION_TYPES),
        random.choice(COUNTRIES),
        datetime.utcnow().isoformat()
    ]

    with open(TRANSACTION_LOG, mode='a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(txn)

    print(f"Logged transaction: {txn}")
    time.sleep(1)  # Simulate 1 transaction per second
