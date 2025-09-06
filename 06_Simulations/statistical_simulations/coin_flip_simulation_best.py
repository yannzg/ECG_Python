import numpy.random as rd

def pileface(n):
    piece = ['Pile', 'Face']
    L = rd.choice(piece, n)
    for piece in L:
        print(piece)

pileface(10)

