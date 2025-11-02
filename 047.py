from math import *
def cp(n):
    
    can = isqrt(n)
    
    if can * can == n:
        
        return True
    

n= int(input())

if cp(n):
    
    print('Yes')

else:

    print('No')