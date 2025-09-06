import numpy as np

# à partir d'une liste d'adjacence, construire la matrice d'adjacence de la matrice

def mat_adjacence(L):
    n = len(L)
    M = np.zeros((n, n))
    for i in range(n):
        for x in L:
            M[i, x - 1] += 1
    return M

