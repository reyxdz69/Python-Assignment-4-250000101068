# Assignment 4, Question 1
# Use abs(), round() and pow()

baseline = 30
actual = 28.734
difference = abs(actual - baseline)
side_cm = 6

print(f"Difference from baseline: {round(difference, 2):.2f} C")
print("Volume of one sample box:", pow(side_cm, 3), "cm^3")
