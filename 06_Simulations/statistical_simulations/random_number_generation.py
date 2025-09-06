import numpy.random as rd

def alea10():
    L = []
    for i in range(10):
        x = rd.random()
        L.append(x)
    return L

print(alea10())
