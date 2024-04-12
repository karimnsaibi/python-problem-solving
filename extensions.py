image=('.gif','.jpg','.jpeg','.png')
application=('.pdf','.zip')
text=('.txt')

file=input('file name: ')

b=True
for extension in image:
    if extension in file:
        print(f'image/{extension}')
        b=False
if b:
    for extension in application:
        if file.find(extension):
            print(f'application/{extension}')
            b=False
if b:
    for extension in text:
        if extension in file:
            print(extension)
            print(f'text/{extension}')
            b=False
if b:
    print('application/octet-stream')
