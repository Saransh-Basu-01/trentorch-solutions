import numpy as np
from numpy.typing import ArrayLike


def solve(X: ArrayLike) -> np.ndarray:
    """
    Standardize each feature (column) to zero mean and unit variance using the population
    standard deviation.

    Returns:
        A NumPy array of the same shape. A constant column has zero spread, so it maps to
        all zeros.
    """
    X = np.asarray(X, dtype=float)
    mean = X.mean(axis=0)
    std = X.std(axis=0)
    return np.divide(X - mean, std, out=np.zeros_like(X), where=std != 0)
