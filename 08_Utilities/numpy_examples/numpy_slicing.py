import numpy as np

a = np.array([[1,2,3,4,5,6,7],[8,9,10,11,12,13,14]])
print(a)

print(a.shape)

# Get a specific element: [r, c]
print(a[1,5])

# negative indexing
print((a[1,-2]))
print("\n")

# Get a specific row
print(a[0,:])
print(a[:,2])

# Getting a little more fancy [startindex:endindex:stepsize]
print("\n")
print(a[0,1:6:2])

print("\n")

a[1,5] = 20
print(a)

print("\n")
a[:,4] = 5
print(a)

print("\n")
z = np.eye(8)
print(z)

print("\n")
c = np.array([[[1,2], [3,4]], [[5,6], [7,8]]])
print(c)
print(c.ndim)

print(c[0,1,1])

print("\n")
X = np.ones((4, 2, 2), dtype='int32')
print(X)