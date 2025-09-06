import matplotlib.pyplot as plt
import numpy.random as rd
import numpy as np

X = []
L = np.zeros(3) # initialisation

for k in range(500):
    x = rd.random()
    if x > 1/2:
        X.append(1)
    elif x < 1/8:
        X.append(3)
    else:
        X.append(2)

for i in X:
    L[i-1] = X.count(i)

x = range(1, 4)
n = [L[i] for i in range(0,3)]
plt.bar(x, n, color="000000", width=0.4)
plt.xlabel('Numéro')
plt.ylabel('Occurence')
plt.show()

