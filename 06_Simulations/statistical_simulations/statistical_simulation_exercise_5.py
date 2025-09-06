import numpy.random as rd

def premier(p):
    compteur = 2 # je fais au moins deux lancers
    if rd.random() < p: # on obtient pile
        while rd.random() < p:
            compteur += 1
    else:
        while rd.random() > p:
            compteur += 1
            
        



print(premier(0.5))
# print(premier(0.3))
# print(premier(0.01))
# print(premier(0.0001))