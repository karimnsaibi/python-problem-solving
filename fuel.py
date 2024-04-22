def main():
    while True:
        try:
            print(gauge(convert(input('Fuel: '))))
            break
        except(ValueError, ZeroDivisionError):
            pass

def convert(fraction):
    x,y=fraction.split('/')
    if not(x.isdigit() and y.isdigit()): raise ValueError
    elif int(y)==0: raise ZeroDivisionError
    elif int(x)>int(y): raise ValueError
    else: return int(round(int(x)/int(y)*100,0))

def gauge(fuel):
    if fuel>=99:
        return 'F'
    elif fuel<=10:
        return 'E'
    else:
        return f'{int(fuel)}%'

if __name__ == "__main__":
    main()
