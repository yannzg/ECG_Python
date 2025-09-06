import numpy.random as rd

# avec les probas

def experience4():
    L = []
    if rd.random() < 3/7: # boule blance premier tirage
        L.append(1)
        if rd.random() < 2/6: # boule blance au deuxieme tirage
            L.append(1)
        else: 
            L.append(0)
    else:
        L.append(0)
        if rd.random() < 1/2: # boule blance au deuxieme tirage
            L.append(1)
        else: 
            L.append(0)
    return L

print(experience4())