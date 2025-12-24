from typing import List, Tuple, Dict, Any

Point = Tuple[int, float]  # (timestamp, value)


def prom_result_to_series(result: Dict[str, Any]) -> List[Point]:
    """
    Convert a single Prometheus query_range result item to a clean series of (ts, float).
    Prom format: {"metric": {...}, "values": [[ts, "value"], ...]}
    """
    values = result.get("values", [])
    series: List[Point] = []
    for ts, v in values:
        try:
            series.append((int(float(ts)), float(v)))
        except Exception:
            # skip bad points
            continue
    return series


def summarize_series(series: List[Point]) -> Dict[str, float]:
    if not series:
        return {"count": 0}

    vals = [v for _, v in series]
    latest = vals[-1]
    return {
        "count": len(vals),
        "latest": latest,
        "min": min(vals),
        "max": max(vals),
        "avg": sum(vals) / len(vals),
    }
