import math
from typing import List, Sequence


def mean(values: Sequence[float]) -> float:
    """Return the arithmetic mean of a non-empty sequence of numbers."""
    if not values:
        raise ValueError("values must not be empty")
    return sum(values) / len(values)


def median(values: Sequence[float]) -> float:
    """Return the median of a non-empty sequence of numbers."""
    if not values:
        raise ValueError("values must not be empty")
    sorted_vals = sorted(values)
    n = len(sorted_vals)
    mid = n // 2
    if n % 2 == 1:
        return float(sorted_vals[mid])
    return (sorted_vals[mid - 1] + sorted_vals[mid]) / 2.0


def variance(values: Sequence[float], sample: bool = True) -> float:
    """Return sample or population variance."""
    n = len(values)
    if sample and n < 2:
        raise ValueError("sample variance requires at least two data points")
    if not sample and n < 1:
        raise ValueError("population variance requires at least one data point")
    avg = mean(values)
    denom = n - 1 if sample else n
    return sum((x - avg) ** 2 for x in values) / denom


def std_dev(values: Sequence[float], sample: bool = True) -> float:
    """Return sample or population standard deviation."""
    return math.sqrt(variance(values, sample=sample))


def moving_average(values: Sequence[float], window: int) -> List[float]:
    """Compute the simple moving average over a fixed window size."""
    if window <= 0:
        raise ValueError("window must be positive")
    if window > len(values):
        raise ValueError("window cannot exceed the length of values")
    return [
        sum(values[i : i + window]) / window
        for i in range(len(values) - window + 1)
    ]
