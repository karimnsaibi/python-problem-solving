from emoji import *

input=input('Input: ')
emoji=input[input.find(':')+1:input.rfind(':')]
print(emojize(f'{input[:input.find(':')]} :{emoji}:{input[input.rfind(':')+1:]}',language='alias'))
