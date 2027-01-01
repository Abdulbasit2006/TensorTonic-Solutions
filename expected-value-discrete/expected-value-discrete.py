import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    """
    Returns the expected value as a Python float.
    """
    total = 0 
    x = np.array(x)
    p = np.array(p)
    z = x * p 
    ev = np.sum(z)
    return ev
  