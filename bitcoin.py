import json
import requests
import sys

def is_float(string):
    try:
        float(string)
        return True
    except ValueError:
        return False

if len(sys.argv)==1:
    sys.exit('Missing command-line argument')
elif not is_float(sys.argv[1]):
    sys.exit('Command-line argument is not a number')

try:
    response=requests.get("https://api.coindesk.com/v1/bpi/currentprice.json")
    info=eval(json.dumps(response.json(), indent=2))
    price=info["bpi"]["USD"]["rate_float"]
    amount=float(sys.argv[1])*price
    print(f"${amount:,.4f}")
except requests.RequestException:
    print('error')
