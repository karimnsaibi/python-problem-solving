image=('.gif','.jpg','.jpeg','.png')
application=('.pdf','.zip')
text=('.txt')
extensions=[image,application,text]

file=input('file name: ')

for extension in extensions:
    if any(file[file.find('.'):]==f for f in extension):
        print(file[:file.find('.')]+'/'+f)
    else:
        print('application/octet-stream')
