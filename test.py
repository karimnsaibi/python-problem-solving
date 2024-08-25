def bin2dec(n):
    return int(n[0])*2**(len(n)-1) + bin2dec(n[1:]) if len(n)>1 else int(n)

print(bin2dec('1100'))

def ascii2phrase(n):
    
