import numpy as np

def g(x):
    if x >7:
        return x**2 / (x+1)
    else:
        return 0

# sans cette ligne, le programme marche pas
g = np.vectorize(g)

A = np.array([[1,9],[5,11]])
print(g(A))