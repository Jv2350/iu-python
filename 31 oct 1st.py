from faker import Faker
import pandas as pd
import random

fake = Faker()

records = []

for _ in range(50):
    records.append({
        "time": fake.date_time_this_month(),
        "username": fake.user_name(),
        "ip": fake.ipv4(),
        "status": random.choice(["success", "failed"]),
    })
df = pd.DataFrame(records)
df.to_csv("user_activity.csv", index=False)

df = pd.read_csv("user_activity.csv")
print(df.head(10))