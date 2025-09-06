import numpy as np 

A = np.array([[np.log(1), np.log(5)], [np.log(9),np.log(11)]])
print(A)

def f(n):
    return np.log(n)

B = np.array([[f(1), f(5)], [f(9), f(11)]])
print(B)

print("Autre méthode")
A2 = np.array([[1,9],[5,11]])
A2 = np.log(A2)
print(A2)
