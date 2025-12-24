import argparse
import logging
import sys
from time import time

from src.prom_client import PrometheusClient
from src.series import prom_result_to_series, summarize_series

EXIT_OK = 0
EXIT_ANOMALY = 2
EXIT_ERROR = 1


def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
    )


def parse_args():
    parser = argparse.ArgumentParser(description="AIOps Metrics Analyzer - Week 2 Day 3")
    parser.add_argument("--service", required=True, help="Service name (logical)")
    parser.add_argument("--from-minutes", type=int, default=30, help="Lookback window in minutes")
    parser.add_argument("--prom-url", required=True, help="Prometheus base URL")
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

    now = int(time())
    start = now - (args.from_minutes * 60)

    client = PrometheusClient(args.prom_url)

    queries = {
        "cpu_usage_percent": '100 - (avg by (instance) (rate(node_cpu_seconds_total{mode="idle"}[2m])) * 100)',
        "mem_usage_percent": '(1 - (node_memory_MemAvailable_bytes / node_memory_MemTotal_bytes)) * 100',
        "net_rx_bytes_per_sec": 'sum by (instance) (rate(node_network_receive_bytes_total[2m]))',
    }

    for name, promql in queries.items():
        results = client.query_range(
            promql=promql,
            start=start,
            end=now,
            step=15,
        )

        logging.info("Metric=%s | series_count=%d", name, len(results))

        if not results:
            logging.warning("Metric=%s returned empty results", name)
            continue

        series = prom_result_to_series(results[0])
        summary = summarize_series(series)

        logging.info("Metric=%s | summary=%s", name, summary)

    logging.info("Completed (Day 3 metrics summary)")
    return EXIT_OK


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:
        logging.exception("Fatal error")
        sys.exit(EXIT_ERROR)

