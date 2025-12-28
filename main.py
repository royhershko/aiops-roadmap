import argparse
import logging
import sys
from time import time

from src.prom_client import PrometheusClient
from src.series import summarize_series

# =====================
# Exit Codes (CI/CD friendly)
# =====================
EXIT_OK = 0            # Success, no anomalies
EXIT_ERROR = 1         # Script failure / unexpected error
EXIT_ANOMALY = 2       # WARN / INCIDENT detected (automation signal)
EXIT_DEPENDENCY = 3    # Dependency failure (Prometheus unreachable)

# =====================
# Logging
# =====================
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)
logger = logging.getLogger(__name__)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="AIOps Prometheus Analyzer (Ops-grade)")

    parser.add_argument(
        "--service",
        required=True,
        help="Logical service name (for logging / routing)",
    )
    parser.add_argument(
        "--from-minutes",
        type=int,
        default=30,
        help="Lookback window in minutes",
    )
    parser.add_argument(
        "--prom-url",
        required=True,
        help="Base URL of Prometheus server (e.g. http://localhost:9090)",
    )

    return parser.parse_args()


def is_dependency_error(exc: Exception) -> bool:
    """
    Detect Prometheus connectivity/dependency issues.
    Important: our Prometheus client may wrap connectivity failures into:
      RuntimeError("Failed to query Prometheus after X attempts") from last_error
    So we inspect both the exception message and its chained cause.
    """
    msg = str(exc).lower()

    patterns = [
        "connection refused",
        "max retries exceeded",
        "failed to establish a new connection",
        "name or service not known",
        "temporary failure in name resolution",
        "nodename nor servname provided",
        "connection error",
        "read timed out",
        "connect timeout",
        "failed to query prometheus",   # wrapped error from our client
    ]

    cause = getattr(exc, "__cause__", None)
    if cause is not None:
        msg = msg + " | cause=" + str(cause).lower()

    return any(p in msg for p in patterns)


def verdict_for_metric(metric_name: str, latest_value) -> str:
    """
    Day 4.5: simple threshold-based verdict.
    Later we will replace with dynamic baselines / z-score / seasonality models.
    """
    if latest_value is None:
        return "WARN"

    try:
        v = float(latest_value)
    except Exception:
        return "WARN"

    # Conservative demo thresholds (tune later)
    if metric_name == "cpu_usage_percent":
        return "INCIDENT" if v >= 85 else "OK"

    if metric_name == "mem_usage_percent":
        return "INCIDENT" if v >= 90 else "OK"

    if metric_name == "net_rx_bytes_per_sec":
        # 5MB/s as a demo warning threshold
        return "WARN" if v >= 5_000_000 else "OK"

    return "OK"


def main() -> int:
    args = parse_args()

    logger.info("Starting AIOps analysis")
    logger.info("service=%s from_minutes=%s prom_url=%s", args.service, args.from_minutes, args.prom_url)

    now = int(time())
    start = now - (args.from_minutes * 60)

    client = PrometheusClient(args.prom_url)

    # PromQL queries (baseline operational metrics)
    queries = {
        "cpu_usage_percent": '100 - (avg by (instance) (rate(node_cpu_seconds_total{mode="idle"}[2m])) * 100)',
        "mem_usage_percent": '(1 - (node_memory_MemAvailable_bytes / node_memory_MemTotal_bytes)) * 100',
        "net_rx_bytes_per_sec": 'sum by (instance) (rate(node_network_receive_bytes_total[2m]))',
    }

    found_anomaly = False

    for metric_name, promql in queries.items():
        logger.info("Fetching metric=%s", metric_name)
        logger.info("PromQL=%s", promql)

        # =====================
        # Step 2: Dependency-aware Prometheus fetch
        # =====================
        try:
            results = client.query_range(
                promql=promql,
                start=start,
                end=now,
                step="30s",
            )
        except Exception as e:
            if is_dependency_error(e):
                logger.error(
                    "Prometheus is unreachable. Verify it is running and reachable at --prom-url=%s",
                    args.prom_url,
                )
                return EXIT_DEPENDENCY

            logger.exception("Fatal error while querying Prometheus")
            return EXIT_ERROR

        if not results:
            logger.warning("No data returned from Prometheus | metric=%s", metric_name)
            continue

        # =====================
        # Day 3: Normalization + summary
        # =====================
        summary = summarize_series(results)

        logger.info("Metric=%s | series_count=%s", metric_name, len(results))
        logger.info("Metric=%s | summary=%s", metric_name, summary)

        latest = None
        if isinstance(summary, dict):
            latest = summary.get("latest")

        verdict = verdict_for_metric(metric_name, latest)
        logger.info("Metric=%s | verdict=%s", metric_name, verdict)

        # =====================
        # Step 3: Exit code signal for automation
        # =====================
        if verdict in ("WARN", "INCIDENT"):
            found_anomaly = True

    logger.info("Completed (Day 4.5 dependency-aware run)")
    return EXIT_ANOMALY if found_anomaly else EXIT_OK


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:
        logger.exception("Unhandled fatal error")
        sys.exit(EXIT_ERROR)
