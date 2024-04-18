import random


def main():
    level=get_level()
    score=0
    for _ in range(10):
        x=generate_integer(level)
        y=generate_integer(level)
        z=True
        for i in range(3):
            try:
                result=int(input(f'{x} + {y} = '))
                if result == x + y:
                    score+=1
                    z=False
                    break
                else:
                    raise ValueError
            except:
                print('EEE')
        if z:
            print(f'{x} + {y} = {x+y}')
    print(f'Score: {score}')

def get_level():
    while True:
        try:
            n=int(input('Level: '))
            if not n in(1,2,3):
                raise ValueError
            else:
                return n
        except:
            pass

def generate_integer(level):
    if not level in(1,2,3):
        raise ValueError
    else:
        if level==1:
            x=1
        else:
            x=0
        return random.randint(10**(level-1)-x,(10**level)-1)


if __name__ == "__main__":
    main()
