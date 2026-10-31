#Using Pandas, find the top 5 IP addresses having the most failed logins and plot them as a bar chart. Save the chart as an image. 

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("login_records.csv")

# Keep only failed logins and count them per IP
failed = df[df["status"] == "failed"]
top5 = failed["ip"].value_counts().head(5)

print(top5)

# Plot as a bar chart and save as an image
top5.plot(kind="bar", color="red")
plt.title("Top 5 IPs with Most Failed Logins")
plt.xlabel("IP Address")
plt.ylabel("Failed Logins")
plt.tight_layout()
plt.savefig("top5_failed_ips.png")
plt.show()

