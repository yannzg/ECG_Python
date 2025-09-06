
eps = float(input('Saisir un réel positif eps: '))
n = 0
P = 2
while P > eps:
    n = n + 1
    P = P * 2**(1-2**n)
print(n)

def seuil(e):
    n = 0
    v = 2
    P = v
    while P > e:
        v *= 1/4
        P *= v
        n = n + 1
    return n

print(seuil(1.5))