import numpy as np

X = np.zeros((5,5))

X[0,:] = 1
X[-1,:] = 1
X[:,0] = 1
X[:,-1] = 1
X[2,2] = 9
print(X)


# other option
print("\n")

Y = np.ones((5,5))
Y[1:-1,1:-1] = 0
Y[2,2] = 9
print(Y)