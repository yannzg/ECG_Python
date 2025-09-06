import numpy.random as rd
import numpy.linalg as al

i = 0 

suite = [i]

for k in range(19):
    r = rd.random()
    if i == 0:
        if r < 1/10:
            i = 2
        elif r > 6/10:
            i = 1
    elif i == 1:
        if r < 1/10:
            i = 0
        elif r > 3/10:
            i = 2
    else:
        if r < 2/10:
            i = 1
        elif r > 8/10:
            i = 0
    suite.append(i)

suite = [m + 1 for m in suite]
print(suite)