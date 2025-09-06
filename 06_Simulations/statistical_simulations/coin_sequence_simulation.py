import numpy.random as rd

# obtenir FFP

def premier2(p):
    L = []
    if rd.random() < p: # on a P 
        L.append('P')
        while rd.random() < p: # on a encore P, ce qui nous donne PP
            L.append('P')
        L.append('F') # on a un F, ce qui donne PF
        if rd.random() < p: # cela donne PPP ou PFP 
            L.append('P')
        else: # cela donne PPF ou PFF 
            L.append('F') 
        return L
    else:
        L.append('F') # on a F
        while rd.random() > p: # FF
            L.append('F')
            if rd.random() > p: # FFF
                L.append('F')
            return L
        L.append('P')  # FP
        return L


def x(p):
    L = []
    if rd.random() > p: # F
        L.append('F') 
        if rd.random() > p : #FF
            L.append('F') 
            while rd.random > p:
                L.append('F')
            L.append('P')
            return L
        else: # FP
            rd.random('P')
            while rd.random() > p: #FPF
                L.append('F')


        
