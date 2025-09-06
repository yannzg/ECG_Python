from scipy.integrate import odeint
import matplotlib.pyplot as plt
import numpy as np

A = np.array([[-17, -3], [3, -7]])
t = np.linspace(0, 4, 10000)
Xa = np.array([0, 3])
Xb = np.array([0, -3])
Xc = np.array([2, 1])
Xd = np.array([-2, 2])
Xe = np.array([-3, 1])
Xf = np.array([1, -3])

def syst(X, t):
    return np.dot(A, X)

Ma = odeint(syst, Xa, t)
Mb = odeint(syst, Xb, t)
Mc = odeint(syst, Xc, t)
Md = odeint(syst, Xd, t)
Me = odeint(syst, Xe, t)
Mf = odeint(syst, Xf, t)


plt.figure(1)
plt.title("Système a")
plt.plot(Ma[:,0], Ma[:,1])

plt.figure(2)
plt.title("Système b")
plt.plot(Mb[:,0], Mb[:,1])


plt.figure(3)
plt.title("Système c")
plt.plot(Mc[:,0], Mc[:,1])

plt.figure(4)
plt.title("Système d")
plt.plot(Md[:,0], Md[:,1])

plt.figure(5)
plt.title("Système e")
plt.plot(Me[:,0], Me[:,1])

plt.figure(6)
plt.title("Système f")
plt.plot(Mf[:,0], Mf[:,1])

plt.show()