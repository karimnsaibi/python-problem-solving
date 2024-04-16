months=[
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]
date=input('Date: ').strip().capitalize()
month=date[:date.find('/')]
day=date[date.find('/')+1:date.rfind('/')]
year=date[date.rfind('/')+1:]
if int(day)<32 and int(month)<13:
    print(f'{int(year):04}-{int(month):02}-{int(day):02}')
