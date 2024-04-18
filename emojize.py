from emoji import *

input('Input: ')
emoji=input[input.find(':')+1:input.rfind(':')]
print(emojize(f'Output: {emoji}:',language='alias'))
