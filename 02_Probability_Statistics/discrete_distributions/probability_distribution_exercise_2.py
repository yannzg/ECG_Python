import numpy.random as rd

A = rd.binomial(100, 0.01, 200)

L = []
for x in A:
    L.append(x)

Z = list(A) # transtypage

print(Z)

print(L.count(2))


