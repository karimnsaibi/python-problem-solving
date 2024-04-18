from emoji import *

input=('Input: ')
emoji=input[input.find(':')+1:input.rfind(':')]
input=input.replace(emoji,'')
print(emojize(f'Output: {input} :{emoji}:',language='alias'))
