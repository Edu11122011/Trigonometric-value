import math

# Input: angle in degrees
angle_degrees = float(input("Enter an angle in degrees: "))

# Convert degrees to radians
angle_radians = math.radians(angle_degrees)

# Calculate trigonometric values
sine = math.sin(angle_radians)
cosine = math.cos(angle_radians)
tangent = math.tan(angle_radians)

# Output results
print(f"sin({angle_degrees}°) = {sine}")
print(f"cos({angle_degrees}°) = {cosine}")
print(f"tan({angle_degrees}°) = {tangent}")