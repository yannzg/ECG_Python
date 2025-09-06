
def est_libre(T, g):
    x = len(T)
    for i in range(x):
        if g > T[i]:
            pass
        else:
            T.insert(i, g)
            return i

def est_libre2(T,g):
    for k in range(len(T)):
        if T[k] <= g:
            return k
    return -1

def minimisation(I):
    S = [ [I[0]] ]
    T = [ I[0][1]] # heure de fin du cours 1
    for k in range(len(I)):
        if est_libre2(T, I[k][0] ) == -1:
            S.append(I[k])
        else:
            S[est_libre2(T, I[k][0])].append(I[k])
            T[est_libre2(T, I[k][0])] = I[k][1]

    return (S, len(S))





