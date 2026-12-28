from functools import reduce

def main():
    nums = list(map(int, input("Enter numbers separated by space: ").split()))
    if not nums:
        print("List is empty")
    else:
        result = reduce(lambda x, y: x if x < y else y, nums)
        print(result)

if __name__ == "__main__":
    main()