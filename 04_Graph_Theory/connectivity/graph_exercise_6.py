import numpy as np

M = np.array([[0, 1, 0, 1], [0, 0, 1, 0], [0, 1, 0, 0], [0, 1, 1, 0]])

def connexe(M):
    n, n = np.shape(M)
    S = np.eye(n)
    for k in range(n-1):
        S += np.linalg.matrix_power(M, k)
    for i in range(n):
        for j in range(n):
            if S[i][j] == 0:
                return False
    return True

print(connexe(M))