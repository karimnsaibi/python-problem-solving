image=('.gif','.jpg','.jpeg','.png')
application=('.pdf','.zip')
text=('.txt')

file=input('file name: ')
extension=''
if any(extension in file for extension in image):
    print(f'image/{extension}')
