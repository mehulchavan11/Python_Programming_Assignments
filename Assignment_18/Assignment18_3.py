def Minimum(data):
    min_num = data[0]
    for num in data:
        if num < min_num:
            min_num = num
    return min_num

def main():
    n = int(input("Enter number of elements: "))
    data = []
    print("Enter elements:")
    for i in range(n):
        data.append(int(input()))
    print(Minimum(data))

if __name__ == "__main__":
    main()