def bin2dec(n):
    return int(n[0])*2**len(n) + bin2dec(n[:-1]) if len(n)>1 else int(n)*2

print(bin2dec('1010'))

