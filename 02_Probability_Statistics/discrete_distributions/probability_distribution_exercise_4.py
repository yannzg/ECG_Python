import numpy.random as rd
import numpy as np

X = []
L = np.zeros(3) # initialisation

for k in range(500):
    x = rd.random()
    if x > 1/2:
        print("Blanche")
        X.append(1)
    elif x < 1/8:
        print("Noire")
        X.append(3)
    else:
        print("Rouge")
        X.append(2)

for i in X:
    L[i-1] = X.count(i)

print(L)
