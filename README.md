
# AIOps Roadmap – Python Operational Foundations

## Overview
This repository contains a hands-on AIOps project focused on building
**production-ready Python tooling for DevOps / SRE environments**.

The project is built incrementally and mirrors real-world operational systems:
metrics ingestion → normalization → anomaly detection → automation readiness.

This is **not** a demo or notebook-based project.
It is designed to behave like a real operational component.

---

## 🎯 Project Goal
Build a **production-grade AIOps analysis engine** that can be safely executed by:
- Engineers
- CI/CD pipelines
- Automation systems
- Future AI agents

Core design principles:
- Explicit dependencies
- Fail-fast behavior
- Deterministic outputs
- Explainable decisions (no black-box ML)

---

## 🧠 How the System Works (Execution Flow)

The analysis pipeline is intentionally ordered.
Each stage **depends on the previous one**.

1. **Operational Skeleton**
   - CLI arguments
   - Structured logging
   - Exit codes
   - Safe exception handling

2. **Metrics Ingestion**
   - Connect to Prometheus
   - Fetch time-series data via `query_range`
   - Validate API responses

3. **Time Series Normalization**
   - Convert raw Prometheus output to clean series
   - Calculate statistical summaries

4. **Anomaly Detection**
   - Build dynamic baselines
   - Detect abnormal behavior
   - Produce an operational verdict

If any stage fails, execution stops immediately.

---

## 🔌 External Dependencies (Must Exist Before Running)

This project **requires Prometheus**.

The script does **not** start Prometheus automatically.

### Required
- A running Prometheus server
- Metrics available for the selected service (e.g. node-exporter)

Default expected endpoint:
http://localhost:9090


If Prometheus is not reachable, the script will fail with a connection error.
This is expected behavior and indicates a missing dependency — not a bug.

---

## ⚡ Quick Start (Local with Docker)

To quickly start Prometheus and node-exporter locally:

```bash
docker network create aiops-net 2>/dev/null || true

docker run -d --name nodeexp --network aiops-net -p 9100:9100 prom/node-exporter

## Create a Prometheus config file at prom/prometheus.yml:

global:
  scrape_interval: 15s

scrape_configs:
  - job_name: "node-exporter"
    static_configs:
      - targets: ["nodeexp:9100"]


## Start Prometheus:

docker run -d --name prom --network aiops-net -p 9090:9090 \
  -v "$PWD/prom/prometheus.yml:/etc/prometheus/prometheus.yml:ro" \
  prom/prometheus


## Verify

curl http://localhost:9090/-/healthy

## ▶ How to Run the Analysis

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt


## 1. Create virtual environment
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt


## 2. Execute
python3 main.py \
  --service node \
  --from-minutes 30 \
  --prom-url http://localhost:9090


## Output & Exit Codes

Each metric produces:

Statistical summary

Anomaly verdict

## Exit Codes
Code	Meaning
0	Execution successful, no anomaly detected
2	Anomaly detected (automation-ready signal)
1	Script failure or missing dependency

These exit codes are designed for CI/CD and automated remediation flows.

📅 Implementation Progress
## Day 1 – Python Operational Foundations

CLI interface

Structured logging

Meaningful exit codes

Safe exception handling

## Day 2 – Prometheus Integration

Production-grade Prometheus client

query_range API usage

Timeouts, retries, and response validation

## Day 3 – Time Series Normalization

PromQL for CPU, memory, network

Clean time-series conversion

Statistical summaries (latest, min, max, avg)

## Day 4 – Anomaly Detection (Current)

Dynamic baselines

Z-score based anomaly detection

Operational verdicts: OK / WARN / INCIDENT
