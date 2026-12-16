l=[10,4,5,90,120,80]
i=0
res=[0]*len(l)
count=0
while(i<=len(l)):
    for j in range(i+1,-1,-1):
      if(l[j]<l[i]):
        count+=1
      else:
        break
    print(count+1)
    i+=1
    