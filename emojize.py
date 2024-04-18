from emoji import *

def error_raiser(input):
    if 'Python' in f'Python is :{input}:':
        raise ValueError

input=input('Input: ')
'''print(emojize(f'Python is :{input}:'))
print(emojize(f'Python is :{input}:',language='alias'))'''
error_raiser(input)
