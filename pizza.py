from tabulate import tabulate
import sys
import csv

if len(sys.argv)>2:
    sys.exit('Too many command-line arguments')
elif len(sys.argv)<2:
    sys.exit('Too few command-line arguments')
elif not sys.argv[1].endswith('.csv'):
    sys.exit('Not a CSV file')

pizzas=[]
with open(sys.argv[1]) as file:
    reader=csv.DictReader(file)
    for row in reader:
        header=list(row.keys())
        pizzas.append({i: row[i] for i in header})
    print(header)
    print(tabulate(pizzas, headers, tablefmt="grid"))
