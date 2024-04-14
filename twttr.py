vowels=('a','e','i','u','o')
input=input('Input: ')
for i in range(len(input)):
    print(input[i])
    if input[i].lower() in vowels: input=input[:i]+input[i+1:]
print('Output: ',input)
