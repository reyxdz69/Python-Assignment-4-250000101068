# Assignment 4, Question 19
# Check a string for palindrome symmetry using a function

def is_palindrome(text):
    normalized = "".join(character for character in text.casefold() if character.isalnum())
    return bool(normalized) and normalized == normalized[::-1]


if __name__ == "__main__":
    label = "Never odd or even"
    print(f"{label!r} is a palindrome:", is_palindrome(label))
