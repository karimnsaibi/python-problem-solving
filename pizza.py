from tabulate import tabulate
import sys
import csv

if len(sys.argv)>2:
    sys.exit('Too many command-line arguments')
elif len(sys.argv)<2:
    sys.exit('Too few command-line arguments')
elif not sys.argv[1].endswith('.csv'):
    sys.exit('Not a CSV file')

with open(sys.argv[1]) as file:
    #header=line.rstrip().split(",")
    #print(tabulate(csv.DictReader(file), headers, tablefmt="grid"))
    d=csv.DictReader(file)
    print(d)
