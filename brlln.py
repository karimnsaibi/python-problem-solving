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
year=date[date.find(',')+2:]
month=months.index(date[:date.find(' ')])+1
day=date[date.find(' ')+1:date.find(',')]
print(f'{year:04}-{month:02}-{day:02}')
