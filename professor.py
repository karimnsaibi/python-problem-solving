import random


def main():
    for _ in range(10):
        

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
        return random.randint(10**(level-1),(10**level)-1)


if __name__ == "__main__":
    main()
