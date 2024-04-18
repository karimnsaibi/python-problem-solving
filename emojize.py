from emoji import *
try:
    input=input('Input: ')
    print(emojize(f'Python is :{input}:'))
except:
    print(emojize(f'Python is :{input}:', language='alias'))
