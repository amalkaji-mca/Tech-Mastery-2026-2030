lst=[]
for i in range(10):
    lst.append(int(input("Enter a number:")))
lst.append(8)
lst.append(5)
lst.remove(3)
print(lst)
print(len(lst))
print(sum(lst))
print(max(lst))
print(min(lst))
lst.sort()
print(lst)