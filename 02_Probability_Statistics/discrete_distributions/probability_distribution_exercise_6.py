import matplotlib.pyplot as plt
import numpy.random as rd
import numpy as np

L = np.zeros(6)
Z = []

for k in range(1000):
    X = rd.random()
    if X < 12/36:
        Z.append(1)
    elif X < 18/36:
        Z.append(2)
    elif X < 24/36:
        Z.append(3)
    elif X < 28/36:
        Z.append(4)
    elif X < 32/36:
        Z.append(5)
    else:
        Z.append(6)

for k in Z:
    L[k-1] = Z.count(k)

print(L)

c = [1, 3, 5, 6]

plt.hist(Z, c, width=0.4)
plt.box()
plt.show()