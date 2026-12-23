# 6. Write a Python program to create a list of five city names, convert it into a tuple, and display both. Also demonstrate that a tuple cannot be modified.

# Create a list of five city names
cities = ["Ranchi", "Delhi", "Mumbai", "Kolkata", "Pune"]

# Convert list into tuple
city_tuple = tuple(cities)

# Display both
print("Original List:", cities)
print("Converted Tuple:", city_tuple)

# Display tuple elements
print("First City:", city_tuple[0])

# Demonstrate that tuple cannot be modified
print("Tuple cannot be modified because it is immutable.")