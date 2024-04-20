def is_valid(s):
    if len(s) < 2 or len(s) > 6:
        return False
    if not s[:2].isalpha():
        return False
    if not s.isalnum():
        return False
    if not end_number(s):
        return False
    if '0' in s[:-1]:
        return False
    return True

def end_number(str):
    for i in len(str):
        if str[i].isdigit(): return str[i:].isdigit()
    return True

def main():
    plate = input("Enter the vanity plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

if __name__ == "__main__":
    main()
