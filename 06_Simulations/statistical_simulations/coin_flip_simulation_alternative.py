import numpy.random as rd

def pileface(n):
    L = []
    for i in range(n):
        x = rd.random()
        if x < 0.5:
            L.append('Pile')
        else:
            L.append('Face')
    return L

print(pileface(10))