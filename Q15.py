# Assignment 4, Question 15
# Check parity using a function

def is_even(number):
    return number % 2 == 0


if __name__ == "__main__":
    for locker in (247, 248):
        print(f"Locker {locker} is {'even' if is_even(locker) else 'odd'}.")
