# Assignment 4, Question 9
# Calculate sine, cosine and tangent of an angle

from math import cos, isclose, radians, sin, tan

degrees = float(input("Angle in degrees: "))
angle = radians(degrees)
cosine = cos(angle)

print(f"Sine: {sin(angle):.6f}")
print(f"Cosine: {cosine:.6f}")
if isclose(cosine, 0, abs_tol=1e-12):
    print("Tangent: undefined at this angle")
else:
    print(f"Tangent: {tan(angle):.6f}")
