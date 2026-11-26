# Assignment 4, Question 50
# Import functions from two modules in one custom package

from heatwatch_tools.summary import average_temperature
from heatwatch_tools.units import to_fahrenheit

readings = [29.6, 31.7, 32.0]
average_celsius = average_temperature(readings)

print(f"Average station temperature: {average_celsius:.2f} C")
print(f"Average station temperature: {to_fahrenheit(average_celsius):.2f} F")
