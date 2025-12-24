import argparse
import logging
import sys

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
        description="AIOps Metrics Analyzer - Week 2 Day 1"
    )
    parser.add_argument("--service", required=True, help="Service name")
    parser.add_argument("--from-minutes", type=int, default=30, help="Lookback window")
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

    # TODO: fetch metrics (Day 2)
    # TODO: analyze (Day 3+)
    # TODO: report (Day 5)

    logging.info("Completed (Day 1 skeleton)")
