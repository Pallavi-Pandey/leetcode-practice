# Matrix Transpose (Easy)
# https://www.tensortonic.com/problems/matrix-transpose

import numpy as np


def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    A = np.array(A)
    N, M = A.shape
    result = np.empty((M, N), dtype=A.dtype)

    for i in range(N):
        result[:, i] = A[i]

    return result
