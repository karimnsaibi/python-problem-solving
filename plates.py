def is_valid(s:str):
    return (len(s) < 2 or len(s) > 6) and s[:2].isalpha() and s.isalnum() and number(s)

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
            else:
                print("Invalid")
        except EOFError:
            break

if __name__ == "__main__":
    main()
