# Assignment 4, Question 28
# Calculate simple interest using arguments and return

def simple_interest(principal, annual_rate, years):
    return principal * annual_rate * years / 100


if __name__ == "__main__":
    interest = simple_interest(8500, 5.25, 1.5)
    print(f"Interest on the practice deposit: Rs. {interest:.2f}")
