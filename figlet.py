from pyfiglet import Figlet
import sys
from random import *

figlet = Figlet()
fonts=figlet.getFonts()

print(sys.argv[1] in ('-f','--font'))

if len(sys.argv)==1:
    figlet.setFont(font=choice(fonts))
    print(figlet.renderText(input('Input: ')))
elif len(sys.argv)==3:
    if sys.argv[1] in ('-f','--font') and sys.argv[2] in fonts:
        figlet.setFont(font=sys.argv[2])
        print(figlet.renderText(input('Input: ')))
    else:
        sys.exit('Incompatible arguments')
else:
    sys.exit('Too few/many arguments')
