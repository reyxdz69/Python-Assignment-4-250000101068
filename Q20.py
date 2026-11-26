# Assignment 4, Question 20
# Reverse a label using a function

def reverse_label(label):
    return label[::-1]


if __name__ == "__main__":
    original = "LIB-204"
    print(f"Reversed label for {original}: {reverse_label(original)}")
