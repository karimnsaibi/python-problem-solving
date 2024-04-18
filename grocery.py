list={}
while True:
    try:
        item=input('').upper
        if item in list.items():
            list[item]+=1
        else:
            list[item]=1
    except EOFError:
        break
'''for key,values in list.items():
    print(values,key)'''
print(list)
