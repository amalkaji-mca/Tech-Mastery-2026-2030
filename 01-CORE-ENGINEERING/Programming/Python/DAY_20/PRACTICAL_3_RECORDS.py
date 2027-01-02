std={
    'std1':{
        'name':'Amal',
        'mark':9.27   
    },
    'std2':{
        'name':'Adhith',
        'mark':9.5
    },
    'std3':{
        'name':'Vaishnav',
        'mark':9.02
    }
}
print(f"Student 1: {std['std1']}")
print(f"Student 2: {std['std2']}")
print(f"Student 3: {std['std3']}")
total=0
large=0
name=''
for i in std.values():
    if i['mark']>large:
        large=i['mark']
        name=i['name']
    total+=i['mark']
print(f"Total={total}")
print(f"Average={total/3}")
print(f"Highest={large} for : {name}")