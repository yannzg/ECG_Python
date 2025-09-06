import numpy as np

A = np.ones((3,3))
print(A)

print("\nModif")
A[:,1] = np.array([0,0,0])
print(A)

# on utilise un array pour modifier une ligne/colonne d'une matrice

