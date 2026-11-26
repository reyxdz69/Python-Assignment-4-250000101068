# Assignment 4, Question 33
# Pass a list and return its largest element

def largest_crate(crate_weights):
    return max(crate_weights)


if __name__ == "__main__":
    weights = [8.25, 7.90, 9.80, 8.75]
    print(f"Weight of the heaviest crate: {largest_crate(weights):.2f} kg")
