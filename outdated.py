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
while True:
    try:
        date=input('Date: ').strip()
        if any(month in date for month in months):
            year=date[date.find(',')+2:]
            month=date[months.index(date[:date.find(' ')])]
            day=date[date.find(' ')+1:date.find(',')]
        else:
            day=date[:date.find('/')]
            month=date[date.find('/'):date.rfind('/')]
            year=date[date.rfind('/'):]
        print(f'{int(year):04}-{int(month):02}-{int(day):02}')
    except:
        pass
