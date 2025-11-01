import pandas as pd
from sklearn.ensemble import IsolationForest
import os, numpy as np

df = pd.read_csv("data/aws_status.csv")

# If real data is tiny, simulate hourly counts to demonstrate the model
if len(df) < 5:
    print("ℹ️  Not enough AWS events found. Simulating outage data for demo...")
    hours = list(range(0, 24))
    counts = [np.random.randint(0, 5) for _ in hours]
    # Inject one synthetic spike (outage)
    counts[9] = 50
    hourly = pd.DataFrame({"hour": hours, "count": counts})
else:
    # Otherwise, make something from actual timestamps
    df["timestamp"] = pd.to_datetime(df["lastUpdated"])
    df["hour"] = df["timestamp"].dt.hour
    hourly = df.groupby("hour").size().reset_index(name="count")

model = IsolationForest(contamination=0.1, random_state=42)
hourly["anomaly"] = model.fit_predict(hourly[["count"]])

os.makedirs("data", exist_ok=True)
hourly.to_csv("data/anomaly_results.csv", index=False)
print("✅ Detected anomalies saved to data/anomaly_results.csv")

