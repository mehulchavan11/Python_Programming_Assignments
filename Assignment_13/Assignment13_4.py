def DecimalToBinary(num):
    if num == 0:
        return "0"
    sign = "-" if num < 0 else ""
    num = abs(num)
    binary = ""
    while num > 0:
        binary = str(num % 2) + binary
        num //= 2
    return sign + binary

def main():
    num = int(input("Enter a number: "))
    print(DecimalToBinary(num))

if __name__ == "__main__":
    main()