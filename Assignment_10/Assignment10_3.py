def Factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact

def main():
    n = int(input("Enter a number: "))
    if n < 0:
        print("Factorial is not defined for negative numbers")
    else:
        print(Factorial(n))

if __name__ == "__main__":
    main()