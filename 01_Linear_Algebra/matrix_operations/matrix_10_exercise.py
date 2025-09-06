# Consigne
# Ecrire un programme Python permettant de créer une matrice A carrée de taille 10 dont
# tous les coefficients sont nuls sauf les coefficients de la diagonale et de la dernière colonne,
# tous égaux à 2.
# Compléter le programme pour calculer A7

import numpy as np

A = np.zeros((10,10))
for i in range(10):
    A[i,i] = 2
    A[i,9] = 2
print(A)

# A7
print("\nA7")
B = A
for k in range(6):
    B = np.dot(B,A)
    A = A
print(B)

# A7 v2
print("\nA7 avec linalg")
import numpy.linalg as lg

A = lg.matrix_power(A,7)
print(A)