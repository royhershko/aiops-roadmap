import argparse
import logging
import sys
from time import time

from src.prom_client import PrometheusClient

EXIT_OK = 0
EXIT_ANOMALY = 2
EXIT_ERROR = 1


def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
    )


def parse_args():
    parser = argparse.ArgumentParser(
        description="AIOps Metrics Analyzer - Week 2 Day 2 (Prometheus client)"
    )
    parser.add_argument("--service", required=True, help="Service name (logical, for later use)")
    parser.add_argument("--from-minutes", type=int, default=30, help="Lookback window in minutes")
    parser.add_argument("--prom-url", required=True, help="Prometheus base URL (e.g., http://localhost:9090)")
    return parser.parse_args()


def main():
    setup_logging()
    args = parse_args()

    logging.info("Starting AIOps analysis")
    logging.info(
        "service=%s from_minutes=%s prom_url=%s",
        args.service,
        args.from_minutes,
        args.prom_url,
    )

    # ---- Day 2: Fetch time-series from Prometheus using query_range ----
    now = int(time())
    start = now - (args.from_minutes * 60)

    client = PrometheusClient(args.prom_url)

    # Simple query that should exist when node-exporter is running:
    promql = "rate(node_cpu_seconds_total[1m])"

    results = client.query_range(
        promql=promql,
        start=start,
        end=now,
        step=30,
    )

    logging.info("PromQL=%s", promql)
    logging.info("Fetched %d time series from Prometheus", len(results))
    # ---------------------------------------------------------------

    logging.info("Completed (Day 2 fetch test)")
    return EXIT_OK


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:
        logging.exception("Fatal error")
        sys.exit(EXIT_ERROR)

