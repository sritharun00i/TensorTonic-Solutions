from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    x = np.asarray(x)
    mean = float(np.mean(x))
    median = float(np.median(x))

    counts = Counter(x)
    mode_val = max(counts, key=counts.get)
    return {
        "mean" : mean,
        "median" : median,
        "mode" : mode_val
    }