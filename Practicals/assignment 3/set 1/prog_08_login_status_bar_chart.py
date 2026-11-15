# Visualize login attempts using bar chart

import pandas as pd
import matplotlib.pyplot as plt

# Read login CSV file
df = pd.read_csv("logins.csv")


# Count login status
status_count = df["status"].value_counts()


# Create bar chart
plt.figure(figsize=(8, 5))

plt.bar(status_count.index, status_count.values)

plt.title("Login Attempts by Status")

plt.xlabel("Login Status")

plt.ylabel("Number of Attempts")

plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()


# Save chart
plt.savefig("login_status.png")

plt.show()


print("Bar chart saved as login_status.png")
