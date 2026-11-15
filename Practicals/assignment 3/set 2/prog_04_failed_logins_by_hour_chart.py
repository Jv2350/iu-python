# Analyze failed logins by hour

import pandas as pd
import matplotlib.pyplot as plt

# Read CSV file
df = pd.read_csv("logins.csv")


# Convert time column to datetime
df["time"] = pd.to_datetime(df["time"])


# Filter failed logins
failed = df[df["status"] == "FAILED"].copy()


# Extract hour from timestamp
failed["hour"] = failed["time"].dt.hour


# Count failed logins per hour
hourly_count = failed.groupby("hour").size().reindex(range(24), fill_value=0)


# Find hour with maximum failed logins
max_hour = hourly_count.idxmax()

max_count = hourly_count.max()


# Display results
print("\nFailed Login Attempts Per Hour")

print(hourly_count)

print("\nHour with Maximum Failed Logins:", max_hour)

print("Number of Failed Logins:", max_count)


# Plot line chart
plt.figure(figsize=(10, 5))

plt.plot(hourly_count.index, hourly_count.values, marker="o")

plt.title("Failed Login Attempts Per Hour")

plt.xlabel("Hour of the Day")

plt.ylabel("Number of Failed Logins")

plt.xticks(range(24))

plt.grid(True, linestyle="--", alpha=0.5)

plt.tight_layout()


# Save chart
plt.savefig("failed_logins_per_hour.png")

plt.show()


print("\nChart saved successfully.")
