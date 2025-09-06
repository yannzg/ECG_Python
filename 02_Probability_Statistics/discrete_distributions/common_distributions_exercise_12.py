import numpy.random as rd

def X(n):
    U = rd.randint(1, n + 1)
    V = rd.randint(1, U + 1)

    return V 

def lgn(n, p):
    S = 0
    for i in range(p):
        S += X(n)
    return [S/p, (n+3)/4]

n = 1000
p = 40

print(lgn(n,p))

