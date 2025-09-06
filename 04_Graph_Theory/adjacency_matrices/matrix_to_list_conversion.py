import numpy as np

M = np.array([[0, 1, 0, 1], [0, 0, 1, 0], [0, 1, 0, 0], [0, 1, 1, 0]])

def matrix_to_list(M):
    Adj = []
    for k in range(len(M)):
        L = []  # sous-liste vide 
        for i in range(len(M)):
            if M[k, i] == 1: 
                L.append(i+1)
        Adj.append(L)
    return Adj

print(matrix_to_list(M))