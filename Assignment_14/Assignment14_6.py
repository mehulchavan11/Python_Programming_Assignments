ChkOdd = lambda num: num % 2 != 0

def main():
    num = int(input("Enter a number: "))
    print(ChkOdd(num))

if __name__ == "__main__":
    main()