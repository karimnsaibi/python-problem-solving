vowels=('a','e','i','u','o')
input=input('Input: ')
for i in range(len(input)):
    if input[i].lower() in vowels:
        print(input[i])
        input=input[:i]+input[i+1:]
print('Output: ',input)
