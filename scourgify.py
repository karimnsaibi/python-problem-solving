import sys
import csv

if len(sys.argv)>3:
    sys.exit('Too many command-line arguments')
elif len(sys.argv)<3:
    sys.exit('Too few command-line arguments')
elif not sys.argv[1].endswith('.csv'):
    sys.exit('Not a CSV file')

lines=[]
with open(sys.argv[1]) as file:
    reader=csv.DictReader(file)
    with open(sys.argv[2], "w") as file2:
        file2.write('first,last,house\n')
    for row in reader:
        first,last=row['name'].split(', ')
        first='"'+first+'"'
        last='"'+last+'"'
        print(first)
        with open(sys.argv[2], "a") as file2:
            writer=csv.DictWriter(file2, fieldnames=['first', 'last', 'house'])
            writer.writerow({"first": first, 'last':last, 'house':row['house']})
