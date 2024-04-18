from emoji import *

def error_raiser(input):
    if 'Python' in emojize(f'Python is :{input}:'):
        raise ValueError

input=input('Input: ')
print(emojize(f'Python is :{input}:'))
print('\n\n---------------------------------------------------------------------------------\n\n')
print(emojize(f'Python is :{input}:',language='alias'))
'''try:
    print(emojize(f'Output: :{input}:'))
except error_raiser(input):
    print(emojize(f'Output: :{input}:',language='alias'))'''
