def DisplayGrade(marks):
    if marks < 0 or marks > 100:
        return "Invalid Marks"
    elif marks >= 75:
        return "Distinction"
    elif marks >= 60:
        return "First Class"
    elif marks >= 50:
        return "Second Class"
    else:
        return "Fail"

def main():
    marks = float(input("Enter marks: "))
    print(DisplayGrade(marks))

if __name__ == "__main__":
    main()