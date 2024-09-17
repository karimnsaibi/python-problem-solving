import re

email = input("What's your email? ").strip()

while not re.search(".{2,5}@.{1,3}", email):
    email = input("What's your email? ").strip()
else:
    print("valid")
