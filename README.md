# AIOps Roadmap – Python Operational Foundations

## Overview
This repository documents my hands-on learning path toward **AIOps / AI-assisted DevOps**.  
The focus is on building **production-minded automation tools**, not demos or notebooks.

This specific module covers **Week 2 – Python Operational Foundations (Day 1)** and serves as the base for future AIOps capabilities such as anomaly detection, root-cause analysis, and AI-driven incident handling.

---

## Week 2 – Python Ops (Day 1)

### Goal
Build a **production-ready Python script skeleton** that follows real DevOps/SRE operational standards:

- Clear CLI interface
- Structured logging (no `print`)
- Meaningful exit codes
- Safe failure handling
- Ready to be consumed by CI/CD or AI agents

This script will later evolve into an **AIOps analysis engine**.

---

## Project Structure

week2-python-ops/
├── main.py
├── requirements.txt
├── .gitignore
├── README.md
└── src/


---

## Script Capabilities (Current Stage)
✔ Command-line arguments  
✔ Structured logging  
✔ Exit codes for automation systems  
✔ Safe exception handling  

Planned additions in upcoming days:
- Prometheus API client
- Metrics validation
- Anomaly detection
- JSON & Markdown reports
- AI-assisted analysis

---

## How to Run

### 1. Create virtual environment
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

### 2. Execute the script

python main.py \
  --service trade-api \
  --from-minutes 30 \
  --prom-url http://localhost:9090


### CLI Arguments

| Argument         | Description                                |
| ---------------- | ------------------------------------------ |
| `--service`      | Logical service name (e.g. `trade-api`)    |
| `--from-minutes` | Lookback window for analysis (default: 30) |
| `--prom-url`     | Base URL of Prometheus                     |


### Exit Codes

| Code | Meaning                                     |
| ---- | ------------------------------------------- |
| `0`  | Execution successful, no anomaly detected   |
| `2`  | Anomaly detected (reserved for next stages) |
| `1`  | Script failure / unexpected error           |



These exit codes are designed for CI/CD pipelines, automation agents, and AIOps controllers.

### Author

DevOps / SRE engineer focusing on:

Kubernetes & production systems

Observability & OpenTelemetry

Python automation

AI-assisted operations (AIOps)

This repository is part of a long-term professional portfolio.
