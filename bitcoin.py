import json
import requests
import sys

if len(sys.argv)==1:
    sys.exit('Missing command-line argument')
elif not sys.argv[1].isdigit():
    sys.exit('Command-line argument is not a number')

try:
    response = requests.get("https://api.coindesk.com/v1/bpi/currentprice.json")
    print(json.dumps(response.json(), indent=2))
except requests.RequestException:
    print('error')

