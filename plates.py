def is_valid(s):
    return 1<len(s)<7 and s[:2].isalpha() and s.isalnum() and numbers_check(s)

def numbers_check(str):
    for i in range(len(str)):
        if str[i].isdigit(): return str[i:].isdigit() and str[i]!='0'
    return True

def main():
    while True:
        try:
            plate = input("Enter the vanity plate: ")
            if is_valid(plate):
                print("Valid")
            else:
                print("Invalid")
            break
        except EOFError:
            break

if __name__ == "__main__":
    main()
