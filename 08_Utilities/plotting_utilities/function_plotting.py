import matplotlib.pyplot as plt
import numpy as np 

def f(x):
    return (x-np.floor(x)) ** 2

X = np.arange(-5,5,0.01)

Y = f(X)

plt.plot(X,Y)
plt.show()

plt.figure()

def g(x):
    return(n-np.floor(x))**2

n = int(input("saisir un entier naturel n"))

for i in range(-n,n):
    X = np.arange(i,i+1,0.01)
    Y = g(X)
    plt.plot(X,Y,'k')

plt.grid()
plt.axis('equal')
plt.show()