def move_all_zeros_space(arr:list):
    a=[0]*len(arr)
    i=0
    for j in range(len(arr)):
        if arr[j]!=0:
            a[i]=arr[j]
            i+=1
    return (a)
print(move_all_zeros_space([3,0,0,1,9,0,6]))

def move_all_zero_double_loop(arr:list):
    for i in range(len(arr)):
        
        for j in range(i+1,len(arr)):
                if arr[j]!=0 and arr[i]==0:
                    arr[i],arr[j]=arr[j],arr[i]
    return arr
print(move_all_zero_double_loop([3,0,0,1,9,0,6]))

def move_all_zero_two_pointer(arr:list):
    i=0
    n=len(arr)
    while (i<n and arr[i]!=0):
        i+=1
    j=i+1
    while (j<n and arr[j]==0):
        j+=1
        
    while(j<n):
        arr[i],arr[j]=arr[j],arr[i]
        while (i<n and i!=0):
                i+=1
          
        while (j<n and j==0):
                j+=1
        
    
        

            
            
            