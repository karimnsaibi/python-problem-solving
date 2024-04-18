import random


def main():
    ...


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
        return random.randint()


if __name__ == "__main__":
    main()
