import numpy as np
import numpy.random as rd

# 1) fonction qui renvoie True si Igor gagne

def I(p):
    tour = 'Igor'
    while True:  # une seule boucle infinie pour gérer les tours
        if tour == 'Igor':
            if rd.random() < 1/3:
                return True  
            else:
                tour = 'Boris'  # Change le tour à Boris si Igor ne gagne pas
        else:  
            if rd.random() < 1 - p:
                return False  
            else:
                tour = 'Igor'  # Rechange le tour à Igor si Boris ne gagne pas

def simulation(X, p):
    L = []
    for i in range(X):
        L.append(I(p))
    x = L.count(True)
    y = L.count(False)
    return x, y

print(simulation(100000, 0.5))

print('\n---')
def B(p):
    tour = 'Boris'
    while True:
        if tour == 'Boris':
            if rd.random() < 1 - p: 
                return True
            else:
                tour == 'Igor'
        else:
            if rd.random() < 1/3:
                return False
            else:
                tour == 'Boris'

# 3)
def resultat(p):
    if I(p) == True:
        return "I"
    else:
        return "B"
    

