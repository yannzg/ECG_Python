import numpy as np
import matplotlib.pyplot as plt
import scipy.special as sp
import numpy.random as rd


def X(p, n):
    return rd.binomial(1, p, n)

Xn = (sum(X(0.4, 500)) / 500)

print(Xn)
L = []
intervalle_de_confiance = []
for k in range(100):
    L.append(float(sum(X(0.4, 500)) / 500))
    intervalle_de_confiance.append([float(((sum(X(0.4, 500)) / 500) - 1 / 10)), float(((sum(X(0.4, 500)) / 500) + 1 / 10))])
print(intervalle_de_confiance)


total = 0
for j in range(100):
    if intervalle_de_confiance[j][0] <= 0.4 <= intervalle_de_confiance[j][1]:
        total += 1

print(total)
print(total /100)

