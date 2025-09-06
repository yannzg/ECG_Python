import numpy.random as rd
import numpy as np

def Y(l):
    X = rd.poisson(l)
    if X % 2 == 0:
        return X/2
    else:
        return 0

def esperanceY(l):
    return (l / 4) * (1 - np.exp(-2 * l))

def lgn(n, l):
    S = 0
    for k in range(n):
        S += Y(l)
    return [S/n, esperanceY(l)]

print(lgn(10000, 1 / np.pi))