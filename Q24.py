# Assignment 4, Question 24
# Count vowels using a function

def count_vowels(text):
    total = 0
    for character in text.lower():
        if character in "aeiou":
            total += 1
    return total


if __name__ == "__main__":
    station = "Central Library"
    print(f"English vowels in {station!r}: {count_vowels(station)}")
