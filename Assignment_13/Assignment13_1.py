def AreaRectangle(length, width):
    return length * width

def main():
    length = float(input("Enter length: "))
    width = float(input("Enter width: "))
    print("Area of rectangle:", AreaRectangle(length, width))

if __name__ == "__main__":
    main()