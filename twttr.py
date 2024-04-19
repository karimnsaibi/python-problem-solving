def main():
    print('Output:',shorten(input('Input: ')))


def shorten(word):
    vowels=('a','e','i','u','o')
    output=''
    for i in word:
        if not i.lower() in vowels: output+=i
    return output

if __name__ == "__main__":
    main()
