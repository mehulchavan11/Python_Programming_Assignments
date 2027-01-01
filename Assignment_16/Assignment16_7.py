def ChkDivisible(no):
    return no % 5 == 0

def main():
    num = int(input("Enter a number: "))
    print(ChkDivisible(num))

if __name__ == "__main__":
    main()