from scipy.integrate import odeint
import matplotlib.pyplot as plt
import numpy as np


t = np.linspace(-10, 10, 10000) # subdivision de [t0, tp] avec 10000 réels
y0 = 0 # condition initiale

def f1(y, t):
    return 2*y

def f2(y, t):
    return 8*y -3*t

def f3(y, t):
    return -3*y + np.exp(t)

sol1 = odeint(f1, y0, t)
sol2 = odeint(f2, y0, t)
sol3 = odeint(f3, y0, t)

plt.figure(1)
plt.plot(t, sol1, 'r')

plt.figure(2)
plt.plot(t, sol2, 'g')

plt.figure(3)
plt.plot(t, sol3, 'b')
plt.show()