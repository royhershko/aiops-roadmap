import requests
import time
from typing import Dict, Any

DEFAULT_TIMEOUT = 5
DEFAULT_RETRIES = 3


class PrometheusClient:
    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip("/")

    def query_range(
        self,
        promql: str,
        start: int,
        end: int,
        step: int = 30,
        retries: int = DEFAULT_RETRIES,
        timeout: int = DEFAULT_TIMEOUT,
    ) -> Dict[str, Any]:
        url = f"{self.base_url}/api/v1/query_range"
        params = {
            "query": promql,
            "start": start,
            "end": end,
            "step": step,
        }

        last_error = None

        for attempt in range(1, retries + 1):
            try:
                resp = requests.get(url, params=params, timeout=timeout)
                resp.raise_for_status()
                data = resp.json()

                if data.get("status") != "success":
                    raise RuntimeError(f"Prometheus error: {data}")

                return data["data"]["result"]

            except Exception as e:
                last_error = e
                time.sleep(1)

        raise RuntimeError(f"Failed to query Prometheus after {retries} attempts") from last_error
