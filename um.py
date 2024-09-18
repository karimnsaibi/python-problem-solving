import re

def count(s):
    pattern = re.compile(r"\bum\b", re.IGNORECASE)
    return len(pattern.findall(s))

def main():
    print(count(input("Text: ")))

if __name__ == "__main__":
    main()
