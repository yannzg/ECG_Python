def pascal(n):
    L = [[1], [1,1]]
    for i in range(2, n+1):
        L.append((i+1)*[1])
        for k in range(1,i):
            L[i][k] = L[i-1][k-1]+ L[i-1][k]
    return L

T = pascal(10)
for i in range(11):
    print(T[i])

# Triangle de Pascal avec listes

def pascal(n):
    L = [[1], [1, 1]]  # Initialiser L avec les deux premières lignes du triangle de Pascal
    for i in range(2, n + 1):  # Itérer de 2 à n pour créer les lignes supplémentaires
        L.append((i + 1) * [1])  # Commencer chaque nouvelle ligne avec des 1s
        for k in range(1, i):  # Itérer pour remplir les valeurs internes de la ligne
            L[i][k] = L[i - 1][k - 1] + L[i - 1][k]  # Calculer les valeurs internes
    return L  # Retourner le triangle de Pascal complet

T = pascal(10)  # Générer le triangle de Pascal jusqu'à la 10ème ligne
for i in range(11):  # Itérer sur chaque ligne du triangle, mais cela causera une erreur pour i = 10
    print(T[i])  # Afficher la ligne, cela causera une erreur pour i = 10
