# Assignment 4, Question 21
# Sum the digits with a function

def digit_sum(number):
    number = abs(number)
    total = 0
    while number:
        total += number % 10
        number //= 10
    return total


if __name__ == "__main__":
    print("Sum of digits in the sample locker code 40716:", digit_sum(40716))
