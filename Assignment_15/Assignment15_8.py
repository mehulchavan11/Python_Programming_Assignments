def main():
    nums = list(map(int, input("Enter numbers separated by space: ").split()))
    result = list(filter(lambda x: x % 3 == 0 and x % 5 == 0, nums))
    print(result)

if __name__ == "__main__":
    main()