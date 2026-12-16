arr=[1,2,1,3,4,3,3,4,2,1,2]
d={}



for i in arr:
    d[i]=d.get(i,0)+1
print(d)
res=[-1]*len(arr)
stack=[]
for j in range(len(arr)):
    while(stack and d[arr[j]]> d[arr[stack[-1]]]):
        result=stack.pop()
        res[result]=arr[j]
    
    stack.append(j)
print(res)
