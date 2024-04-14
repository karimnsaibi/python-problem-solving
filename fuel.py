while True:
    try:
        fuel=eval(input('Fraction: '))
    except (ValueError, ZeroDivisionError):
        pass
if fuel>=0.99:
    print('F')
    
