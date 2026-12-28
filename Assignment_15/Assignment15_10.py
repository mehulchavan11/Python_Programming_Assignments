def main():
    nums = list(map(int, input("Enter numbers separated by space: ").split()))
    result = len(list(filter(lambda x: x % 2 == 0, nums)))
    print(result)

if __name__ == "__main__":
    main()