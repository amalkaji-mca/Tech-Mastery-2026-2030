n=int(input("Enter a limit:"))
lst=[]
for i in range(n):
    lst.append(int(input("Enter a number:")))
for i in range(n):
    for j in range(0,n-1-i):
        if lst[j]>lst[j+1]:
            lst[j],lst[j+1]=lst[j+1],lst[j]
print(lst)