def ChkVowel(ch):
    return ch.lower() in ('a', 'e', 'i', 'o', 'u')

def main():
    ch = input("Enter a character: ")
    if len(ch) != 1 or not ch.isalpha():
        print("Invalid input")
    elif ChkVowel(ch):
        print("Vowel")
    else:
        print("Consonant")

if __name__ == "__main__":
    main()