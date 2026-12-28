
n=int(input("Enter a limit:"))
lst=[]
for i in range(n):
    lst.append(int(input("Enter a number:")))
search=int(input("Enter a number to search:"))
for i in range(n):
    if lst[i]==search:
        print(i)
