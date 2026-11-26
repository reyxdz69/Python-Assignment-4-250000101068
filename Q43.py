# Assignment 4, Question 43
# Use the math module for square root and factorial

import math

number = int(input("Enter a non-negative integer: "))
if number < 0:
    print("Enter a non-negative integer.")
else:
    print(f"Square root: {math.sqrt(number):.3f}")
    print(f"Factorial: {math.factorial(number)}")
