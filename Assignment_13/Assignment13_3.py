def ChkPerfect(num):
    if num <= 1:
        return False
    total = 0
    for i in range(1, (num // 2) + 1):
        if num % i == 0:
            total += i
    return total == num

def main():
    num = int(input("Enter a number: "))
    if ChkPerfect(num):
        print("Perfect Number")
    else:
        print("Not a Perfect Number")

if __name__ == "__main__":
    main()