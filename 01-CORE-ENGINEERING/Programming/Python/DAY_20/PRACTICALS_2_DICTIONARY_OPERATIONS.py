dic={
    'maths':10,
    'ip':10,
    'formal':9,
    'ai':10,
    'lab':10
}
print(dic.keys())
print(dic.values())
print(dic.items())
total=0
large=0
for i in dic.values():
    if i>large:
        large=i
    total+=i
print(f"Total={total}")
print(f"Average={total/5}")
print(f"Highest={large}")