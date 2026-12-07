import numpy as np

def vector_sum(a: np.ndarray):
    """Sum elements of 1-D array a without np.sum / loops."""
    # Your code here
    n=len(a)
    b=np.ones(n)
    return np.dot(a,b)
    pass
