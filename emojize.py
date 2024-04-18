from emoji import *

input=input('Input: ')
emoji=input[input.find(':')+1:input.rfind(':')]
print(emoji)
input=input.replace(':'+emoji+':','')
print(input)
print(emojize(f'Output: {input} :{emoji}:',language='alias'))
