def get_fuel():
    while True:
        try:
            x,y = input('Fraction: ').split('/')
            if int(x)<int(y): raise ValueError('aaa')
            return int(x)/int(y)
        except (ValueError, ZeroDivisionError):
            pass

fuel=get_fuel()
if fuel>=0.99:
    print('F')
elif fuel<=0.1:
    print('E')
else:
    print(f'{int(round(fuel*100,0))}%')
