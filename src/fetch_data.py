import requests, os, datetime, pandas as pd, json

os.makedirs("data", exist_ok=True)
URL = "https://status.aws.amazon.com/data.json"
OUT_PATH = "data/aws_status.csv"

print(f"[{datetime.datetime.now()}] Fetching AWS status data…")

try:
    response = requests.get(URL, timeout=10)
    response.raise_for_status()
    data = response.json()

    rows = []

    # Case 1: The API returns a list (most common)
    if isinstance(data, list):
        for item in data:
            rows.append({
                "service": item.get("service", "Unknown"),
                "region": item.get("region", "Unknown"),
                "status": item.get("status", "Unknown"),
                "lastUpdated": item.get("lastUpdated", datetime.datetime.utcnow().isoformat())
            })

    # Case 2: The API returns a dictionary (older format)
    elif isinstance(data, dict):
        for event in data.get("currentEvents", []):
            rows.append({
                "service": event.get("service", "Unknown"),
                "region": event.get("region", "Unknown"),
                "status": event.get("status", "Unknown"),
                "lastUpdated": event.get("lastUpdated", datetime.datetime.utcnow().isoformat())
            })

    # Always save something
    if not rows:
        rows.append({"service": "NoEvents", "region": "N/A", "status": "normal", "lastUpdated": datetime.datetime.utcnow().isoformat()})

    df = pd.DataFrame(rows)
    df.to_csv(OUT_PATH, index=False)
    print(f"✅ Data saved to {OUT_PATH} ({len(df)} records)")

except Exception as e:
    print("❌ Error fetching data:", e)

