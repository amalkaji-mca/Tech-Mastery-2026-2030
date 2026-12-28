
n=int(input("Enter number of students:"))
lst=[]
for i in range(n):
    name=input("Enter student name:")
    mark=input("Enter mark scored:")
    lst.append([name,mark])
ma = [i[0] for i in lst if int(i[1]) > 80]
std=lst.copy()
std[0][1]=33
print(lst)
print(ma)
print(std)
for i in lst:
    print(f"Name:{i[0]}\nMark:{i[1]}")
