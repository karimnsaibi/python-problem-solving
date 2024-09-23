import sys
from datetime import date, datetime
import inflect

parse_date = lambda date_str: datetime.strptime(date_str, '%Y-%m-%d')

def check(date_str):
    try:
        return datetime.strptime(date_str, '%Y-%m-%d')
    except ValueError:
        sys.exit('Invalid date')

def calculate_days_in_minutes(bd):
    today = datetime.today()
    p = inflect.engine()
    return p.number_to_words((today - bd).days * 24 * 60, andword="")

def main():
    bd = check(input('Date of birth: '))
    print(calculate_days_in_minutes(bd), 'minutes')

if __name__ == "__main__":
    main()
