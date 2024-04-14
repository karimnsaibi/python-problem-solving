amount_due=50
amounts=(25,10,5)
while amount_due!=0:
    amount_inserted=0
    while not amount_inserted in amounts:
        print('Amount due: ',amount_due)
        amount_inserted=int(input('Insert coin: '))
    amount_due-=amount_inserted
print('Change owed: ',abs(amount_due))
