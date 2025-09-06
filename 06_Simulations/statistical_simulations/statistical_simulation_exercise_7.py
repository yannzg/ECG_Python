import numpy.random as rd

# Q1
def X():
    x = rd.random()
    if x < 1/4:
        return 1
    elif x < 1/2:
        return 2
    else:
        return 3


# Q2

def tirages(n):
    L = []
    for i in range(n):
        L.append(X())
    # x = L.count(3)
    return L #, x

# print(tirages(10))


# Q3

def tirages2(n):
    L2 = []
    for k in range(n):
        L2.append(X())
    x = L2.count(1)
    y = L2.count(2)
    z = L2.count(3)
    L3 = [x, y, z]
    for index, g in enumerate(L3, start=1):  # Commence à 1 pour correspondre aux numéros
        print(f"Il y a {g} fois le numéro {index}")

    return L2

print(tirages2(10))

# Q4 
print("\n\n\n")
def premierefois():
    L = [] 
    while not (1 in L and 2 in L and 3 in L):
        L.append(X())
    return L

print(premierefois())