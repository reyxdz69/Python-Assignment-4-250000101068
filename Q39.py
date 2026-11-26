# Assignment 4, Question 39
# Update a global variable from a function

checked_batches = 0


def record_check():
    global checked_batches
    checked_batches += 1


if __name__ == "__main__":
    print("Checks at opening:", checked_batches)
    record_check()
    record_check()
    print("Checks at closing:", checked_batches)
