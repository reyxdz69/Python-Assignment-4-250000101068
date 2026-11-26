# Assignment 4, Question 17
# Calculate factorial using a user-defined function

def factorial(number):
    if number < 0:
        raise ValueError("factorial requires a non-negative integer")

    product = 1
    for factor in range(2, number + 1):
        product *= factor
    return product


if __name__ == "__main__":
    print("Ways to order six workshop slots:", factorial(6))
