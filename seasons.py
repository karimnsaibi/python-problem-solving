here's this code and i need u to implement a test code that tests it via pytest library
import sys
from datetime import date, datetime
import inflect

parse_date = lambda date_str: datetime.strptime(date_str, '%Y-%m-%d')

def check(date_str):
    try:
        return datetime.strptime(date_str, '%Y-%m-%d')
    except ValueError:
        sys.exit('Invalid date')

def main():
    bd = check(input('Date of birth: '))
    today = datetime.today()
    p = inflect.engine()
    print(p.number_to_words((today-bd).days*24*60, andword=""),'days')

if __name__ == "__main__":
    main()
