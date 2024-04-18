from pyfiglet import Figlet
import sys

figlet = Figlet()
figlet.getFonts()
figlet.setFont(font='big')
print(figlet.renderText('hello'))
