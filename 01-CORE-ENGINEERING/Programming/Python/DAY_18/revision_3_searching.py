n=int(input("Enter a limit:"))
lst=[]
for i in range(n):
    lst.append(int(input("Enter a number:")))
search=int(input("Enter number to search:"))
f=0
for i in range(n):
    if lst[i]==search:
        print("Number found at index",i)
        f=1
        break
if f==0:
    print("Not found")
for i in range(n):
    for j in range(0,n-1-i):
        if lst[j]>lst[j+1]:
            lst[j],lst[j+1]=lst[j+1],lst[j]
low=0
high=n-1
while low<=high:
    mid=(low+high)//2
    if lst[mid]==search:
        print("Number found at index",mid)
        break
    elif lst[mid]<search:
        low=mid+1
    else:
        high=mid-1
else:
    print("Not found")