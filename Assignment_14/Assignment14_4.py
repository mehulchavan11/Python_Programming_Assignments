
# Ithe me lambda function madhe ternary conditional expression (if ... else) use kela ahe.
# Single-line madhe condition check karun don numbers madhla minimum return kela ahe.

Minimum = lambda a, b: a if a < b else b

def main():
    n1 = int(input("Enter first number: "))
    n2 = int(input("Enter second number: "))
    print(Minimum(n1, n2))

if __name__ == "__main__":
    main()


# Same logic regular function madhe (reference sathi):
# def Minimum(a, b):
#     if a < b:
#         return a
#     else:
#         return b