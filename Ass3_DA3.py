# Using Pandas, find the hour of the day in which the maximum number of failed logins occur and plot a line chart of failed logins per hour.

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("login_records.csv")

# Keep only failed logins and count them per IP
failed = df[df["status"] == "failed"]
failed["time"] = pd.to_datetime(failed["time"])

hourly_counts = failed.groupby(failed["time"].dt.hour).size()
max_count = max(hourly_counts)
max_count_hours = hourly_counts[hourly_counts == max_count]
for h, count in max_count_hours.to_dict().items():
    print(f"{h} hour has {count} times failed attempts")

# Plot as a line chart and save as an image
hourly_counts.plot(color="red")
plt.title("Hour-wise no. of failed attempts")
plt.xlabel("Hour")
plt.ylabel("Failed Logins")
plt.tight_layout()
plt.savefig("hourwise_failed_attempts.png")
plt.show()
