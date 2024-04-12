image=('.gif','.jpg','.jpeg','.png')
application=('.pdf','.zip')
text=('.txt')

file=input('file name: ')

b=True
for extension in image:
    if file.find(extension)>-1:
        print(f'image/{extension}')
        b=False
        break
if b:
    for extension in application:
        if file.find(extension)>-1:
            print(f'application/{extension}')
            b=False
            break
if b:
    for extension in text:
        if file.find(extension)>-1:
            print(extension)
            print(f'text/{extension}')
            b=False
            break
if b:
    print('application/octet-stream')
