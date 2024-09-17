import re

email = input("What's your email? ").strip()

while not re.search(".+@.+", email):
    email = input("What's your email? ").strip()
else:
    print("valid")
