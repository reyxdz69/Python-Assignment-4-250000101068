# Assignment 4, Question 48
# Evaluate an expression using math

import math

# Straight-line cable distance plus one half-turn around a drum.
rise = 1.2
run = 2.4
drum_radius = 0.18
cable_length = math.hypot(rise, run) + math.pi * drum_radius
print(f"Estimated cable length: {cable_length:.3f} m")
