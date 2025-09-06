import numpy.linalg as al
import numpy as np

A = np.array([[1,4,7],[2,5,8],[3,6,9]])
print(A)

B = np.array([[1,2,7],[2,4,8],[3,6,9]])
print(B)

Y = al.inv(B)
print(Y)

X = al.inv(A)
print(X) # matrice A non inversible