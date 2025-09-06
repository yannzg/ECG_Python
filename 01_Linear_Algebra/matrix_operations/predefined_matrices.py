import numpy as np

print("Vecteur à n composantes toutes égales à 1\n")
one = np.ones(5)
print(one)

print("Vecteur à n lignes m colonnes et coeff = 1\n")
ones = np.ones((5,10)) # n=5, m=10
print(ones)

print("Vecteur à n composantes toutes égales à 0\n")
zero = np.zeros(10)
print(zero)

print("Matrice à n ligne m colonnes coeff = 1\n")
zeros = np.zeros((10,20))
print(zeros)

print("Matrice à n ligne m colonnes dont tous les coeff sont nuls sauf diagonale\n")
eye = np.eye(10, 11)
print(eye)