greeting=input("Greeting! ")
print(greeting.lower().find("hello"))
if greeting.lower()[0] == "h":
    if greeting.lower().find("hello")>=0 : print("$0")
    else: print('$20')
else: print("$100")
