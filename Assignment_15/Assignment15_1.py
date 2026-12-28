def main():
    nums = list(map(int, input("Enter numbers separated by space: ").split()))
    result = list(map(lambda x: x ** 2, nums))
    print(result)

if __name__ == "__main__":
    main()