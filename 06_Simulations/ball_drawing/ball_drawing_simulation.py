import numpy.random as rd

L1 = ['B','B','B','N','N','N','N']   

def experience4():
    x = rd.choice(L1)
    if x == 'B':
        return 0
    else:
        return 1


L2 = ['B','B','B','N','N','N']   


L3 = ['B','B','N','N','N','N']   


print(experience4(), print())