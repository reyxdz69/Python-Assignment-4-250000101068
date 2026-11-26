# Assignment 4, Question 34
# Return counts of uppercase and lowercase letters

def case_counts(text):
    uppercase = 0
    lowercase = 0
    for character in text:
        if character.isupper():
            uppercase += 1
        elif character.islower():
            lowercase += 1
    return uppercase, lowercase


if __name__ == "__main__":
    upper, lower = case_counts("HeatWatch LIB-02")
    print("Uppercase:", upper)
    print("Lowercase:", lower)
