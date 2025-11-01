import pandas as pd, matplotlib.pyplot as plt, os

os.makedirs("data", exist_ok=True)
df = pd.read_csv("data/aws_status.csv")
df["timestamp"] = pd.date_range(start="2025-10-20", periods=len(df), freq="H")
df["hour"] = df["timestamp"].dt.hour
summary = df.groupby("hour").size()

plt.figure(figsize=(10,4))
summary.plot(kind="bar", title="Outage Reports by Hour", color="orange")
plt.tight_layout()
plt.savefig("data/outage_timeline.png")
print("✅ Saved data/outage_timeline.png")

