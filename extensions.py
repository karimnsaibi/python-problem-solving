image=('.gif','.jpg','.jpeg','.png')
application=('.pdf','.zip')

file=input('file name: ')

for extension in image:
    if extension in file:
        print(f'image/{extension}')
    else:
        for extension in application:
            if extension in file:
                print(f'application/{extension}')
            else:
                if '.txt' in file:
                    print(f'text/{extension}')
                else:
                    print('application/octet-stream')
                    break
        break
