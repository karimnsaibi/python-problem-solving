import sys
import csv

if len(sys.argv)>2:
    sys.exit('Too many command-line arguments')
elif len(sys.argv)<2:
    sys.exit('Too few command-line arguments')
elif not sys.argv[1].endswith('.csv'):
    sys.exit('Not a CSV file')

lines=[]
with open(sys.argv[1]) as file:
    reader=csv.DictReader(file)
    for row in reader:
        first,last=row['name'].split(', ')
        with open("after.csv", "a") as file2:
            writer = csv.DictWriter(file2)
            writer.writerow({"first": first, 'last':last, "home": home})
        lines.append({'first':first, 'last':last,})

