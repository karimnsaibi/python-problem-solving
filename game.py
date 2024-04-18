from random import *

def prompt(mssg):
    while True:
        try:
            n=int(input(mssg))
            if n<1:
                raise ValueError
            else:
                return n
        except:
            pass

n=prompt('Level: ')
num=randint(1,n)
while True:
    guess=prompt('Guess: ')
    if guess<num:
        print('Too small!')
    elif guess>num:
        print('Too large!')
    else:
        print('Just right!')
        break
