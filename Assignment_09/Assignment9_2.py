def ChkGreater(num1, num2):
    if num1 > num2:
        print(f"{num1} is greater")
    elif num2 > num1:
        print(f"{num2} is greater")
    else:
        print("Both numbers are equal")

def main():
    n1 = int(input("Enter first number: "))
    n2 = int(input("Enter second number: "))
    ChkGreater(n1, n2)

if __name__ == "__main__":
    main()