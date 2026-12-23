def SumNatural(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total

def main():
    n = int(input("Enter a number: "))
    print(SumNatural(n))

if __name__ == "__main__":
    main()