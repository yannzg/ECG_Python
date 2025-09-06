import numpy as np

M = np.array([[0, 1, 0, 1], [0, 0, 1, 0], [0, 1, 0, 0], [0, 1, 1, 0]])

def matrice_adjacence(M):
    Adj = []
    for k in range(len(M)):
        for i in range(len(M)):
            if M[k, i] != 0:
                Adj.append(M[k])
    return Adj

print(matrice_adjacence(M))