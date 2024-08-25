def bin2dec(n):
    if len(n)>1:
        print(int(n[0]),' -- ', len(n), ' -- ', n)
        return int(n[0])*2**len(n) + bin2dec(n[1:])
    else: return int(n)

print(bin2dec('1010'))

