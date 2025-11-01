# 🧠 AWS Outage Analyzer – Resilience Case Study (October 2025)

When AWS experienced a major outage in **October 2025**, it disrupted critical services across EC2, ECS, and downstream systems.  
This project was born from a simple question:

> “How can AWS consultants quickly detect, analyze, and communicate outage patterns — without relying on postmortems or manual reports?”

---

## 💡 Inspiration

The outage exposed how many teams lacked **automated visibility** into cross-region health events.  
As an AWS-focused architect and automation specialist, I wanted to build a **low-cost, CLI-driven tool** that:

- Fetches **live AWS Service Health data**
- Detects **early warning signals of instability**
- Generates **client-ready reports** without human intervention

The goal: to demonstrate **reliability awareness, data automation, and report generation** — key skills for DevOps and cloud resilience consulting.

---

## 🎯 Purpose & Value

This project isn’t just about parsing logs — it’s about **bridging the gap between engineering insights and client deliverables**.

It shows how to:
- Turn noisy status data into **actionable reliability insights**
- Automate anomaly detection using **machine learning (IsolationForest)**
- Present findings in a **clean, executive-friendly PDF**  
- Prove your ability to **analyze incidents and recommend architectural improvements**

For AWS consultants, it demonstrates expertise in:
- Operational visibility (Health API, event analysis)
- Automation pipelines (Makefile + Python orchestration)
- Reporting workflows for post-incident reviews

---

## ⚙️ Tech Highlights

- **Python**, `pandas`, `matplotlib`, `scikit-learn`, `requests`
- **CLI Automation** using `make`  
- **Report Generation** via `markdown-pdf` (no LaTeX needed)
- 100 % reproducible — just `make all` then `make pdf`

---

## 📈 Why It Matters

Cloud reliability isn’t about avoiding failures — it’s about **detecting and communicating them intelligently**.

This tool could easily be extended into:
- A **Lambda-scheduled daily resilience monitor**
- A **dashboard-fed visualization system** for multi-region AWS uptime
- A **consulting template** for post-outage analysis reports

It’s lightweight enough to run from any laptop or CI pipeline, but professional enough to send directly to a client after an incident.

---

## 🧩 Quick Start

```bash
git clone https://github.com/legacyunlimited/aws-outage-analyzer.git
cd aws-outage-analyzer
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
make all
make pdf

📊 Output Example

Data-driven timeline of outages

Anomaly hours automatically detected

Actionable recommendations:

Enable Route 53 health checks

Automate failover

Add cross-region replication

