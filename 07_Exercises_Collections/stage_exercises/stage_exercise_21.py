import numpy.random as rd
import numpy as np

n = int(input("Saisissez un entier naturel non nul: "))

resultats = []
for i in range(1000):
    X = rd.binomial(n, 0.5)
    if X != 0:
        resultats.append(X)
    else:
        Y = rd.randint(1, n + 1)
        resultats.append(Y)

moyenne = sum(resultats)/1000
print(moyenne)

esperance = np.mean(resultats) # même résultat, plus rapide
print(esperance)

