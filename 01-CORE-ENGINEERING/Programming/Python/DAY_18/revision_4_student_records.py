lst=[]
for i in range(5):
    name=input("Enter name:")
    age=int(input("Enter age:"))
    mark=int(input("Enter mark:"))
    lst.append([name,age,mark])
print(lst)
for i in lst:
    print("Name:",i[0])
    print("Age:",i[1])
    print("Mark:",i[2])
std=[i[0] for i in lst if int(i[2])>80]
print(std)