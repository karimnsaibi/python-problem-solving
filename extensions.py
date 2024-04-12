image=('.gif','.jpg','.jpeg','.png')
application=('.pdf','.zip')
text=('.txt')
extensions=[image,application,text]

file=input('file name: ')

for extension in extensions:
    for f in extension:
        if file[file.find('.'):]==f:
            print(file[:file.find('.')]+'/'+f)
            break
    else:
        print('application/octet-stream')
