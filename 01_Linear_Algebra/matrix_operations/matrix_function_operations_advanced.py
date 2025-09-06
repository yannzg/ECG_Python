import numpy as np

def g(x):
    return (x**2)/(x+1)

A = np.array([[1,5],[9, 11]])
print(g(A))
