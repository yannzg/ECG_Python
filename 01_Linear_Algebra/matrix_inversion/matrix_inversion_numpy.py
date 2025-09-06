import numpy as np
from numpy import linalg as al

P = np.array([[1,1,4],[1,-1,2], [1,1,1]])

inverseP = al.inv(P)

print(inverseP)