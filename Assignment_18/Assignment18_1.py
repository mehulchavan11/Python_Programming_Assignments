def Addition(data):
    total = 0
    for num in data:
        total += num
    return total

def main():
    n = int(input("Enter number of elements: "))
    data = []
    print("Enter elements:")
    for i in range(n):
        data.append(int(input()))
    print(Addition(data))

if __name__ == "__main__":
    main()