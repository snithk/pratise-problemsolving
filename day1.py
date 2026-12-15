# gcf of the number
def  gcf(a:int,b:int):
    mul=1
    for i in range(1,min(a,b)):
        if (a%i==0 and b%i==0):
            mul=i
    return mul
def lcm(a:int,b:int):
    mul=1
    for i in range(1,min(a,b)):
            if (a%i==0 and b%i==0):
                mul=i
    lcm1=(a*b)//mul
    return lcm1
def binary_to_decimal(a:int):
    d=0
    c=str(a)
    
    for i in range(len(c)):
        mul=int(c[i])*(2**(len(c)-i-1))
        d+=mul
    return int(d)

def decimal_to_binary(a:int):
    d=""
    while(a>0):
        c=a%2
        d=str(c)+d 
        a=a//2
    return d

    
    