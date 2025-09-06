import numpy as np
import matplotlib.pyplot as plt

N = np.linspace(0, 10,200)
X = np.exp(N) + np.exp(3*N) 
Y = -np.exp(N) + np.exp(3*N)


plt.plot(X, Y)
plt.show()