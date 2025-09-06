import numpy.random as rd

def nombrepile(n):
    L = []
    for i in range(n):
        x = rd.random()
        if rd.random() < 0.5:
            L.append('Pile')
        else:
            L.append('Face')
    return L
    

print(nombrepile(10))
element = 'Pile'
nombre_de_pile = nombrepile(10).count('Pile')
print(nombre_de_pile)


# print(nombrepile(20))
# print(nombrepile(60))
# print(nombrepile(10000))