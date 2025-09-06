import numpy as np
from numpy import linalg

A = np.array([[2,-1,1],[0,1,2],[1,0,-1]])
b = np.array([3,8,10])  

print(linalg.solve(A,b))