import matplotlib.pyplot as plt
import numpy as np

def f(x):
    return x + 1/4 * (2 - x**2)

X = np.arange(-10,10,0.01)
Y = f(X) 

plt.plot(X,Y, 'k')
plt.grid()
plt.show()