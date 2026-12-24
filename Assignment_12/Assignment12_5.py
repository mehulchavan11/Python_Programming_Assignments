def DisplayReverse(num):
    for i in range(num, 0, -1):
        print(i, end=" ")
    print()

def main():
    num = int(input("Enter a number: "))
    DisplayReverse(num)

if __name__ == "__main__":
    main()