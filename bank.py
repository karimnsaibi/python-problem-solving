def main():
    print(f'${value(input("Greeting! "))}')


def value(greeting):
    if greeting.lower().strip()[0] == "h":
        if (greeting.lower().find("hello")) >=0 : return 0
        else: return 20
    else: return 100


if __name__ == "__main__":
    main()
