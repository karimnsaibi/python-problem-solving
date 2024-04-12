image=('.gif','.jpg','.jpeg','.png')
application=('.pdf','.zip')
text=('.txt')
extensions=[image,application,text]

file=input('file name: ')

for extension in extensions:
    for type_extension in extension:
        if type_extension in file:
            print(file[:file.find('.')]+'/'+type_extension[1:])
            break
    else:
        print('application/octet-stream')
