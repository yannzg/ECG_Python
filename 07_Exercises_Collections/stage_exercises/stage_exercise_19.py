
def pluspetit1(n):
    p = 0
    while p**2 <= n:
        p += 1
    return p

print(pluspetit1(10))

import numpy as np

def pluspetit2(n):
    p = 0
    for i in range(np.sqrt(n)):
        

print(pluspetit2(10))
