def is_valid(s):
    if len(s) < 2 or len(s) > 6:
        return False
    if not s[:2].isalpha():
        return False
    if not s.isalnum():
        return False
    if not number(s):
        return False
    return True

def number(str):
    for i in len(str):
        if str[i].isdigit(): return str[i:].isdigit() and str[i]!='0'
    return True

def main():
    plate = input("Enter the vanity plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

if __name__ == "__main__":
    main()
