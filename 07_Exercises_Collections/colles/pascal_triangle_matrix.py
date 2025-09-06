import numpy as np

n = int(input('Saisir un entier naturel non nul: '))

T = np.eye(n+1, n+1)
T[:,0] = np.ones(n+1)
for i in range(2, n+1):
    for j in range(1, i):
        T[i,j] = T[i-1, j-1] + T[i-1, j]

print(T)

n = int(input('Saisir un entier naturel non nul: '))

# Crée une matrice identité de taille (n+1)x(n+1).
# np.eye crée une matrice identité avec des 1 sur la diagonale et des 0 ailleurs.
T = np.eye(n+1, n+1)

# Remplit la première colonne de la matrice avec des 1.
# Ceci est réalisé en sélectionnant la colonne 0 (la première colonne) et en affectant des 1 à toutes ses lignes.
T[:,0] = np.ones(n+1)

# Boucle pour remplir la matrice selon une logique spécifique (semblable au triangle de Pascal)
# i parcourt de 2 à n (inclus) car le remplissage commence à la 3ème ligne de la matrice
# (en tenant compte que l'indexation commence à 0).
for i in range(2, n+1):
    # j parcourt de 1 à i-1 pour remplir les éléments au-delà de la première colonne et sous la diagonale principale.
    for j in range(1, i):
        T[i,j] = T[i-1, j-1] + T[i-1, j]  # chaque nombre est la somme des deux nombres directement au-dessus


print(T)
