import sys

if len(sys.argv)>2:
    sys.exit('Too many command-line arguments')
elif len(sys.argv)<2:
    sys.exit('Too few command-line arguments')
elif not sys.argv[1].endswith('.py'):
    sys.exit('Not a python file')

try:
    with open(sys.argv[1],'r') as file:
        lines=file.readlines()
    new_lines=''
    counter=0
    for line in lines:
        if not (line.strip().rstrip().startswith('#') or line.rstrip()==''):
            new_lines+=line
            counter+=1
    with open(sys.argv[1],'w') as file:
        file.write(new_lines)
    print(counter,end='')
except FileNotFoundError:
    sys.exit('Python file not found')
