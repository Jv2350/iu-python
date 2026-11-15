# Generate 50 fake login records

from faker import Faker
import pandas as pd
import random

fake = Faker()

records = []

# Generate 50 records
for i in range(50):

    record = {
        "time": fake.date_time_this_month(),
        "username": fake.user_name(),
        "ip": fake.ipv4(),
        "status": random.choice(["SUCCESS", "FAILED"]),
    }

    records.append(record)


# Convert records into DataFrame
df = pd.DataFrame(records)


# Save to CSV
df.to_csv("logins.csv", index=False)

print("CSV file created successfully.")


# Display first 10 records
print("\nFirst 10 Login Records:")

print(df.head(10))
