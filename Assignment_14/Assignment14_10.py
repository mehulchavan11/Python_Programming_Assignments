
# Ithe me lambda function madhe nested ternary conditional expression (if ... else) use kela ahe.
# Aadhi 'a' sarvat motha ahe ka check kela, nahi tar else madhe 'b' ani 'c' compare karun largest return kela ahe.

Largest = lambda a, b, c: a if (a >= b and a >= c) else (b if b >= c else c)

def main():
    n1 = int(input("Enter first number: "))
    n2 = int(input("Enter second number: "))
    n3 = int(input("Enter third number: "))
    print(Largest(n1, n2, n3))

if __name__ == "__main__":
    main()

 # Same logic regular function madhe (reference sathi):
# def Largest(a, b, c):
#     if a >= b and a >= c:
#         return a
#     elif b >= c:
#         return b
#     else:
#         return c