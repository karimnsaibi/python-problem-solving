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
            year=date[date.find(',')+2:]
            month=months.index(date[:date.find(' ')])+1
            day=date[date.find(' ')+1:date.find(',')]
        else:
            month=date[:date.find('/')]
            day=date[date.find('/')+1:date.rfind('/')]
            year=date[date.rfind('/')+1:]
        if int(day)<32 and int(month)<13:
            print(f'{int(year):04}-{int(month):02}-{int(day):02}')
            break
        else:
            raise ValueError
    except:
        pass

