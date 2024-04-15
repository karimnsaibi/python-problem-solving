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
date=input('Date: ').strip()
if any(month in date for month in months):
    year=date[date.find(',')+2:]
    month=date[months.index(date[:date.find(' ')])]
    day=date[date.find(' ')+1:date.find(',')]
