import MarvellousNum

def ListPrime(data):
    total = 0
    for num in data:
        if MarvellousNum.ChkPrime(num):
            total += num
    return total

def main():
    n = int(input("Enter number of elements: "))
    data = []
    print("Enter elements:")
    for i in range(n):
        data.append(int(input()))
    print(ListPrime(data))

if __name__ == "__main__":
    main()