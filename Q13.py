# Assignment 4, Question 13
# Calculate circle area using a function

from math import pi


def circle_area(radius):
    return pi * radius ** 2


if __name__ == "__main__":
    print(f"Circular hive feeder surface: {circle_area(9.5):.2f} cm^2")
