# Assignment 4, Question 6
# Calculate a square root with math.sqrt()

from math import sqrt

area = float(input("Area of a square sign (cm^2): "))
if area < 0:
    print("A real square root requires a non-negative area.")
else:
    print(f"Length of one side: {sqrt(area):.2f} cm")
