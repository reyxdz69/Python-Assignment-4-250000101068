# Assignment 4, Question 25
# Find the length of a string without len()

def character_count(text):
    count = 0
    for character in text:
        count += 1
    return count


if __name__ == "__main__":
    badge = "HW-LIB-29"
    print(f"{badge} has {character_count(badge)} characters.")
