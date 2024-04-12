'''image=('.gif','.jpg','.jpeg','.png')
application=('.pdf','.zip')
text=('.txt','.txt2','.txt3')

file=input('file name: ')

def file_type(type,name):
    for extension in type:
        if file.find(extension)>-1:
            print(f'{name}/{extension}')
            return False
    return True

b=file_type(image,'Image')

if b:
    b=file_type(application,'Application')

if b:
    b=file_type(text,'Text')

if b:
    print('application/octet-stream')'''
file = input('file name: ')
types = {
    'image': ('.gif', '.jpg', '.jpeg', '.png'),
    'application': ('.pdf', '.zip'),
    'text': ('.txt', '.txt2', '.txt3')
}

def print_file_type(file, file_types):
    for name, extensions in file_types.items():
        if any(extension in file for extension in extensions):
            print(f'{name}/{file[file.rfind(".") + 1:]}')
            return
    print('application/octet-stream')

print_file_type(file, types)

