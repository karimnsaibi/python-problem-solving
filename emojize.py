from emoji import *

input=input('Input: ')
emoji=input[input.find(':')+1:input.rfind(':')]
input=input.replace(':'+emoji+':','')
print(emojize(f'{input} :{emoji}:',language='alias'))
