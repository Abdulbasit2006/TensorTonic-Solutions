import math

def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    pmf = (math.factorial(n)/(math.factorial(k)*(math.factorial(n-k))))*(p ** k) * ((1-p)**(n-k))
    
    total = 0 
    for i in range(k+1):
        total +=(math.factorial(n)/(math.factorial(i)*(math.factorial(n-i))))*(p**i)* ((1-p)**(n-i))
    cdf = total
        
        
    return {"pmf":pmf,"cdf":cdf}