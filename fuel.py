def main():
    gauge(convert(input('Fuel: ')))

def convert(fraction):
    try:
        x,y=fraction.split('/')
        if int(x)>int(y): raise ValueError()
        return round(int(x)/int(y)*100,0)
    except (ValueError, ZeroDivisionError):
        pass


def gauge(fuel):
    if fuel>=0.99:
        print('F')
    elif fuel<=0.1:
        print('E')
    else:
        print(f'{int(fuel)}%')


if __name__ == "__main__":
    main()
