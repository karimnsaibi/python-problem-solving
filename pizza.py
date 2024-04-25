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
    print(type(reader))
    for row in reader:
        #pizzas.append({"name": row["name"], "home": row["home"]})
        print(row)
