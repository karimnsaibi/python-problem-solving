def bin2dec(n):
    return int(n[-1])*2**len(n) + bin2dec(n[:-1]) if len(n)>1 else return 

print(bin2dec('1010'))

