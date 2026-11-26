# Assignment 4, Question 4
# Convert inputs with int(), float() and str()

crate_count = int("18")
mass_per_crate = float("3.25")
aisle_number = str(7)

print(f"Total dispatch mass: {crate_count * mass_per_crate:.2f} kg")
print("Storage code: AISLE-" + aisle_number)
