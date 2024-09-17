import re

email = input("What's your email? ").strip()

while not re.search(".+@.+", email):
    print("Valid")
else:
    print("Invalid")
