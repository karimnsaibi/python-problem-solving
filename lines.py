import sys

if len(sys.argv)>2:
    sys.exit('too few command-line arguments')
elif len(sys.argv)<2:
    sys.exit('too many command-line arguments')
elif sys.argv[1].endswith('')

try:
    with open(sys.argv,'r') as file:
except FileNotFoundError:
    sys.exit('python file')
