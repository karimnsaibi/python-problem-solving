list={}
while True:
    try:
        item=input('').upper()
        if item in list:
            list[item]+=1
        else:
            list[item]=1
    except EOFError:
        break
dict(sorted(list.items()))
for key,values in list.items():
    print(values,key)
