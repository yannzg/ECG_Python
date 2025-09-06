import numpy.random as rd

def nombrepile(n):
    compteur = 0
    for i in range(n):
        if rd.random() < 0.5:
            compteur+=1
    return compteur

print(nombrepile(2000))