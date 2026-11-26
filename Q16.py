# Assignment 4, Question 16
# Find the greatest of three readings using a function

def greatest_reading(first, second, third):
    greatest = first
    if second > greatest:
        greatest = second
    if third > greatest:
        greatest = third
    return greatest


if __name__ == "__main__":
    print(f"Peak HeatWatch reading: {greatest_reading(30.4, 31.8, 31.2):.1f} C")
