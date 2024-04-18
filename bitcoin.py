import json
import requests
import sys

if len(sys.argv)==1:
    sys.exit('Missing command-line argument')
elif not sys.argv[1].isdigit():
    sys.exit('Command-line argument is not a number')

try:
    response = requests.get("https://itunes.apple.com/search?entity=song&limit=1&term=" + sys.argv[1])
except requests.RequestException:
    
