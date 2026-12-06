"""Summary statistics over a list of numbers."""

import math
from dataclasses import dataclass


@dataclass(frozen=True)
class Summary:
    count: int
    mean: float
    median: float
    stdev: float
    minimum: float
    maximum: float
    distinct: int


def median(values: list[float]) -> float:
    if not values:
        raise ValueError("median of an empty list")
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def stdev(values: list[float]) -> float:
    """Sample standard deviation; 0 for fewer than two values."""
    if len(values) < 2:
        return 0.0
    m = sum(values) / len(values)
    return math.sqrt(sum((v - m) ** 2 for v in values) / (len(values) - 1))


def summarize(values: list[float]) -> Summary:
    if not values:
        raise ValueError("no values")
    return Summary(
        count=len(values),
        mean=sum(values) / len(values),
        median=median(values),
        stdev=stdev(values),
        minimum=min(values),
        maximum=max(values),
        distinct=len(set(values)),
    )


def render(summary: Summary) -> str:
    return "\n".join(
        f"{name:<7} {getattr(summary, name):g}"
        for name in ("count", "mean", "median", "stdev", "minimum", "maximum", "distinct")
    )
