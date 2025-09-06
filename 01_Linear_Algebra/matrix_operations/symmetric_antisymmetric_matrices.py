import numpy as np

def TestS(M):
    if np.array_equal(np.transpose(M), M):
        return True
    else:
        return False
    
print("\nMATRICE SYMETRIQUE")
S = np.array([[1,-2],[-2,0]])
print(TestS(S))

def TestAS(M):
    if np.array_equal(-M, np.transpose(M)):
        return True

print("\nMATRICE ANTISYMETRIQUE")
AS = np.array([[0,-2,3],[2,0,1],[-3,-1,0]])
print(TestAS(AS))
