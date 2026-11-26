# Assignment 4, Question 18
# Check primality using a function

from math import isqrt


def is_prime(number):
    if number < 2:
        return False
    for divisor in range(2, isqrt(number) + 1):
        if number % divisor == 0:
            return False
    return True


if __name__ == "__main__":
    for number in (29, 35):
        print(f"{number} is prime:", is_prime(number))
