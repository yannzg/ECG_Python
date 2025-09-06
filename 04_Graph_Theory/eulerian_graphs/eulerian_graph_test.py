import numpy as np

# M une matrice d'adjacence connexe non orienté
# Note : un graphe est eulérien s'il possède un cycle eulérien (= chaîne eulérienne fermée).
# -> TOUS LES DEGRÉS SONT PAIRS.

M = np.array([[0, 1, 0, 1], [1, 0, 1, 0], [0, 1, 0, 1], [0, 1, 1, 0]])

def eulerien(M):
    """Vérifier si le graphe associée à la matrice M est eulérien."""
    n = np.shape(M)[0]
    for i in range(n):
        S = 0
        for j in range(n):
            S += M[i, j]
        S += M[i, i]
        if S % 2 == 1:
            return False
    return True

print(eulerien(M))

