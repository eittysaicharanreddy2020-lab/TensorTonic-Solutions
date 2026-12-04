import numpy as np

def rotate_around_z(points: list, theta: float) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as points.
    """
    points = np.asarray(points, dtype= float )
    # Write code here
    x= points[...,0]
    y= points[...,1]
    z= points[...,2]
    cost= np.cos(theta)
    sint= np.sin(theta)
    x_new= x* cost - y* sint
    y_new= x* sint + y* cost 
    z_new= z
    return np.stack((x_new,y_new,z_new), axis= -1)