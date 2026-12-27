
if __name__=="__main__":
    lst=[]
    n=int(input("Enter a limit:"))
    for i in range(n):
        mark=int(input("Enter student mark:"))
        lst.append(mark)
    m=int(input("Enter a mark:"))
    lst.append(m)
    lst[1]=int(input("Enter new mark:"))
    lst.pop(n)
    for i in range(n):
        for j in range(0,n-i-1):
            if lst[j]>lst[j+1]:
                lst[j],lst[j+1]=lst[j+1],lst[j]
    print(lst)