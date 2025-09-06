# exo 3 DS proba infini

import numpy.random as rd 

def S():
    x = rd.randint(1,7)
    y = rd.randint(1,7)
    return x + y

print(S())

def cinqavantsept():
    z = S()
    while S() != 5 and S()!= 7: 
        z = S()
        if z == 5:
            return True
        else:
            return False
        
print(cinqavantsept())


def kgn(n):
    S = 0
    for i in range(n):
        if cinqavantsept():
            S += 1
    return S/n

print(kgn(10000))