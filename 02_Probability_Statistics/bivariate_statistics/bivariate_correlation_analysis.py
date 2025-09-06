import numpy as np
import matplotlib.pyplot as plt

X = [k for k in range(2002, 2010)]
X = np.array(X)
Y = [11.63, 11.55, 11.57, 11.63, 12.58, 12.76, 12.93, 13.07]
Y = np.array(Y)

plt.scatter(X, Y)

print(np.var(X, ddof=0), np.var(Y, ddof=0))

print(np.cov(X,Y, bias=True)[0,1])
print(np.mean(X*Y) - np.mean(X)*np.mean(Y))

print(np.corrcoef(X,Y)[0,1])
print(np.cov(X,Y, bias=True)[0,1] / (np.std(X, ddof=0) * np.std(Y, ddof=0)))