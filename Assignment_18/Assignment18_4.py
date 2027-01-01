def Frequency(data, target):
    count = 0
    for num in data:
        if num == target:
            count += 1
    return count

def main():
    n = int(input("Enter number of elements: "))
    data = []
    print("Enter elements:")
    for i in range(n):
        data.append(int(input()))
    target = int(input("Element to search: "))
    print(Frequency(data, target))

if __name__ == "__main__":
    main()