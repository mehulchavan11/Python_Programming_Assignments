import sys

val = input("Enter a value: ")

print("Data Type:", type(val))
print("Memory Address:", id(val))
print("Size in Bytes:", sys.getsizeof(val))