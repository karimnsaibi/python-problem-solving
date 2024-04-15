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
        date=input('Date: ')
        if any(month in date for month in months):
            year=date[date.find(',')+2:]
            month=date[months.index(date[:date.find(' ')])]
            day=date[date.find(' ')+1:date.find(',')]
            print(f'{year:04}-{month:02}-{day:02}')
        else:
            day
