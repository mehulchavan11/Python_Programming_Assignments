def EvenNumbers(num):
    for i in range(2, num + 1, 2):
        print(i, end=" ")
    print()

def main():
    num = int(input("Enter a number: "))
    EvenNumbers(num)

if __name__ == "__main__":
    main()