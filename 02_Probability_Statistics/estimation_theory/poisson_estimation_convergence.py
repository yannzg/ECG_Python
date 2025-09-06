import numpy as np
import numpy.random as rd
import matplotlib.pyplot as plt

def X(x, n):
    return rd.poisson(x, n)

L20 = []
for k in range(20):
    L20.append(int(sum(X(5, 20))/20))

L100 = [k for k in L20]

for k in range(80):
    L100.append(int(sum(X(5, 100))/100))

ecart_L20 = [abs(k-5) for k in L20]
ecart_L100 = [abs(k-5) for k in L100]

print("\nÉcart des valeurs avec 5 :")
print(f"\tX20 {sum(ecart_L20)/20}") # écart des valeurs de L20 avec 5
print(f"\tX100 {sum(ecart_L100)/100}") # écart des valeurs de L100 avec 5

print("\nMoyenne de la liste :")
print(f"\tX20 : {np.mean(L20)}")
print(f"\tX100 : {np.mean(L100)}")


# for k in range(980):
#    L20.append(int(sum(X(5, 20))/20))
# for k in range(900):
#    L100.append(int(sum(X(5, 100))/100))

X = np.linspace(3, 7, 20)
plt.subplot(121)
plt.hist(L20, X, density=True, label='N=20')
plt.legend()

plt.subplot(122)
plt.hist(L100, X, density=True, label='N=100')
plt.legend()

plt.show()

