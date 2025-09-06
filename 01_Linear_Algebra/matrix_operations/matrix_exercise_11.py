import numpy as np
from numpy import linalg

A = np.array([[0,2],[1,3]])

print("-----")
for k in range(-2,5):
    print("\nA^" + str(k) + "vaut\n" + str(linalg.matrix_power(A,k)))


