from pyfiglet import Figlet

figlet = Figlet()
figlet.getFonts()
figlet.setFont(font='big')
print(figlet.renderText('hello'))
