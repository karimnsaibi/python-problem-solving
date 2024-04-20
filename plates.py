def is_valid(s):
    return 1<len(s)<7 and s[:2].isalpha() and s.isalnum() and number(s)

def number(str):
    for i in len(str):
        if str[i].isdigit(): return str[i:].isdigit() and str[i]!='0'
    return True

def main():
    while True:
        try:
            plate = input("Enter the vanity plate: ")
            if is_valid(plate):
                print("Valid")
                break
            else:
                print("Invalid")
                break
        except EOFError:
            break

if __name__ == "__main__":
    main()
