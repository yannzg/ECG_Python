# On dispose d’une liste L triée par valeurs croissantes, et on souhaite déterminer si
# une valeur x appartient à la liste et, si oui, renvoie un indice i tel que L[i]=x (sinon renvoie −1).

def recherche_dichotomique(L,x):
    g = 0
    d = len(L) - 1
    if x < L[g] or x > L[d]:
        return -1
    while g <= d:
        m = (g+d) // 2
        if L[m] == x:
            return m
        elif L[m] < x:
            g = m+1
        else:
            d = m-1 
    return -1

def recherche_dichotomique(L, x):
    g = 0 # Initialiser l'indice de gauche à 0 (début de la liste)
    d = len(L) - 1     # Initialiser l'indice de droite à la position du dernier élément
    if x < L[g] or x > L[d]:     # Vérifier si x est hors des limites de la liste triée L
        return -1
    while g <= d:
        m = (g + d) // 2  # Calculer l'indice du milieu
        # Vérifier si l'élément du milieu est égal à x
        if L[m] == x:
            return m  # x trouvé à l'indice m, retourner m
        # Si l'élément du milieu est plus petit que x
        elif L[m] < x:
            g = m + 1  # Ignorer la moitié gauche, ajuster g
        # Si l'élément du milieu est plus grand que x
        else:
            d = m - 1  # Ignorer la moitié droite, ajuster d
    # Si x n'est pas trouvé, retourner -1
    return -1

L =  [1, 2, 3, 4, 7, 10, 12]
x = 7
print(recherche_dichotomique(L,x))

