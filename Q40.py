# Assignment 4, Question 40
# Local variables with the same name in two functions

def count_morning_slots():
    slots = 12
    return slots


def count_evening_slots():
    slots = 8
    return slots


if __name__ == "__main__":
    print("Morning slots:", count_morning_slots())
    print("Evening slots:", count_evening_slots())
