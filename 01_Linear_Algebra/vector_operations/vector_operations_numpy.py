import numpy as np

print("---En Compréhension---\n")
vecteurs = [x**2 for x in range(101)]
print(vecteurs)


print("\n---Avec Array---")
v1 = np.array([x**2 for x in range(101)])