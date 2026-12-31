import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    a= np.array(a)
    b= np.array(b)
    if np.linalg.norm(a) == 0 or np.linalg.norm(b) == 0:
        return 0
    c = a*b
    c = np.sum(c)
    cos_sim = c/ (np.linalg.norm(a) * np.linalg.norm(b))
    return cos_sim
