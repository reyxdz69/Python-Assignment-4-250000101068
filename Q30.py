# Assignment 4, Question 30
# Demonstrate keyword arguments

def describe_batch(code, village, jars):
    print(f"Batch {code} from {village}: {jars} jars")


if __name__ == "__main__":
    describe_batch(jars=21, village="Maldevta", code="HC-071")
