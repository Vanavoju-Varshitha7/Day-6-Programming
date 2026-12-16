s=input()
pos=int(input())
stack=[]
for i in range(pos,len(s)):
    if(s[i]=='['):
        stack.append(s[i])
    elif(s[i]==']'):
        stack.pop()
    if(len(stack)==0):
        break 
print(i)