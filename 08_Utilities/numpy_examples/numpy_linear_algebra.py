import numpy as np

a  = np.ones((2,3))
print(a)

b = np.full((3,2), 2)
print(b)

print("\n")
c = np.matmul(a,b)
print(c)

d = np.dot(a,b)
print(d)