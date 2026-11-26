# Assignment 4, Question 31
# Demonstrate default arguments

def reserve_lab(room, minutes=45):
    print(f"{room} reserved for {minutes} minutes.")


if __name__ == "__main__":
    reserve_lab("Lab 204")
    reserve_lab("Lab 105", 60)
