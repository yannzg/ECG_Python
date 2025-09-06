
def rendu_monnaie(prix, somme):
    x = somme - prix 
    L = [1,2,5,10,20,50,100,200,500]
    L.reverse()
    P = []
    i = 0
    while x > 0 and i < len(L):
        while x >= L[i]:
            x -= L[i]
            P.append(L[i])
        i += 1
    return P

print(rendu_monnaie(5, 100)) 
