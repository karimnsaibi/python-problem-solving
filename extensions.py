image=('.gif','.jpg','.jpeg','.png')
application=('.pdf','.zip')
text=('.txt')
extensions=[image,application,text]
def file_type(file):
    for extension in extensions:
        if any(file.endswith(f)for f in extension):
            return True
    else:
        return False
file=input('file name: ')

