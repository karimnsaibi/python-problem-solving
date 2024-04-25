from numpy import array


b=True
while b:
    n=int(input('Saisir n: '))
    b=not(1<n<31)

t=array([int]*n)
for i in range(n):
    t[i]=int(input(f'saisir t[{i}]: '))

for i in range(n):
    for j in range(t[i]):
        if t[i]==j*(j+1):
            print(f't[{i}]={t[i]} est un nombre pronique')
