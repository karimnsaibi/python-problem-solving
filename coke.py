amount_due=50
amounts=(25,10,5)
while amount_due>0:
    amount_inserted=0
    while not amount_inserted in amounts:
        print('Amount Due: ',amount_due)
        amount_inserted=int(input('Insert Coin: '))
    amount_due-=amount_inserted
print('Change Owed: ',abs(amount_due))
