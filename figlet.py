from pyfiglet import Figlet

figlet = Figlet()
figlet.getFonts()
figlet.setFont(font='3-d')
print(figlet.renderText('hello'))
