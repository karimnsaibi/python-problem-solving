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
'''year=date[date.find(',')+2:]'''
month=date[months.index(date[:date.find(' ')])+1]
print(month)
'''day=date[date.find(' ')+1:date.find(',')]'''
