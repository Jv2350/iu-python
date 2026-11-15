# Count successful and failed login attempts

import pandas as pd

# Read CSV file
df = pd.read_csv("logins.csv")

print("Login Records:")

print(df.head())


# Count login statuses
status_count = df["status"].value_counts()


print("\nLogin Status Summary")

print("----------------------")

print("Successful Logins:", status_count.get("SUCCESS", 0))

print("Failed Logins:", status_count.get("FAILED", 0))


# Display total login attempts
print("\nTotal Login Attempts:", len(df))
