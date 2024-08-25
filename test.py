def bin2dec(n):
    return int(n[0])*2**(len(n)-1) + bin2dec(n[1:]) if len(n)>1 else int(n)



def ascii2phrase(n):
    for i in n.split(' '):
        print(chr(int(i)),end='')
    print()
ascii2phrase("84 104 101 32 97 110 115 119 101 114 32 105 115 32 53 48 33")
