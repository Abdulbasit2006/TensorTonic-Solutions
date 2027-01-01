import numpy as np
import math 

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    total = 0
    mean  = np.sum(x) / len(x)
    for i in x:
        total+=(i - mean)**2

    variance = total/(len(x) - 1)
    sd = math.sqrt(variance)
    dd = {"variance":variance, "standard_deviation":sd}
    return dd 
        
        