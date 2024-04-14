vowels=('a','e','i','u','o')
input=input('Input: ')
output=''
for i in input:
    if not i.lower() in vowels: output+=i
print('Output:',output)
