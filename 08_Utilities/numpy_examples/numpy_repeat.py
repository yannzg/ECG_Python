import numpy as np

arr = np.array([[1,2,3]])
r1 = np.repeat(arr, 3, axis=0)
print(r1)

print("\n")
Y = np.repeat(3,4)
print(Y)


print("\n")
Z = np.array([[3,4], [5,6]])
print(np.repeat(Z, 2, axis=0))
