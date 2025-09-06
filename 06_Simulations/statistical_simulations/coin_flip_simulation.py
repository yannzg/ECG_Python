import numpy.random as rd

def pileface(n):
    L = []
    for i in range(n):
        x = rd.randint(0,2, dtype="int")
        if x == 0:
            x = 'Pile'
        else:
            x = 'Face'
        L.append(x)
    return L

print(pileface(10))