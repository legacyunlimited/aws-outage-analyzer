from datetime import datetime
import pandas as pd, os

os.makedirs("data", exist_ok=True)

out = ["# AWS October 2025 Outage Case Study\n"]
out.append(f"_Generated on {datetime.now()}_\n\n")

out.append("## Summary\n")
out.append("- Major outage in **US-East-1 (N. Virginia)**\n")
out.append("- Root cause: DNS automation failure\n")
out.append("- Impact: EC2, ECS, and dependent services\n\n")

out.append("## Data Insights\n")
anoms = pd.read_csv("data/anomaly_results.csv")
spikes = anoms[anoms.anomaly == -1]["hour"].tolist()
out.append(f"- Detected anomaly hours: {spikes}\n\n")

# Embed chart
if os.path.exists("data/outage_timeline.png"):
    out.append("### Outage Frequency by Hour\n")
    out.append("![Outage timeline](data/outage_timeline.png)\n\n")
else:
    out.append("_No timeline chart available._\n\n")

out.append("## Recommendations\n")
out.append("- Implement cross-region failover\n")
out.append("- Use Route 53 health checks and CloudWatch alarms\n")
out.append("- Automate recovery using AWS Lambda runbooks\n\n")

out.append("## Notes\n")
out.append("If no live AWS events were detected, simulated outage data was used to demonstrate the anomaly detection logic.\n")

with open("report.md", "w") as f:
    f.writelines(out)

print("✅ Generated report.md with embedded chart preview")

