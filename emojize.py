from emoji import *
try:
    input=input('Input: ')
    print(emoji.emojize(f'Python is :{input}:'))
except:
    print(emoji.emojize(f'Python is :{input}:', language='alias'))
