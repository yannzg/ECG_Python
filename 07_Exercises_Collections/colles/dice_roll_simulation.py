import numpy as np
import numpy.random as rd

def X():
    x = rd.random()
    if x > 3/4:
        return 1
    elif x < 1/4:
        return 2
    else:
        return 3
    
def tirage(n):
    L = []
    for k in range(n):
        L.append(X())
    x = L.count(1)
    y = L.count(2)
    z = L.count(3)
    print(x, y, z)
    return L

def tirages2(n):
    L2 = []
    for k in range(n):
        L2.append(X())
    x = L2.count(1)
    y = L2.count(2)
    z = L2.count(3)
    L3 = [x, y, z]
    for index, g in enumerate(L3, start=1):  # Commence à 1 pour correspondre aux numéros
        print(f"Il y a {g} fois le numéro {index}")

    return L2

print(tirage(100))