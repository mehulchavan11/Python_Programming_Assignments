def DisplayPattern(no):
    for i in range(no):
        for j in range(no - i):
            print("*", end="\t")
        print()

def main():
    num = int(input("Enter a number: "))
    DisplayPattern(num)

if __name__ == "__main__":
    main()