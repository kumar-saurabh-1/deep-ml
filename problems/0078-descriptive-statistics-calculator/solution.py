from collections import Counter
import numpy as np


def descriptive_statistics(data: list | np.ndarray) -> dict:
    """
    Calculate various descriptive statistics metrics for a given dataset.

    Args:
        data: List or numpy array of numerical values

    Returns:
        Dictionary containing mean, median, mode, variance, standard deviation,
        percentiles (25th, 50th, 75th), and interquartile range (IQR)
    """
    arr = np.asarray(data, dtype=float)

    n = arr.size
    sorted_vals = np.sort(arr)

    mean_val = float(np.mean(sorted_vals))

    mid = n // 2
    if n % 2 == 0:
        median_val = float((sorted_vals[mid - 1] + sorted_vals[mid]) / 2)
    else:
        median_val = float(sorted_vals[mid])

    counts = Counter(sorted_vals.tolist())
    max_freq = max(counts.values())
    modes = [val for val, freq in counts.items() if freq == max_freq]
    mode_val = min(modes)

    q25, q50, q75 = np.percentile(sorted_vals, [25, 50, 75])

    return {
        "mean": mean_val,
        "median": median_val,
        "mode": mode_val,
        "variance": float(np.var(sorted_vals, ddof=0)),
        "standard_deviation": float(np.std(sorted_vals, ddof=0)),
        "25th_percentile": float(q25),
        "50th_percentile": float(q50),
        "75th_percentile": float(q75),
        "interquartile_range": float(q75 - q25),
    }