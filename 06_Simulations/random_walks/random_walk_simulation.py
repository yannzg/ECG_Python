import numpy.random as rd
import numpy.linalg as al

i = 2
marche = [i]

for k in range(1):
    r = rd.random()
    if i == 2:
        if r < 1/8:
            i = 0
        elif r > 7/8: 
            i = 1
    elif i == 1:
        if r > 5/6:
            i = 2
        elif r < 1/3:
            i = 0
    else: # i == 0
        if r < 1/10:
            i = 1
        elif r > 9/10:
            i = 2
    marche.append(i)


update_marche = [m+1 for m in marche]
print(update_marche)
