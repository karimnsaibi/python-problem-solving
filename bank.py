def main():
    print(f'${value(input("Greeting! "))}')


def value(greeting.lower().strip()):
    greeting=greeting.lower().strip()
    if greeting[0] == "h":
        if (greeting.find("hello")) >=0 : return 0
        else: return 20
    else: return 100


if __name__ == "__main__":
    main()
