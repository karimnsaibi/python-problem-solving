import re

email = input("What's your email? ").strip()

while not re.search(".+@.+.edu", email):
    email = input("What's your email? ").strip()
else:
    print("valid")
