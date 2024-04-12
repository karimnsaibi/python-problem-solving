image=('.gif','.jpg','.jpeg','.png')
application=('.pdf','.zip')
text=('.txt','.txt2','.txt3')

file=input('file name: ')

def file_type(type,name):
    for extension in type:
        if file.find(extension)>-1:
            print(f'{name}/{extension}')
            return False

b=file_type(image,'Image') or file_type(application,'Application') or file_type(text,'Text')

if b:
    print('application/octet-stream')
