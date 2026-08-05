import numpy as np

def euclidean_distance(x, y):
    """
    Compute the Euclidean (L2) distance between vectors x and y.
    Must return a float.
    """
    # Write code here
    
    arrx = np.array(x)
    arry = np.array(y)
    
    return float(np.sqrt(sum(np.abs(arrx-arry)**2)))