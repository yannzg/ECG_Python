import numpy as np
import numpy.random as rd

def simul(n):
    blanche = 0
    rouge = 0
    noire = 0
    for i in range(n):
        X = rd.random()
        if X < 1/2: 
            blanche += 1
        elif X > 7/8:
            noire += 1
        else:
            rouge +=1 
    resultats = [blanche, rouge, noire]
 
    return resultats

print(simul(500))
    

