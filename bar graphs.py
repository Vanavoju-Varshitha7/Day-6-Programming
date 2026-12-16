def prev_function(l):
 res=[]
 t=[]
 for i in range(len(l)):
    while(len(t)!=0 and l[i]>l[t[-1]]):
        t.pop()
    if(len(t)==0):
        res.append(i-(-1))
        t.append(i)
    elif(len(t)>0 and l[i]<l[t[-1]]):
       
        res.append(i-t[-1])
        t.append(i)
 return res
def next_function(l):
    res=[]
    t=[]
    for i in range(len(l)):
        while(len(t)!=0 and l[i]<l[t[-1]]):
            t.pop()
        if(len(t)==0):
            res.append(i-(-1))
            t.append(i)
        elif(len(t)>0 and l[i]>l[t[-1]]):
            
            res.append(i-t[-1])
            t.append(i)
    return res
   
   

l=[2,8,4,9,5,1,6]
lst1=prev_function(l)
lst2=next_function(l)
print(lst1,lst2)
max_num=0
for i in range(len(lst1)):
   max_num=max(max_num,l[i]*(lst2[i]-lst1[i]-1))
   
print(max_num)
   