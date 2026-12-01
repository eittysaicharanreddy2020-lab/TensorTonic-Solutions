import numpy as np

def normalize_3d(v: list) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as v.
    """
    v= np.asarray(v, dtype = float)
    x= np.sqrt (np.sum(v**2, axis=-1, keepdims= True ))
    
    
    return  np.divide(v, x, out=np.zeros_like(v), where=x != 0)