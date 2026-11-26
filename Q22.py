# Assignment 4, Question 22
# Find the largest value by scanning a list

def largest_value(values):
    if not values:
        raise ValueError("provide at least one value")

    largest = values[0]
    for value in values:
        if value > largest:
            largest = value
    return largest


if __name__ == "__main__":
    print("Largest basket item count:", largest_value([9, 14, 11, 16, 12]))
