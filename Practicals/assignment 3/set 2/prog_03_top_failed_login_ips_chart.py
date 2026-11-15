# Find top 5 IPs with failed login attempts

import pandas as pd
import matplotlib.pyplot as plt

# Read CSV file
df = pd.read_csv("logins.csv")


# Filter failed login records
failed = df[df["status"] == "FAILED"]


# Count failed attempts per IP
top_ips = failed.groupby("ip").size().sort_values(ascending=False).head(5)


# Display results
print("\nTop 5 IP Addresses with Failed Logins")

print(top_ips)


# Plot bar chart
plt.figure(figsize=(9, 5))

plt.bar(top_ips.index, top_ips.values)

plt.title("Top 5 IPs with Failed Login Attempts")

plt.xlabel("IP Address")

plt.ylabel("Number of Failed Attempts")

plt.xticks(rotation=30)

plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()


# Save chart
plt.savefig("top_5_failed_ips.png")

plt.show()


print("\nChart saved as top_5_failed_ips.png")
