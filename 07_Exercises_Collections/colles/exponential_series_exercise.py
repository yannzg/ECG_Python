import math as ma

def somme_partielle(n):
    S = 0
    for k in range(n+1):
        S += (k+1)/(2**k + ma.factorial(k))
    return S

print(15/2* ma.exp(1/2))
print(somme_partielle(100))