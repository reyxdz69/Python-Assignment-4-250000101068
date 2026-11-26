# Assignment 4, Question 47
# Generate five random integers

import random

audit_slots = [random.randint(1, 60) for draw in range(5)]
print("Five randomly selected audit slots:", audit_slots)
