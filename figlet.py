from pyfiglet import Figlet
import sys

figlet = Figlet()
fonts=figlet.getFonts()
print(figlet.renderText('hello'))
if len(sys.argv)==0:
    figlet.setFont(font=fonts)

