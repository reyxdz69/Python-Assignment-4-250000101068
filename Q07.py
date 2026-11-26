# Assignment 4, Question 7
# Calculate a factorial with math.factorial()

from math import factorial

teams = int(input("Number of teams in the presentation order: "))
if teams < 0:
    print("The team count must be non-negative.")
else:
    print("Possible presentation orders:", factorial(teams))
