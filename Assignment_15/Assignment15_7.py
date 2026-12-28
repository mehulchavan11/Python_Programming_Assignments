def main():
    words = input("Enter strings separated by space: ").split()
    result = list(filter(lambda s: len(s) > 5, words))
    print(result)

if __name__ == "__main__":
    main()