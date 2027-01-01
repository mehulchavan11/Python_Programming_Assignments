def Maximum(data):
    max_num = data[0]
    for num in data:
        if num > max_num:
            max_num = num
    return max_num

def main():
    n = int(input("Enter number of elements: "))
    data = []
    print("Enter elements:")
    for i in range(n):
        data.append(int(input()))
    print(Maximum(data))

if __name__ == "__main__":
    main()