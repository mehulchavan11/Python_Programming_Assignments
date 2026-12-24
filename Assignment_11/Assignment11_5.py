def ChkPalindrome(num):
    if num < 0:
        return False
    original = num
    rev = 0
    while num > 0:
        rev = rev * 10 + (num % 10)
        num //= 10
    return rev == original

def main():
    num = int(input("Enter a number: "))
    if ChkPalindrome(num):
        print("Palindrome")
    else:
        print("Not Palindrome")

if __name__ == "__main__":
    main()