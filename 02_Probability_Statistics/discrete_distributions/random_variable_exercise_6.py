import numpy.random as rd

def six():
    if rd.random() < 1/6:
        return True
    else:
        return False
    
def jeu():
    dé1 = 0; dé2 = 0
    n = 0
    while dé1 != 6 or dé2 != 6:
     if dé1 !=  6 and six():
          dé1 = 6
     if dé2 != 6 and six():
         dé2 = 6    
     n += 1
     return n 
    
def jeu2():
    dé1 = 0; dé2 = 0
    n = 0
    while dé1 != 6 or dé2 != 6:
     if dé1 !=  6:
          if six():
               dé1 = 6
     if dé2 != 6:
          if six():
               dé2 = 6    
     n += 1
     return n
    
def jeu3():
    dé1 = 1; dé2 = 0
    n1 = 1; n2 = 1
     while dé1 != 6 or dé2 !=6:
          if dé1 != 6:
               if six():
                    dé1 = 6
               else:
                    n1 += 1
          if dé2 != 6:
               if six():
                  dé2 = 6
               else:
                  n2 += 1
     return max(n1, n2)

def lgn(n):
    S = 0
    for i in range(n):
        S += jeu()
     return [S/n, 96/11]
    
n = int(input())
print(lgn(n))