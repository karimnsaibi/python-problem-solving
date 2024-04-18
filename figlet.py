from pyfiglet import Figlet
import sys
from random import *

figlet = Figlet()
fonts=figlet.getFonts()
print(figlet.renderText('hello'))
if len(sys.argv)==0:
    figlet.setFont(font=choice(fonts))
elif len(sys.argv)==2:
    figlet.setFont(font=sys.argv[1])
else:
    

