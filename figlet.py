from pyfiglet import Figlet
import sys
from random import *

figlet = Figlet()
fonts=figlet.getFonts()
print(figlet.renderText('hello'))
if len(sys.argv)==0:
    figlet.setFont(font=choice(fonts))
elif len(sys.argv)==2:
    try:
        figlet.setFont(font=sys.argv[1])
    except not (sys.argv[0] in('-f','--font') and sys.argv[1] in fonts):
        sys.exit('')
else:


