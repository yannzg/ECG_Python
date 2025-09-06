import numpy.random as rd

A = rd.randint(1, 7, 300)

X = list(A)

# Exhaustif

for k in X:
    a = X.count(1)
    b = X.count(2)
    c = X.count(3)
    d = X.count(4)
    e = X.count(5)
    f = X.count(6)
    
L =[ a,b,c,d,e,f]
print(L)

# Avec Boucle

Z = list(A)
Y = []

for k in range(1,7):
    Y.append(Z.count(k))

print(Y)
    
