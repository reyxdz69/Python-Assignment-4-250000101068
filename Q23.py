# Assignment 4, Question 23
# Calculate average using a function

def average(values):
    if not values:
        raise ValueError("provide at least one reading")
    return sum(values) / len(values)


if __name__ == "__main__":
    print(f"Average afternoon temperature: {average([31.0, 33.1, 32.6, 32.3]):.2f} C")
