import numpy as np

A = np.array([[1,4,2,7],[-1,2,-2,5],[2,0,8,1]])
print("\nMatrice A :")
print(A)

# format de la matrice A

format = np.shape(A)
print("\nLe format de la matrice A est " + str(format) + ".\n")

deuxieme_ligne = A[1,:]
print(deuxieme_ligne)

troisieme_colonne = A[:,2]
print(troisieme_colonne)

A23 = A[1,2]
print("Le coefficient à la ligne 2 et colonne 3 est " + str(A23) + ".")

diagonale = np.diag(A)
print(diagonale)