def DisplayStars(no):
    for i in range(no):
        print("*", end=" ")
    print()

def main():
    num = int(input("Enter a number: "))
    DisplayStars(num)

if __name__ == "__main__":
    main()