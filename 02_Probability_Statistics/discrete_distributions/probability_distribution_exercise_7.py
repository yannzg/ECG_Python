import numpy as np
import numpy.random as rd
import matplotlib.pyplot as plt

def simulation(p):
    lancer = rd.random()
    n = 1
    while lancer > p: 
        n += 1
        lancer = rd.random()
    return n

A = []
m = 0

for k in range(1000):
    A.append(simulation(0.7))
    m += simulation(0.7)

# print(A) # La Matrice des nombres de lancers nécessaires
print("La valeur moyenne est: " + str(m / 1000))

# X suit une loi géométrique

X = rd.geometric(0.7, 1000)
print(X)

esperance_theorique = 1 / 0.7
esperance_empirique = np.mean(X)

print(esperance_theorique)
print(esperance_empirique)


plt.hist()
plt.xlabel('Valeurs de k')
plt.ylabel('P(X = k)')
plt.show()