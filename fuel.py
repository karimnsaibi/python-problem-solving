def get_fuel():
    while True:
        try:
            a,b = input('Fraction: ').split('/')
            return int(int(a)/int(b))
        except (ValueError, ZeroDivisionError):
            pass

fuel=get_fuel()
if fuel>=0.99:
    print('F')
elif fuel<=0.1:
    print('E')
else:
    print(f'{fuel*100}%')
