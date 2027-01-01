import numpy as np
from numpy.typing import ArrayLike


def solve(X: ArrayLike) -> np.ndarray:
    """
    Scale each feature (column) of a matrix into [0, 1] using that column's minimum and
    maximum.

    Returns:
        A NumPy array of the same shape. A constant column has no range, so it maps to all
        zeros.
    """
    X=np.asarray(X,dtype=float)
    lo=X.min(axis=0)
    hi=X.max(axis=0)
    span=hi-lo
    return np.divide(X-lo,span,out=np.zeros_like(X),where=span!=0)
