def main():
    print(gauge(convert(input('Fuel: '))))

def convert(fraction):
    x,y=fraction.split('/')
    if int(x)>int(y): raise ValueError
    elif int(y)==0: raise ZeroDivisionError
    return round(int(x)/int(y)*100,0)


def gauge(fuel):
    if fuel>=0.99:
        return 'F'
    elif fuel<=0.1:
        return 'E'
    else:
        return f'{int(fuel)}%'


if __name__ == "__main__":
    main()
