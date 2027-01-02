sent=input("Enter a sentence:")
dic={}
for i in sent.split():
    c=0
    for j in sent.split():
        if i==j:
            c+=1
    dic[i]=c
print(dic)