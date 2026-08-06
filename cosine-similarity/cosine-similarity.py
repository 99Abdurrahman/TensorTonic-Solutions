import numpy as np

def cosine_similarity(a, b):
    """
    Compute cosine similarity between two 1D NumPy arrays.
    Returns: float in [-1, 1]
    """
    # Write code here

    # To make a and b to numpy array
    arra = np.array(a)
    arrb = np.array(b)

    # Square of a and b
    resulta = np.sqrt(sum(arra**2))
    resultb = np.sqrt(sum(arrb**2))

    # Multiplication, sum of a and b,
    # and lastly divide results to find cosine similarity
    
    sumab = sum(arra*arrb)
    cos_sim = sumab/(resulta*resultb)
    
    if sumab == 0:
        cos_sim = 0
        
    return float(cos_sim)