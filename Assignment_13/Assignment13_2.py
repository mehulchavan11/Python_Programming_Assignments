import math

def AreaCircle(radius):
    return math.pi * (radius ** 2)

def main():
    radius = float(input("Enter radius: "))
    print(f"Area of circle: {AreaCircle(radius):.2f}")

if __name__ == "__main__":
    main()