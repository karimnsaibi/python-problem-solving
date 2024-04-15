def get_fuel():
    while True:
        try:
            a,b = int(split(input('Fraction: '),'/'))
            return float(eval(input('Fraction: ')))
        except (ValueError, ZeroDivisionError):
            pass

fuel=get_fuel()
if fuel>=0.99:
    print('F')
elif fuel<=0.1:
    print('E')
else:
    print(f'{fuel*100}%')
