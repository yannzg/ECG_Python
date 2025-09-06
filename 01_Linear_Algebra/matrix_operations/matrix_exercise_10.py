import numpy as np

# sans calcul matriciel

def x(n):
    return 2**(n+1) +2 *n -2

def y(n):
    return 4 - 2**(n+1) - 2*n +2*n

def z(n):
    return 1

# n = 5
# print(x(n), y(n), z(n))

# avec calcul matriciel

A = np.array([[3,1,0],[-2,0,0],[0,0,1]])
B = np.array([[0,0,-1],[0,0,2],[0,0,0]])

print(A)
print(B)

print("\nQ1a : A et B commutent")

AB = np.dot(A,B)
BA = np.dot(B,A)

print(AB)
print(BA)

print("\nQ1b : B au carré")
B2 = np.dot(B,B)
print(B2)

print("\nQ1c : C = A +B")
C = A + B
print(C)

print(C)

print("\nQ1d : A carré et A cube")
A2 = np.dot(A,A)
A3 = np.dot(np.dot(A,A),A)

print(A2)
print(A3)

print("\nQ1e : C**n")

def C(n):
    return np.array([[2**(n+1)-1,2**n-1,-n],[2-2**(n+1),2-2**n,2*n],[0,0,1]])

print(C(1))

print("\nQ2 : Wn")

def W(n):
    x = 1
    y = 1 
    z = 1
    for i in range(n):
        tmp = x
        x = 3 * x + y - z 
        y = - 2 * tmp + 2 * z
    return np.array([[x],[y],[z]])

print(W(1))
print(W(5))

# verif avec forme explicite
print("\nVerif forme explicite")
print(np.array([[x(5)],[y(5)],[z(5)]]))

def W4(n):
    x=1;y=1;z=1
    for i in range(n):
        tmp=x
        x=3*x+y-z
        y=-2*tmp+2*z
    return np.array([[x],[y],[z]])

print(W4(5))
