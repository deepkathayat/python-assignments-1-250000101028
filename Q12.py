# Q12: Calculate the area and circumference of a circle
import math

radius = float(input("Enter radius of circle: "))
area = math.pi * radius ** 2
circumference = 2 * math.pi * radius

print(f"Area: {area:.2f}")
print(f"Circumference: {circumference:.2f}")
