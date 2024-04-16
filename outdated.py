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
        date=input('Date: ').strip().capitalize()
        if any(month in date for month in months):
            date=input('Date: ').strip()
            year=date[date.find(',')+2:]
            month=months.index(date[:date.find(' ')])+1
            day=date[date.find(' ')+1:date.find(',')]
            print(f'{year:04}-{month:02}-{day:02}')
        else:
            month=date[:date.find('/')]
            day=date[date.find('/')+1:date.rfind('/')]
            year=date[date.rfind('/')+1:]
        print(f'{int(year):04}-{int(month):02}-{int(day):02}')
        break
    except:
        pass
