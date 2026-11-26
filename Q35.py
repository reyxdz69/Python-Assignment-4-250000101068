# Assignment 4, Question 35
# Return both the sum and product

def sum_and_product(first, second):
    return first + second, first * second


if __name__ == "__main__":
    total, product = sum_and_product(13, 7)
    print("Sum:", total)
    print("Product:", product)
