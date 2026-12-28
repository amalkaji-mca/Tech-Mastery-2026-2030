
n=int(input("Enter a limit:"))
lst=[]
for i in range(n):
    lst.append(int(input("Enter a number:")))
lst.sort()
print(lst)
search=int(input("Enter a number to search:"))
low=0
high=n-1
while low<=high:
    mid=(low+high)//2
    if lst[mid]==search:
        print("Number found at",mid)
        break
    elif search>lst[mid]:
        low=mid+1
    else:
        high=mid-1
else:
    print("Not found")