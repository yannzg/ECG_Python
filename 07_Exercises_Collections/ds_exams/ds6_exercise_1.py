import matplotlib.pyplot as plt
import numpy as np

def phi(x):
    return (x * np.log(x) - 1)/x

X = np.arange(0,10, 0.01)
Y = phi(X)

plt.plot(X,Y,'k', label='y=phi(x)')
plt.plot([0,0], [-100,10], 'r', label="asymptote verticale x = 0")
plt.legend()
plt.grid()
plt.show()


