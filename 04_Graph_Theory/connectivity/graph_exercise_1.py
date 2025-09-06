import numpy as np

def nbcheminsAH(n):
    M = np.array([ [0, 1, 0 ,0 , 0, 1, 0, 0], [1, 0, 1 , 1, 1, 0, 0, 0], 
                  [0, 1, 1, 0, 0, 0, 0, 0], [0, 1, 1, 0, 0, 1, 1, 1], 
                  [1, 1, 0, 0, 0, 1, 0, 1], [1, 0, 0, 1, 1, 0, 1, 1], 
                  [0, 0, 0, 1, 0, 1 ,0, 0], [0, 1, 0, 1 , 1, 1, 0, 0]])
    X = np.linalg.matrix_power(M, n)
    return X[0,7]

print(nbcheminsAH())