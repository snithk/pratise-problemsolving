#find wheather the given string is palidrom or not #
def palidrom(a:str):
    b=""
    n=len(a)
    for i in range(len(a)):
        b+=a[n-i-1]
    if b==a:
        return "palidrom string"
    else:
        return "not a palidrom string"


#two pointers
def two_poniter_palidrom(a:str):
    i=0
    j=len(a)-1
    while(i<j):
        if a[i]!=a[j]:
            return False
        else:
            i+=1
            j-=1
    return True
# print(two_poniter_palidrom("madam"))
#find the largest  substring without duplicates

def largest_substring(s:str):
    l=0
    for i in range(len(s)):
        b=""
        for j in range(i,len(s)):
            if s[j] not in b:
                b+=s[j]
            else:
                break
        if len(b)>l:
            l=len(b)
    return l
            
    
print(largest_substring("abcabcsaaa"))
#fing the largest palidromlic substring
def largest_palidromlic_substring(a:str):
    l=0
    for i in range(len(a)):
        b=""
        for j in range(i+1,len(a)):
            two_poniter_palidrom(a[i:j])
            

#find the largest commom prefix in the given 
a=['flower','flex','float']
def largest_commom_prefix(a:list):
    b=len(a[0])
    for i in range(len(b)):
        for j in a[1:]:
            if i>=len(j) or a[0][i]!=j[i]:
                return c
        else:
            c+=a[0][i]
            continue
    return c
# print(largest_commom_prefix(a))

