import numpy.random as rd

def experience(n, N):
    X = rd.randint(1,n+1)
    for i in range(N-1):
        Y = rd.randint(1,7)
        if Y > X:
            X = Y
    return X

def esperance(n, N):
    S = 0
    for k in range(1, n):
        S += (k/n)**N
    return n - S

def lgn(p, n, N):
    S = 0
    for i in range(p):
        S += experience(n, N)
    return [S/p, esperance(n,N)]

