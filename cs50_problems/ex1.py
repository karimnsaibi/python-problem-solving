from numpy import array

def saisir():
    b=True
    while b:
        n=int(input('Saisir n: '))
        b=not(1<n<31)
    return n

def remplissage(t,n):
    for i in range(n):
        t[i]=int(input(f'saisir t[{i}]: '))

def affichage(t,n):
    for i in range(n):
        for j in range(t[i]):
            if t[i]==j*(j+1):
                print(f't[{i}]={t[i]} est un nombre pronique')

n=saisir()
t=array([int]*n)
remplissage(t,n)
affichage(t,n)
