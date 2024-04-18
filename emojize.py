from emoji import *

def error_raiser(input):
    if 'Python' in emojize(f'Python is :{input}:'):
        raise ValueError

input=input('Input: ')
'''print(emojize(f'Python is :{input}:'))
print(emojize(f'Python is :{input}:',language='alias'))'''
try:
    print(emojize(f'Python is :{input}:'))
except error_raiser(input):
    print(emojize(f'Python is :{input}:',language='alias'))
