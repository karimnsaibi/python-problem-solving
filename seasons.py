import sys
from datetime import date and datetime

parse_date = lambda date_str: datetime.strptime(date_str, '%Y-%m-%d')

def check(date_str):
    try:
        datetime.strptime(date_str, '%Y-%m-%d')
        return True
    except ValueError:
        return False

def main():
    bd = input('Date of birth: ')
    if check(bd):
        ...
    else:
        sys.exit('Invalid date')


if __name__ == "__main__":
    main()
