ChkDivisibleBy5 = lambda num: num % 5 == 0

def main():
    num = int(input("Enter a number: "))
    print(ChkDivisibleBy5(num))

if __name__ == "__main__":
    main()