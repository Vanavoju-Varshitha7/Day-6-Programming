l=[13,5,7,6,10,11,20,18,19]
res=[]
t=[]
for i in range(len(l)):
    while(len(t)!=0 and l[i]>l[t[-1]]):
        t.pop()
    if(len(t)==0):
        res.append(i-(-1))
        t.append(i)
    elif(len(t)>0 and l[i]<l[t[-1]]):
        t.append(i)
        res.append(i-t[-1])
print(res)