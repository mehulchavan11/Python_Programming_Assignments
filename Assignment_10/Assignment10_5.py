def OddNumbers(num):
    for i in range(1, num + 1, 2):
        print(i, end=" ")
    print()

def main():
    num = int(input("Enter a number: "))
    OddNumbers(num)

if __name__ == "__main__":
    main()