# AWS October 2025 Outage Case Study
_Generated on 2025-11-01 14:09:21.626174_

## Summary
- Major outage in **US-East-1 (N. Virginia)**
- Root cause: DNS automation failure
- Impact: EC2, ECS, and dependent services

## Data Insights
- Detected anomaly hours: [1, 2, 9]

### Outage Frequency by Hour
![Outage timeline](data/outage_timeline.png)

## Recommendations
- Implement cross-region failover
- Use Route 53 health checks and CloudWatch alarms
- Automate recovery using AWS Lambda runbooks

## Notes
If no live AWS events were detected, simulated outage data was used to demonstrate the anomaly detection logic.
