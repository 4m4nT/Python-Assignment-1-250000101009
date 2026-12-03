# Assignment 1 - Question 10
a, b = 10, 20
print("Before swap:", a, b)
a, b = b, a
print("After swap (tuple unpacking):", a, b)
a = a + b
b = a - b
a = a - b
print("After swapping again (arithmetic):", a, b)
