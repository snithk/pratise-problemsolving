#remove duplicates in the array
def remove_duplicate(a:list):
    d=[]
    for i in a:
        if i not in d:
            d.append(i)
    return d 
print(remove_duplicate([1,2,1,2,1,2,12]))

def second_smallent_number_in_the_array(a:list):
    l=float('-inf')
    s=float('-inf')
    for i in a:
        if i>l:
            s=l
            l=i 
        elif i>s and l!=l:
            s=i 
    return s
print(second_smallent_number_in_the_array([1,2,3,4]))
#a=number of rows
def pascal_triangle(a):
    arr=[1]
    print(arr)
    i=1
    while(i<a):
        row=[1]
        j=0
        while(j<len(row)-1):
            d=arr[j]+arr[j+1]
            row.append(d)
            j+=1
        row.append(1)
        print(row)
        arr=row
        i+=1
    return 
print(pascal_triangle(5))
    

            