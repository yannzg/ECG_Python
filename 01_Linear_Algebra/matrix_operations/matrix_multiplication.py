import numpy as np

A = np.array([[1,2,3],[4,5,6]])
B = np.array([[0,1,0],[2,-6,9],[5,1,0]])

print(A)
print(B)

print("---Produit Matriciel de A et de B---")
P = np.dot(A,B)
print(P)