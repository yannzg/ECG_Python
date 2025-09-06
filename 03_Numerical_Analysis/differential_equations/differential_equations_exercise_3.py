from scipy.integrate import odeint
import matplotlib.pyplot as plt
import numpy as np

A = np.array([[3, 2], [-1, 5]])
B = np.array([[0, 0, 1], [1, 2, 0], [-8, 0, 0]])
t = np.linspace(0, 1, 1000)
X0 = np.array([5, 8])
X1 = np.array([-3, 0])

def syst1(X, t):
    return np.dot(A, X)

def syst2(X, t):
    return np.dot(A, X)

M1 = odeint(syst1, X0, t)
M2 = odeint(syst2, X1, t)

def syst3(X, t):
    return np.dot(B, X)

X2 = np.array([8, -1, 0])
M3 = odeint(syst3, X2, t)


plt.figure(1)
plt.title("Système 1")
plt.plot(M1[:,0], M1[:,1], 'r')

plt.figure(2)
plt.title("Système 2")
plt.plot(M2[:,0], M2[:,1], 'g')

plt.figure(3)
plt.title("Système 3")
for k in range(3):
    plt.plot(t, M3[:, k])

plt.show()