# Assignment 4, Question 36
# Use a local variable inside a function

def print_dispatch_weight():
    jars = 14
    mass_per_jar = 0.45
    print(f"Batch weight in this function: {jars * mass_per_jar:.2f} kg")


if __name__ == "__main__":
    print_dispatch_weight()
    print("Is 'jars' defined at module level?", "jars" in globals())
