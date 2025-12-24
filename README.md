# AIOps Roadmap – Python Operational Foundations

## Overview
This repository documents my hands-on learning path toward **AIOps / AI-assisted DevOps**.  
The focus is on building **production-minded automation tools**, not demos or notebooks.

This specific module covers **Week 2 – Python Operational Foundations (Day 1)** and serves as the base for future AIOps capabilities such as anomaly detection, root-cause analysis, and AI-driven incident handling.

---

## Week 2 – Python Ops (Day 1)

-----------------

## Day 1 – Python Operational Foundations

Established a production-minded Python skeleton designed for DevOps and AIOps workflows.

This stage focused on building a solid operational baseline, including:
- Command-line interface (CLI) for configurable execution
- Structured logging instead of ad-hoc prints
- Meaningful exit codes for CI/CD and automation systems
- Safe exception handling for production reliability

This foundation ensures the codebase can be safely extended with observability,
anomaly detection, and AI-driven automation without refactoring core structure.

## Day 2 – Prometheus Integration

Added a production-grade Prometheus client implemented in Python.

The client uses the `query_range` API to retrieve time-series metrics and includes:
- Safe HTTP handling with timeouts and retries
- Validation of Prometheus API responses
- Resilient error handling for production scenarios

This component serves as the data ingestion layer for the AIOps pipeline and enables
reliable metric collection for further analysis such as normalization, anomaly detection,
and AI-driven incident investigation.

## Day 3 – PromQL & Time Series Normalization

Added production-grade PromQL queries (CPU, memory, network) and a normalization layer
that converts Prometheus results into clean time series with statistical summaries
(latest, min, max, avg).

This stage prepares the data for anomaly detection and AI-based analysis.

-----------------------------------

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
