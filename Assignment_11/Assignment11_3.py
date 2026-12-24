def SumOfDigits(num):
    num = abs(num)
    total = 0
    while num > 0:
        total += num % 10
        num //= 10
    return total

def main():
    num = int(input("Enter a number: "))
    print(SumOfDigits(num))

if __name__ == "__main__":
    main()